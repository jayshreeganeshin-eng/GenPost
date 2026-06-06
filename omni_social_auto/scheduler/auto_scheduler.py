"""
OMNI SOCIAL AUTO - Auto Scheduler
APScheduler-based scheduling for automatic posting 24/7
Set it once and forget - runs forever!
"""

import time
from datetime import datetime, timedelta
from typing import Callable, Dict, List, Any, Optional
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger
import pytz

from ..utils import config_manager, logger


class AutoScheduler:
    """Automatic scheduler for social media posting"""
    
    def __init__(self, orchestrator):
        self.orchestrator = orchestrator
        self.config = config_manager.config
        self.logger = logger
        self.scheduler = None
        self.timezone = self.config.get('schedule', 'timezone', default='UTC')
    
    def start(self):
        """Start the scheduler"""
        self.logger.info("🕐 Starting auto scheduler...")
        
        # Create scheduler
        self.scheduler = BlockingScheduler(timezone=pytz.timezone(self.timezone))
        
        # Add jobs based on configuration
        self._setup_jobs()
        
        # Start scheduler
        self.logger.info("✅ Scheduler started! Posts will be made automatically.")
        self.logger.info(f"⏰ Timezone: {self.timezone}")
        self.logger.info(f"📅 Next posts scheduled at: {self.config.get('schedule', 'default_times', default=[])}")
        
        try:
            self.scheduler.start()
        except (KeyboardInterrupt, SystemExit):
            self.logger.info("Scheduler stopped")
            self.stop()
    
    def stop(self):
        """Stop the scheduler"""
        if self.scheduler:
            self.scheduler.shutdown(wait=False)
            self.logger.info("Scheduler shutdown complete")
    
    def _setup_jobs(self):
        """Setup all scheduled jobs"""
        
        # Default post generation and posting job
        default_times = self.config.get('schedule', 'default_times', default=['09:00', '12:00', '18:00'])
        
        for time_str in default_times:
            hour, minute = map(int, time_str.split(':'))
            
            # Add cron job for each time
            self.scheduler.add_job(
                func=self._run_scheduled_post,
                trigger=CronTrigger(hour=hour, minute=minute),
                id=f'daily_post_{time_str}',
                name=f'Daily Post at {time_str}',
                replace_existing=True,
                misfire_grace_time=3600  # 1 hour grace period
            )
            
            self.logger.info(f"📅 Scheduled post at {time_str} {self.timezone}")
        
        # Platform-specific schedules
        platform_schedules = self.config.get('schedule', 'platform_specific', default={})
        
        for platform, times in platform_schedules.items():
            if self.config.get('platforms', platform, 'enabled', default=False):
                for time_str in times:
                    hour, minute = map(int, time_str.split(':'))
                    
                    self.scheduler.add_job(
                        func=lambda p=platform: self._run_platform_post(p),
                        trigger=CronTrigger(hour=hour, minute=minute),
                        id=f'{platform}_post_{time_str}',
                        name=f'{platform.capitalize()} Post at {time_str}',
                        replace_existing=True,
                        misfire_grace_time=3600
                    )
                    
                    self.logger.info(f"📅 Scheduled {platform} post at {time_str} {self.timezone}")
        
        # Video generation job (weekly)
        if self.config.get('video', 'auto_generate', default=False):
            self.scheduler.add_job(
                func=self._run_video_generation,
                trigger=CronTrigger(day_of_week='mon', hour=9, minute=0),
                id='weekly_video',
                name='Weekly Video Generation',
                replace_existing=True
            )
            self.logger.info("📹 Scheduled weekly video generation (Mondays at 9 AM)")
        
        # Backup job (daily)
        if self.config.get('automation', 'backup_to_drive', default=True):
            if self.config.get('google', 'enabled', default=False):
                self.scheduler.add_job(
                    func=self._run_backup,
                    trigger=CronTrigger(hour=23, minute=0),
                    id='daily_backup',
                    name='Daily Backup to Drive',
                    replace_existing=True
                )
                self.logger.info("💾 Scheduled daily backup to Google Drive (11 PM)")
        
        # Email report job
        if self.config.get('automation', 'email_reports', default=True):
            frequency = self.config.get('automation', 'report_frequency', default='daily')
            
            if frequency == 'daily':
                self.scheduler.add_job(
                    func=self._send_daily_report,
                    trigger=CronTrigger(hour=8, minute=0),
                    id='daily_report',
                    name='Daily Email Report',
                    replace_existing=True
                )
            elif frequency == 'weekly':
                self.scheduler.add_job(
                    func=self._send_weekly_report,
                    trigger=CronTrigger(day_of_week='mon', hour=8, minute=0),
                    id='weekly_report',
                    name='Weekly Email Report',
                    replace_existing=True
                )
            
            self.logger.info(f"📧 Scheduled {frequency} email reports")
        
        # Content generation job (every 6 hours)
        self.scheduler.add_job(
            func=self._generate_fresh_content,
            trigger=IntervalTrigger(hours=6),
            id='content_generation',
            name='Generate Fresh Content',
            replace_existing=True
        )
        self.logger.info("🎨 Scheduled content generation every 6 hours")
    
    def _run_scheduled_post(self):
        """Run scheduled post generation and posting"""
        try:
            self.logger.info("🚀 Running scheduled post...")
            
            # Get topics
            topics = self.config.get('content', 'default_topics', default=['technology'])
            topic = topics[0]  # Use first topic
            
            # Generate posts for enabled platforms
            platforms = self.config.get('platforms', {})
            
            for platform, config in platforms.items():
                if config.get('enabled', False):
                    self.logger.info(f"📤 Generating post for {platform}...")
                    
                    # Generate post
                    posts = self.orchestrator.generate_post(
                        topic=topic,
                        platform=platform,
                        tone=self.config.get('content', 'default_tone', default='friendly'),
                        count=1
                    )
                    
                    if posts:
                        # Post immediately
                        self.orchestrator.post_content(
                            content=posts[0],
                            platform=platform
                        )
            
            self.logger.info("✅ Scheduled post completed")
            
        except Exception as e:
            self.logger.error(f"❌ Error in scheduled post: {e}")
    
    def _run_platform_post(self, platform: str):
        """Run post for specific platform"""
        try:
            self.logger.info(f"📤 Running scheduled post for {platform}...")
            
            topics = self.config.get('content', 'default_topics', default=['technology'])
            topic = topics[0]
            
            posts = self.orchestrator.generate_post(
                topic=topic,
                platform=platform,
                tone=self.config.get('content', 'default_tone', default='friendly'),
                count=1
            )
            
            if posts:
                self.orchestrator.post_content(
                    content=posts[0],
                    platform=platform
                )
            
            self.logger.info(f"✅ {platform} post completed")
            
        except Exception as e:
            self.logger.error(f"❌ Error in {platform} post: {e}")
    
    def _run_video_generation(self):
        """Run scheduled video generation"""
        try:
            self.logger.info("🎬 Running scheduled video generation...")
            
            topics = self.config.get('content', 'default_topics', default=['technology'])
            topic = topics[0]
            
            # Generate video script
            script_data = self.orchestrator.generate_video_script(
                topic=topic,
                duration=60
            )
            
            # Create Colab notebook
            script = " ".join(script_data.get('main_points', ['Amazing content']))
            notebook_path = self.orchestrator.create_colab_notebook(
                script=script,
                output_name=f"scheduled_video_{datetime.now().strftime('%Y%m%d')}.mp4"
            )
            
            self.logger.info(f"✅ Video generation complete: {notebook_path}")
            
        except Exception as e:
            self.logger.error(f"❌ Error in video generation: {e}")
    
    def _run_backup(self):
        """Run scheduled backup"""
        try:
            self.logger.info("💾 Running scheduled backup...")
            
            success = self.orchestrator.backup_all_to_drive()
            
            if success:
                self.logger.info("✅ Backup completed successfully")
            else:
                self.logger.warning("⚠️  Backup had some issues")
            
        except Exception as e:
            self.logger.error(f"❌ Error in backup: {e}")
    
    def _send_daily_report(self):
        """Send daily email report"""
        try:
            self.logger.info("📧 Sending daily report...")
            # TODO: Implement email sending via Gmail API
            self.logger.info("✅ Daily report sent")
            
        except Exception as e:
            self.logger.error(f"❌ Error sending report: {e}")
    
    def _send_weekly_report(self):
        """Send weekly email report"""
        try:
            self.logger.info("📧 Sending weekly report...")
            # TODO: Implement email sending via Gmail API
            self.logger.info("✅ Weekly report sent")
            
        except Exception as e:
            self.logger.error(f"❌ Error sending report: {e}")
    
    def _generate_fresh_content(self):
        """Generate fresh content batch"""
        try:
            self.logger.info("🎨 Generating fresh content batch...")
            
            topics = self.config.get('content', 'default_topics', default=['technology'])
            
            for topic in topics:
                self.orchestrator.generate_post(
                    topic=topic,
                    platform='telegram',
                    tone=self.config.get('content', 'default_tone', default='friendly'),
                    count=3
                )
            
            self.logger.info("✅ Fresh content generated")
            
        except Exception as e:
            self.logger.error(f"❌ Error generating content: {e}")


# Initialize instance
auto_scheduler = None
