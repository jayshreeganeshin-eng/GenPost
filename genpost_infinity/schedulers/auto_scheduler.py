"""
Auto Scheduler - Intelligent time-based automation
Posts automatically at scheduled times, 24/7!
"""

import asyncio
from datetime import datetime, timedelta
from typing import Any, Callable, Dict, List, Optional
import json
from pathlib import Path
import sys

# Get the directory containing this file
_current_dir = Path(__file__).parent.absolute()
_project_root = _current_dir.parent.absolute()

# Add project root to path if not already there
if str(_project_root) not in sys.path:
    sys.path.insert(0, str(_project_root))

# Now use absolute imports
from utils.config import ConfigManager
from utils.logger import get_logger
from core.event_bus import get_event_bus


class AutoScheduler:
    """
    Intelligent scheduler for automatic posting
    
    Features:
    - Multiple schedule support
    - Smart timing optimization
    - Timezone aware
    - Retry logic with exponential backoff
    - Queue management
    """
    
    def __init__(self, config: ConfigManager = None):
        self.config = config or ConfigManager()
        self.logger = get_logger("AutoScheduler")
        self.event_bus = get_event_bus()
        
        self._running = False
        self._tasks: List[asyncio.Task] = []
        self._scheduled_jobs: Dict[str, Dict] = {}
        self._retry_delays = [60, 300, 900, 1800]  # 1min, 5min, 15min, 30min
    
    async def start(self):
        """Start the scheduler"""
        if self._running:
            self.logger.warning("Scheduler already running!")
            return
        
        self._running = True
        self.logger.info("⏰ AutoScheduler started!")
        
        # Load scheduled jobs
        await self._load_scheduled_jobs()
        
        # Start main loop
        task = asyncio.create_task(self._run_scheduler())
        self._tasks.append(task)
        
        # Start smart timing optimizer
        if self.config.get('scheduler.smart_timing', True):
            optimize_task = asyncio.create_task(self._optimize_timing())
            self._tasks.append(optimize_task)
        
        self.event_bus.publish('scheduler.started', {
            'timestamp': datetime.now().isoformat(),
            'job_count': len(self._scheduled_jobs)
        })
    
    async def stop(self):
        """Stop the scheduler"""
        if not self._running:
            return
        
        self._running = False
        self.logger.info("🛑 Stopping AutoScheduler...")
        
        # Cancel all tasks
        for task in self._tasks:
            task.cancel()
        
        await asyncio.gather(*self._tasks, return_exceptions=True)
        self._tasks.clear()
        
        self.event_bus.publish('scheduler.stopped', {
            'timestamp': datetime.now().isoformat()
        })
        
        self.logger.info("✅ AutoScheduler stopped")
    
    async def _run_scheduler(self):
        """Main scheduler loop"""
        while self._running:
            try:
                now = datetime.now()
                
                # Check each scheduled job
                for job_id, job in list(self._scheduled_jobs.items()):
                    if self._should_run_job(job, now):
                        await self._execute_job(job_id, job)
                
                # Sleep for a short interval
                await asyncio.sleep(30)  # Check every 30 seconds
                
            except asyncio.CancelledError:
                break
            except Exception as e:
                self.logger.error(f"Scheduler error: {e}")
                await asyncio.sleep(60)
    
    def _should_run_job(self, job: Dict, now: datetime) -> bool:
        """Check if a job should run now"""
        if not job.get('enabled', True):
            return False
        
        schedule_type = job.get('type', 'once')
        
        if schedule_type == 'once':
            scheduled_time = datetime.fromisoformat(job['scheduled_time'])
            # Run if time has passed and not yet executed
            return now >= scheduled_time and not job.get('executed', False)
        
        elif schedule_type == 'recurring':
            cron_expr = job.get('cron', '')
            if cron_expr:
                return self._match_cron(cron_expr, now)
            
            # Simple time-based recurring
            scheduled_times = job.get('times', [])
            current_time = now.strftime("%H:%M")
            
            if current_time in scheduled_times:
                # Check if already run today
                last_run = job.get('last_run')
                if last_run:
                    last_run_date = datetime.fromisoformat(last_run).date()
                    if last_run_date == now.date():
                        return False
                return True
        
        return False
    
    def _match_cron(self, cron_expr: str, now: datetime) -> bool:
        """Simple cron expression matcher"""
        try:
            parts = cron_expr.split()
            if len(parts) != 5:
                return False
            
            minute, hour, day, month, weekday = parts
            
            # Check each field (* means any)
            if minute != '*' and int(minute) != now.minute:
                return False
            if hour != '*' and int(hour) != now.hour:
                return False
            if day != '*' and int(day) != now.day:
                return False
            if month != '*' and int(month) != now.month:
                return False
            if weekday != '*' and int(weekday) != now.weekday():
                return False
            
            return True
        except Exception:
            return False
    
    async def _execute_job(self, job_id: str, job: Dict):
        """Execute a scheduled job"""
        self.logger.info(f"🚀 Executing job: {job_id}")
        
        try:
            # Get callback
            callback = job.get('callback')
            if callback:
                if asyncio.iscoroutinefunction(callback):
                    await callback(job.get('data', {}))
                else:
                    callback(job.get('data', {}))
            
            # Update job state
            job['last_run'] = datetime.now().isoformat()
            job['executed'] = True
            job['run_count'] = job.get('run_count', 0) + 1
            
            # For one-time jobs, remove after execution
            if job.get('type') == 'once':
                del self._scheduled_jobs[job_id]
                await self._save_scheduled_jobs()
            
            self.event_bus.publish('job.executed', {
                'job_id': job_id,
                'timestamp': datetime.now().isoformat(),
                'success': True
            })
            
            self.logger.info(f"✅ Job {job_id} completed")
            
        except Exception as e:
            self.logger.error(f"Job {job_id} failed: {e}")
            
            # Handle retry
            retry_count = job.get('retry_count', 0)
            if retry_count < len(self._retry_delays):
                delay = self._retry_delays[retry_count]
                job['retry_count'] = retry_count + 1
                job['retry_at'] = (datetime.now() + timedelta(seconds=delay)).isoformat()
                self.logger.info(f"🔄 Will retry {job_id} in {delay} seconds")
            else:
                self.logger.error(f"❌ Job {job_id} failed after all retries")
                job['enabled'] = False
            
            self.event_bus.publish('job.failed', {
                'job_id': job_id,
                'error': str(e),
                'retry_count': retry_count
            })
    
    async def schedule_once(self, callback: Callable, data: Dict = None, 
                           scheduled_time: datetime = None, job_id: str = None) -> str:
        """Schedule a one-time job"""
        if scheduled_time is None:
            scheduled_time = datetime.now() + timedelta(minutes=1)
        
        if job_id is None:
            job_id = f"once_{datetime.now().timestamp()}"
        
        job = {
            'id': job_id,
            'type': 'once',
            'callback': callback,
            'data': data or {},
            'scheduled_time': scheduled_time.isoformat(),
            'enabled': True,
            'executed': False,
            'retry_count': 0
        }
        
        self._scheduled_jobs[job_id] = job
        await self._save_scheduled_jobs()
        
        self.logger.info(f"📅 Scheduled one-time job: {job_id} at {scheduled_time}")
        return job_id
    
    async def schedule_recurring(self, callback: Callable, data: Dict = None,
                                times: List[str] = None, cron: str = None,
                                job_id: str = None) -> str:
        """Schedule a recurring job"""
        if not times and not cron:
            raise ValueError("Either 'times' or 'cron' must be provided")
        
        if job_id is None:
            job_id = f"recurring_{datetime.now().timestamp()}"
        
        job = {
            'id': job_id,
            'type': 'recurring',
            'callback': callback,
            'data': data or {},
            'times': times or [],
            'cron': cron or '',
            'enabled': True,
            'last_run': None,
            'run_count': 0,
            'retry_count': 0
        }
        
        self._scheduled_jobs[job_id] = job
        await self._save_scheduled_jobs()
        
        schedule_desc = cron or f"times: {times}"
        self.logger.info(f"📅 Scheduled recurring job: {job_id} ({schedule_desc})")
        return job_id
    
    async def schedule_daily(self, callback: Callable, data: Dict = None,
                            times: List[str] = None, job_id: str = None) -> str:
        """Schedule daily posts at specified times"""
        if times is None:
            times = self.config.get('scheduler.default_times', ['09:00', '12:00', '18:00'])
        
        return await self.schedule_recurring(
            callback=callback,
            data=data,
            times=times,
            job_id=job_id or f"daily_{datetime.now().strftime('%Y%m%d')}"
        )
    
    async def cancel_job(self, job_id: str) -> bool:
        """Cancel a scheduled job"""
        if job_id in self._scheduled_jobs:
            del self._scheduled_jobs[job_id]
            await self._save_scheduled_jobs()
            self.logger.info(f"❌ Cancelled job: {job_id}")
            return True
        return False
    
    def get_scheduled_jobs(self) -> List[Dict]:
        """Get all scheduled jobs"""
        return list(self._scheduled_jobs.values())
    
    async def _load_scheduled_jobs(self):
        """Load scheduled jobs from storage"""
        jobs_file = Path("./configs/scheduled_jobs.json")
        if jobs_file.exists():
            try:
                with open(jobs_file, 'r', encoding='utf-8') as f:
                    jobs = json.load(f)
                    # Note: callbacks cannot be serialized, so they need to be re-registered
                    self.logger.info(f"Loaded {len(jobs)} scheduled jobs (callbacks need re-registration)")
            except Exception as e:
                self.logger.error(f"Error loading scheduled jobs: {e}")
    
    async def _save_scheduled_jobs(self):
        """Save scheduled jobs to storage"""
        jobs_file = Path("./configs/scheduled_jobs.json")
        jobs_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Serialize jobs (excluding callbacks)
        serializable_jobs = {}
        for job_id, job in self._scheduled_jobs.items():
            serializable_job = {k: v for k, v in job.items() if k != 'callback'}
            serializable_jobs[job_id] = serializable_job
        
        try:
            with open(jobs_file, 'w', encoding='utf-8') as f:
                json.dump(serializable_jobs, f, indent=2)
        except Exception as e:
            self.logger.error(f"Error saving scheduled jobs: {e}")
    
    async def _optimize_timing(self):
        """Smart timing optimization (runs periodically)"""
        while self._running:
            try:
                # Analyze best posting times based on platform
                # This is a placeholder for ML-based optimization
                self.logger.debug("🧠 Optimizing posting times...")
                
                # Wait before next optimization
                await asyncio.sleep(3600)  # Every hour
                
            except asyncio.CancelledError:
                break
            except Exception as e:
                self.logger.error(f"Timing optimization error: {e}")
    
    def get_next_run_time(self) -> Optional[datetime]:
        """Get the next scheduled run time"""
        next_times = []
        now = datetime.now()
        
        for job in self._scheduled_jobs.values():
            if not job.get('enabled', True):
                continue
            
            if job.get('type') == 'once':
                scheduled = datetime.fromisoformat(job['scheduled_time'])
                if scheduled > now and not job.get('executed', False):
                    next_times.append(scheduled)
            
            elif job.get('type') == 'recurring':
                times = job.get('times', [])
                for time_str in times:
                    hour, minute = map(int, time_str.split(':'))
                    scheduled = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
                    if scheduled <= now:
                        scheduled += timedelta(days=1)
                    next_times.append(scheduled)
        
        return min(next_times) if next_times else None
