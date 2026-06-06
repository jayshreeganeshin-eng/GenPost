"""GenPost Supreme Manager - Main orchestrator

Coordinates content generation, posting, and scheduling across all platforms.
"Free to Free, Online to Online, Generate to Post!"
"""

from typing import Dict, Any, Optional, List
from datetime import datetime
import json
import os

from .generator import ContentGenerator
from .poster import PlatformPoster
from ..utils.config import ConfigManager


class GenPostManager:
    """
    Main manager class that coordinates content generation and posting.
    
    Features:
    - Multi-platform posting coordination
    - Content generation with AI
    - Video script and Colab notebook creation
    - Status reporting
    - Scheduler integration
    """
    
    def __init__(self, config_path: str = "config.json"):
        """
        Initialize the GenPost manager.
        
        Args:
            config_path: Path to configuration file
        """
        self.config_manager = ConfigManager(config_path)
        self.config = self.config_manager.config
        self.generator = ContentGenerator(self.config.get("content", {}))
        self.poster = PlatformPoster(self.config)
        self.video_output_dir = self.config.get("video", {}).get("output_dir", "generated_videos")
    
    def generate_and_post(self, topic: str = "technology", platform: str = "twitter",
                          custom_content: Optional[str] = None) -> Dict[str, Any]:
        """
        Generate content and post to specified platform.
        
        Args:
            topic: Content topic
            platform: Target platform
            custom_content: Optional custom content to use
            
        Returns:
            Result dictionary with content and post result
        """
        # Generate content
        content = self.generator.generate_post(
            topic=topic,
            platform=platform,
            custom_content=custom_content
        )
        
        print(f"📝 Generated content for {platform}:")
        print(f"   {content[:100]}...")
        
        # Post content
        result = self.poster.post(platform, content)
        
        if result["success"]:
            print(f"✅ Successfully posted to {platform}!")
        else:
            print(f"❌ Failed to post: {result.get('error', 'Unknown error')}")
        
        return {
            "platform": platform,
            "content": content,
            "post_result": result,
            "timestamp": datetime.now().isoformat()
        }
    
    def post_to_all_enabled(self, topic: str = "technology", 
                            custom_content: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Post to all enabled platforms.
        
        Args:
            topic: Content topic
            custom_content: Optional custom content
            
        Returns:
            List of results from each platform
        """
        results = []
        platforms = self.config.get("platforms", {})
        
        for platform, config in platforms.items():
            if config.get("enabled", False):
                print(f"\n🚀 Posting to {platform}...")
                result = self.generate_and_post(topic, platform, custom_content)
                results.append(result)
        
        return results
    
    def generate_video_script(self, topic: str = "technology", duration: int = 30) -> str:
        """
        Generate a video script.
        
        Args:
            topic: Content topic
            duration: Video duration in seconds
            
        Returns:
            Generated video script
        """
        return self.generator.generate_video_script(topic, duration)
    
    def create_colab_notebook(self, topic: str = "technology", output_path: Optional[str] = None) -> str:
        """
        Create a Google Colab notebook for video generation.
        
        Args:
            topic: Content topic
            output_path: Optional output path for notebook
            
        Returns:
            Path to created notebook
        """
        script = self.generate_video_script(topic)
        
        notebook = {
            "cells": [
                {
                    "cell_type": "markdown",
                    "metadata": {},
                    "source": [f"# 🎬 Video Generation for {topic.title()}\n", "\n", "This notebook generates videos automatically using free tools!\n"]
                },
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "outputs": [],
                    "source": [
                        "# Install required packages\n",
                        "!pip install moviepy pillow numpy\n"
                    ]
                },
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "outputs": [],
                    "source": [
                        "from moviepy.editor import *\n",
                        "import numpy as np\n",
                        "\n",
                        f"# Script: {script}\n",
                        "\n",
                        "# Create a simple video\n",
                        "clip = ColorClip(size=(1920, 1080), color=(66, 135, 245), duration=5)\n",
                        "clip = clip.set_fps(30)\n",
                        "clip.write_videofile('output.mp4')\n",
                        "print('✅ Video generated!')\n"
                    ]
                }
            ],
            "metadata": {
                "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                "language_info": {"name": "python", "version": "3.8.10"}
            },
            "nbformat": 4,
            "nbformat_minor": 4
        }
        
        if output_path is None:
            output_path = f"{self.video_output_dir}/{topic}_video.ipynb"
        
        os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(notebook, f, indent=2)
        
        print(f"📓 Colab notebook created: {output_path}")
        return output_path
    
    def get_status(self) -> Dict[str, Any]:
        """
        Get current status of the system.
        
        Returns:
            Status dictionary with system information
        """
        enabled_platforms = self.config_manager.get_enabled_platforms()
        
        return {
            "version": self.config.get("version", "3.0.0"),
            "setup_complete": self.config_manager.is_setup_complete(),
            "enabled_platforms": enabled_platforms,
            "total_posts": len(self.poster.get_post_history()),
            "scheduler_enabled": self.config.get("scheduler", {}).get("enabled", False),
            "next_post_time": str(self.config_manager.get_next_post_time()),
            "config_path": str(self.config_manager.config_path),
            "tier": self.config_manager.get_tier_info()
        }
    
    def run_scheduler_once(self) -> Dict[str, Any]:
        """
        Run one scheduled post cycle.
        
        Returns:
            Result dictionary
        """
        topics = self.config.get("content", {}).get("topics", ["technology"])
        platforms = self.config_manager.get_enabled_platforms()
        
        if not platforms:
            return {"success": False, "error": "No platforms enabled"}
        
        import random
        topic = random.choice(topics)
        platform = random.choice(platforms)
        
        print(f"\n⏰ Scheduled post time!")
        print(f"📌 Topic: {topic}, Platform: {platform}")
        
        return self.generate_and_post(topic, platform)
    
    def get_analytics(self) -> Dict[str, Any]:
        """
        Get posting analytics.
        
        Returns:
            Analytics dictionary
        """
        history = self.poster.get_post_history(limit=100)
        stats = self.poster.get_stats()
        
        return {
            "total_posts": stats["total_posts"],
            "platforms": stats["platforms"],
            "last_post": stats["last_post"],
            "recent_posts": history
        }
