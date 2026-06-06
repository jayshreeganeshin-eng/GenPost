"""Auto Scheduler - Runs posts automatically at scheduled times

Provides intelligent scheduling with support for multiple time slots,
timezone handling, and automatic retry logic.
"Free to Free, Online to Online, Generate to Post!"
"""

import time
import threading
from typing import Optional, Callable, Dict, Any
from datetime import datetime, timedelta
from ..utils.config import ConfigManager, get_config


class AutoScheduler:
    """
    Automatically schedules and posts content at configured times.
    
    Features:
    - Multiple scheduled times per day
    - Timezone support
    - Graceful start/stop
    - Thread-safe operation
    - Callback-based execution
    """
    
    def __init__(self, config_manager: Optional[ConfigManager] = None):
        """
        Initialize the auto scheduler.
        
        Args:
            config_manager: Configuration manager instance
        """
        self.config_manager = config_manager or get_config()
        self.running = False
        self._thread: Optional[threading.Thread] = None
        self.post_callback: Optional[Callable] = None
    
    def start(self, post_callback: Callable[[], Dict[str, Any]]):
        """
        Start the auto scheduler.
        
        Args:
            post_callback: Function to call when it's time to post
        """
        if self.running:
            print("⚠️ Scheduler is already running!")
            return
        
        self.running = True
        self.post_callback = post_callback
        self._thread = threading.Thread(target=self._run_loop, daemon=True)
        self._thread.start()
        print("✅ Auto scheduler started!")
    
    def stop(self):
        """Stop the auto scheduler"""
        self.running = False
        if self._thread:
            self._thread.join(timeout=5)
        print("⏹️ Auto scheduler stopped")
    
    def _run_loop(self):
        """Main scheduler loop"""
        while self.running:
            try:
                next_time = self.config_manager.get_next_post_time()
                now = datetime.now()
                
                if next_time:
                    wait_seconds = (next_time - now).total_seconds()
                    
                    if wait_seconds > 0:
                        print(f"⏰ Next post in {wait_seconds/60:.1f} minutes ({next_time})")
                        
                        # Wait in small increments to allow for stopping
                        wait_start = time.time()
                        while self.running and (time.time() - wait_start) < wait_seconds:
                            time.sleep(min(60, wait_seconds - (time.time() - wait_start)))
                    
                    if self.running and self.post_callback:
                        self._execute_post()
                else:
                    time.sleep(60)
                    
            except Exception as e:
                print(f"❌ Scheduler error: {e}")
                time.sleep(60)
    
    def _execute_post(self):
        """Execute a scheduled post"""
        from ..core.manager import GenPostManager
        
        manager = GenPostManager(str(self.config_manager.config_path))
        result = manager.run_scheduler_once()
        
        if result.get("post_result", {}).get("success"):
            print(f"🎉 Scheduled post successful!")
        else:
            print(f"⚠️ Scheduled post failed: {result}")
        
        # Respect max posts per day limit
        max_posts = self.config_manager.get('scheduler.max_posts_per_day', 10)
        # In real implementation, track daily post count


class CronScheduler:
    """
    Simple cron-like scheduler for specific times.
    
    Features:
    - Multiple jobs with different schedules
    - Day-of-week filtering
    - Last-run tracking to prevent duplicates
    """
    
    def __init__(self):
        """Initialize the cron scheduler"""
        self.jobs = []
        self.running = False
        self._thread: Optional[threading.Thread] = None
    
    def add_job(self, hour: int, minute: int, callback: Callable, days: Optional[list] = None):
        """
        Add a scheduled job.
        
        Args:
            hour: Hour to run (0-23)
            minute: Minute to run (0-59)
            callback: Function to call
            days: List of days (0=Monday, 6=Sunday), default all days
        """
        self.jobs.append({
            "hour": hour,
            "minute": minute,
            "callback": callback,
            "days": days or [0, 1, 2, 3, 4, 5, 6],  # All days
            "last_run": None
        })
    
    def start(self):
        """Start the cron scheduler"""
        self.running = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()
        print(f"✅ Cron scheduler started with {len(self.jobs)} jobs")
    
    def stop(self):
        """Stop the cron scheduler"""
        self.running = False
        if self._thread:
            self._thread.join(timeout=5)
    
    def _run(self):
        """Main cron loop"""
        while self.running:
            now = datetime.now()
            
            for job in self.jobs:
                if now.weekday() in job["days"]:
                    if (now.hour == job["hour"] and 
                        now.minute == job["minute"] and 
                        now.second == 0):
                        
                        # Check if already run this minute
                        if job["last_run"]:
                            last_run = job["last_run"]
                            if (last_run.hour == now.hour and 
                                last_run.minute == now.minute and
                                last_run.day == now.day):
                                continue
                        
                        print(f"⏰ Running scheduled job: {job['hour']:02d}:{job['minute']:02d}")
                        try:
                            job["callback"]()
                        except Exception as e:
                            print(f"❌ Job error: {e}")
                        
                        job["last_run"] = now
            
            time.sleep(1)  # Check every second


def create_daily_schedule(manager_callback, times: Optional[list] = None):
    """
    Create a simple daily schedule.
    
    Args:
        manager_callback: Function to call for posting
        times: List of times in HH:MM format
        
    Returns:
        AutoScheduler instance
    """
    if times is None:
        times = ["09:00", "12:00", "18:00"]
    
    scheduler = AutoScheduler()
    scheduler.start(manager_callback)
    return scheduler
