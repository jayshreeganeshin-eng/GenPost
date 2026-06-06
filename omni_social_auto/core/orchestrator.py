"""
OMNI SOCIAL AUTO - Core Orchestrator
The brain that coordinates all automation, generation, and posting
"""

import os
import json
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import random

from ..utils import config_manager, logger
from ..engines.video_engine import VideoEngine
from ..engines.image_engine import ImageEngine
from ..engines.post_engine import PostEngine
from ..scheduler.auto_scheduler import AutoScheduler
from ..integrations.google.drive_api import drive_api


class OmniOrchestrator:
    """Main orchestrator for OMNI SOCIAL AUTO"""
    
    def __init__(self):
        self.config = config_manager.config
        self.logger = logger
        self.video_engine = VideoEngine()
        self.image_engine = ImageEngine()
        self.post_engine = PostEngine()
        self.scheduler = None
    
    def generate_post(self, topic: str = "technology", platform: str = "telegram", 
                     tone: str = "friendly", count: int = 5) -> List[str]:
        """Generate social media posts"""
        self.logger.info(f"Generating {count} post(s) for {platform} on topic: {topic}")
        
        posts = []
        for i in range(count):
            post = self.post_engine.generate(
                topic=topic,
                platform=platform,
                tone=tone,
                include_hashtags=self.config.get('content', {}).get('auto_hashtags', True),
                include_emojis=self.config.get('content', {}).get('auto_emojis', True)
            )
            posts.append(post)
        
        # Save to file
        output_file = Path("data") / f"posts_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump({
                "topic": topic,
                "platform": platform,
                "tone": tone,
                "generated_at": datetime.now().isoformat(),
                "posts": posts
            }, f, indent=2, ensure_ascii=False)
        
        self.logger.info(f"Saved posts to {output_file}")
        return posts
    
    def generate_video_script(self, topic: str = "technology", duration: int = 60) -> Dict[str, Any]:
        """Generate video script"""
        self.logger.info(f"Generating video script for topic: {topic}, duration: {duration}s")
        
        script = self.post_engine.generate_video_script(
            topic=topic,
            duration_seconds=duration
        )
        
        # Save to file
        output_file = Path("data") / f"video_script_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(script, f, indent=2, ensure_ascii=False)
        
        self.logger.info(f"Saved video script to {output_file}")
        return script
    
    def generate_image_prompt(self, topic: str = "technology", style: str = "realistic") -> str:
        """Generate image prompt for AI generation"""
        self.logger.info(f"Generating image prompt for topic: {topic}, style: {style}")
        
        prompt = self.image_engine.generate_prompt(
            topic=topic,
            style=style
        )
        
        self.logger.info(f"Generated prompt: {prompt[:100]}...")
        return prompt
    
    def generate_youtube_package(self, keyword: str) -> Dict[str, Any]:
        """Generate complete YouTube package (title, description, tags, etc.)"""
        self.logger.info(f"Generating YouTube package for keyword: {keyword}")
        
        package = self.post_engine.generate_youtube_package(keyword=keyword)
        
        # Save to file
        output_file = Path("data") / f"youtube_package_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(package, f, indent=2, ensure_ascii=False)
        
        self.logger.info(f"Saved YouTube package to {output_file}")
        return package
    
    def create_colab_notebook(self, script: str, output_name: str = "generated_video.mp4") -> str:
        """Create Google Colab notebook for video generation"""
        self.logger.info(f"Creating Colab notebook for: {script[:50]}...")
        
        notebook_path = self.video_engine.create_colab_notebook(
            script=script,
            output_filename=output_name
        )
        
        self.logger.info(f"Colab notebook created: {notebook_path}")
        return notebook_path
    
    def create_local_video(self, script: str, output_name: str = "video.mp4") -> Optional[str]:
        """Create video locally using MoviePy"""
        self.logger.info(f"Creating local video: {script[:50]}...")
        
        video_path = self.video_engine.create_simple_video(
            text=script,
            output_path=output_name
        )
        
        if video_path:
            self.logger.info(f"Video created: {video_path}")
        else:
            self.logger.error("Failed to create video")
        
        return video_path
    
    def post_content(self, content: str, platform: str, media_path: str = None) -> bool:
        """Post content to a platform"""
        self.logger.info(f"Posting to {platform}")
        
        # Import platform-specific poster
        from ..engines.poster import PlatformPoster
        
        poster = PlatformPoster()
        success = poster.post(platform=platform, content=content, media_path=media_path)
        
        if success:
            self.logger.info(f"Successfully posted to {platform}")
        else:
            self.logger.error(f"Failed to post to {platform}")
        
        return success
    
    def start_auto_scheduler(self):
        """Start the automatic scheduler"""
        self.logger.info("Starting auto scheduler")
        
        if not self.scheduler:
            self.scheduler = AutoScheduler(self)
        
        self.scheduler.start()
        
        # Keep running
        try:
            while True:
                pass
        except KeyboardInterrupt:
            self.logger.info("Scheduler stopped by user")
            self.scheduler.stop()
    
    def backup_all_to_drive(self) -> bool:
        """Backup everything to Google Drive"""
        self.logger.info("Starting full backup to Google Drive")
        
        if not self.config.get('google', 'enabled', default=False):
            self.logger.error("Google Drive not enabled in config")
            return False
        
        # Authenticate
        cred_file = self.config.get('google', 'credentials_file', default='')
        if cred_file:
            drive_api.credentials_file = cred_file
            if not drive_api.authenticate():
                return False
        
        success = True
        
        # Backup videos
        if Path("output_videos").exists():
            if not self.backup_videos_to_drive():
                success = False
        
        # Backup images
        if Path("output_images").exists():
            if not self.backup_images_to_drive():
                success = False
        
        # Backup logs
        if Path("logs").exists():
            if not self.backup_logs_to_drive():
                success = False
        
        # Backup data
        if Path("data").exists():
            folder_id = drive_api.backup_directory("data", f"Data_Backup_{datetime.now().strftime('%Y%m%d')}")
            if not folder_id:
                success = False
        
        if success:
            self.logger.info("✅ Full backup completed successfully!")
        else:
            self.logger.error("⚠️  Some backups failed")
        
        return success
    
    def backup_videos_to_drive(self) -> bool:
        """Backup videos to Google Drive"""
        self.logger.info("Backing up videos to Google Drive")
        
        if not drive_api.service:
            cred_file = self.config.get('google', 'credentials_file', default='')
            if cred_file:
                drive_api.credentials_file = cred_file
                if not drive_api.authenticate():
                    return False
        
        folder_id = drive_api.backup_directory(
            "output_videos", 
            f"Videos_Backup_{datetime.now().strftime('%Y%m%d')}"
        )
        
        return folder_id is not None
    
    def backup_images_to_drive(self) -> bool:
        """Backup images to Google Drive"""
        self.logger.info("Backing up images to Google Drive")
        
        if not drive_api.service:
            cred_file = self.config.get('google', 'credentials_file', default='')
            if cred_file:
                drive_api.credentials_file = cred_file
                if not drive_api.authenticate():
                    return False
        
        folder_id = drive_api.backup_directory(
            "output_images",
            f"Images_Backup_{datetime.now().strftime('%Y%m%d')}"
        )
        
        return folder_id is not None
    
    def backup_logs_to_drive(self) -> bool:
        """Backup logs to Google Drive"""
        self.logger.info("Backing up logs to Google Drive")
        
        if not drive_api.service:
            cred_file = self.config.get('google', 'credentials_file', default='')
            if cred_file:
                drive_api.credentials_file = cred_file
                if not drive_api.authenticate():
                    return False
        
        folder_id = drive_api.backup_directory(
            "logs",
            f"Logs_Backup_{datetime.now().strftime('%Y%m%d')}"
        )
        
        return folder_id is not None


# Initialize global orchestrator
orchestrator = OmniOrchestrator()
