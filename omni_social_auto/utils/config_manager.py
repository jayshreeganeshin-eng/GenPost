"""
OMNI SOCIAL AUTO - Configuration Manager
Handles one-time setup, config loading/saving, and user preferences
100% Free & User-Focused
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional, List
import getpass

class ConfigManager:
    """Manages all configuration for OMNI SOCIAL AUTO"""
    
    DEFAULT_CONFIG = {
        "version": "1.0.0",
        "created_at": "",
        "last_updated": "",
        "user": {
            "name": "FreeUser",
            "email": "",
            "timezone": "UTC"
        },
        "google": {
            "enabled": False,
            "credentials_file": "",
            "drive_folder_id": "",
            "youtube_channel_id": ""
        },
        "platforms": {
            "telegram": {
                "enabled": True,
                "bot_token": "",
                "channel_id": "",
                "use_free_mode": True  # No API key needed
            },
            "discord": {
                "enabled": True,
                "bot_token": "",
                "channel_id": "",
                "use_free_mode": True
            },
            "reddit": {
                "enabled": False,
                "client_id": "",
                "client_secret": "",
                "username": "",
                "password": "",
                "subreddit": ""
            },
            "youtube": {
                "enabled": False,
                "api_key": "",
                "channel_id": "",
                "auto_upload": False
            },
            "twitter": {
                "enabled": False,
                "api_key": "",
                "api_secret": "",
                "access_token": "",
                "access_secret": ""
            },
            "instagram": {
                "enabled": False,
                "username": "",
                "password": "",
                "use_bot": True
            },
            "facebook": {
                "enabled": False,
                "page_id": "",
                "access_token": ""
            },
            "tiktok": {
                "enabled": False,
                "api_key": "",
                "username": ""
            },
            "linkedin": {
                "enabled": False,
                "api_key": "",
                "company_id": ""
            }
        },
        "schedule": {
            "enabled": True,
            "default_times": ["09:00", "12:00", "18:00"],
            "platform_specific": {
                "youtube": ["10:00", "15:00"],
                "instagram": ["08:00", "12:00", "19:00"],
                "twitter": ["09:00", "13:00", "17:00", "21:00"],
                "linkedin": ["08:00", "12:00", "17:00"]
            },
            "timezone": "UTC",
            "retry_failed": True,
            "max_retries": 3
        },
        "content": {
            "default_topics": ["technology", "motivation", "news", "lifestyle", "business"],
            "default_tone": "friendly",
            "auto_hashtags": True,
            "auto_emojis": True,
            "language": "en"
        },
        "video": {
            "default_method": "local",  # local, colab, ffmpeg
            "resolution": "1080p",
            "fps": 30,
            "auto_caption": True,
            "template": "modern"
        },
        "image": {
            "default_method": "huggingface",  # huggingface, local, pil
            "resolution": "1024x1024",
            "style": "realistic"
        },
        "automation": {
            "auto_start": True,
            "backup_to_drive": True,
            "email_reports": True,
            "report_frequency": "daily",
            "log_level": "INFO"
        },
        "paths": {
            "output_videos": "./output_videos",
            "output_images": "./output_images",
            "data": "./data",
            "logs": "./logs",
            "templates": "./templates"
        }
    }
    
    def __init__(self, config_path: str = "config.json"):
        self.config_path = Path(config_path)
        self.config = self.load_config()
    
    def load_config(self) -> Dict[str, Any]:
        """Load configuration from file or create default"""
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"⚠️  Error loading config: {e}")
                print("📝 Creating new config...")
                return self.DEFAULT_CONFIG.copy()
        else:
            print("📋 No config found. Run --setup to configure!")
            return self.DEFAULT_CONFIG.copy()
    
    def save_config(self) -> bool:
        """Save current configuration to file"""
        try:
            self.config["last_updated"] = datetime.now().isoformat()
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            print(f"✅ Config saved to {self.config_path}")
            return True
        except Exception as e:
            print(f"❌ Error saving config: {e}")
            return False
    
    def setup_wizard(self) -> bool:
        """Interactive one-time setup wizard"""
        print("\n" + "="*60)
        print("🎉 WELCOME TO OMNI SOCIAL AUTO - SETUP WIZARD")
        print("="*60)
        print("\n✨ Let's configure your FREE social media automation!")
        print("🆓 Everything is 100% FREE forever!\n")
        
        # User Info
        print("👤 USER INFORMATION")
        name = input(f"Your name [{self.config['user']['name']}]: ").strip()
        if name:
            self.config["user"]["name"] = name
        
        email = input("Your email (for reports): ").strip()
        if email:
            self.config["user"]["email"] = email
        
        # Google Integration
        print("\n🔗 GOOGLE INTEGRATION (Optional - Free Tier)")
        use_google = input("Enable Google services? (Drive, Gmail, YouTube, Colab) [y/N]: ").strip().lower()
        if use_google == 'y':
            self.config["google"]["enabled"] = True
            cred_file = input("Path to Google credentials JSON (or press Enter to skip): ").strip()
            if cred_file:
                self.config["google"]["credentials_file"] = cred_file
            
            drive_folder = input("Google Drive folder ID (optional): ").strip()
            if drive_folder:
                self.config["google"]["drive_folder_id"] = drive_folder
        
        # Platform Configuration
        print("\n🌐 PLATFORM CONFIGURATION")
        print("Note: Telegram & Discord work WITHOUT API keys! (Free Mode)\n")
        
        # Telegram
        print("📱 TELEGRAM")
        tg_enabled = input("Enable Telegram? [Y/n]: ").strip().lower()
        if tg_enabled != 'n':
            self.config["platforms"]["telegram"]["enabled"] = True
            tg_token = input("Bot token (optional, can add later): ").strip()
            if tg_token:
                self.config["platforms"]["telegram"]["bot_token"] = tg_token
            tg_channel = input("Channel/Chat ID (optional): ").strip()
            if tg_channel:
                self.config["platforms"]["telegram"]["channel_id"] = tg_channel
        
        # Discord
        print("\n💬 DISCORD")
        dc_enabled = input("Enable Discord? [Y/n]: ").strip().lower()
        if dc_enabled != 'n':
            self.config["platforms"]["discord"]["enabled"] = True
            dc_token = input("Bot token (optional, can add later): ").strip()
            if dc_token:
                self.config["platforms"]["discord"]["bot_token"] = dc_token
            dc_channel = input("Channel ID (optional): ").strip()
            if dc_channel:
                self.config["platforms"]["discord"]["channel_id"] = dc_channel
        
        # YouTube
        print("\n📺 YOUTUBE")
        yt_enabled = input("Enable YouTube? [y/N]: ").strip().lower()
        if yt_enabled == 'y':
            self.config["platforms"]["youtube"]["enabled"] = True
            self.config["platforms"]["youtube"]["auto_upload"] = True
        
        # Schedule
        print("\n⏰ SCHEDULING")
        print(f"Default post times: {', '.join(self.config['schedule']['default_times'])}")
        custom_times = input("Custom times (comma-separated, HH:MM) or press Enter: ").strip()
        if custom_times:
            times = [t.strip() for t in custom_times.split(',')]
            self.config["schedule"]["default_times"] = times
        
        timezone = input(f"Timezone [{self.config['schedule']['timezone']}]: ").strip()
        if timezone:
            self.config["schedule"]["timezone"] = timezone
            self.config["user"]["timezone"] = timezone
        
        # Content Preferences
        print("\n📝 CONTENT PREFERENCES")
        topics = input(f"Topics (comma-separated) [{', '.join(self.config['content']['default_topics'])}]: ").strip()
        if topics:
            self.config["content"]["default_topics"] = [t.strip() for t in topics.split(',')]
        
        tone = input(f"Tone [friendly/professional/casual/enthusiastic] [{self.config['content']['default_tone']}]: ").strip()
        if tone:
            self.config["content"]["default_tone"] = tone
        
        # Automation
        print("\n🤖 AUTOMATION")
        auto_start = input("Auto-start on launch? [Y/n]: ").strip().lower()
        self.config["automation"]["auto_start"] = (auto_start != 'n')
        
        backup = input("Backup to Google Drive? [Y/n]: ").strip().lower()
        self.config["automation"]["backup_to_drive"] = (backup != 'n')
        
        reports = input("Email reports? [Y/n]: ").strip().lower()
        self.config["automation"]["email_reports"] = (reports != 'n')
        
        # Save
        print("\n" + "="*60)
        save = input("💾 Save configuration? [Y/n]: ").strip().lower()
        if save != 'n':
            self.config["created_at"] = datetime.now().isoformat()
            self.save_config()
            print("\n✅ SETUP COMPLETE! 🎉")
            print("🚀 You're ready to automate everything!")
            print("❤️  Remember: Free to Free, Online to Online!\n")
            return True
        else:
            print("\n⚠️  Configuration not saved.")
            return False
    
    def get(self, *keys, default=None) -> Any:
        """Get nested config value"""
        value = self.config
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        return value
    
    def set(self, *args) -> bool:
        """Set nested config value: set(key1, key2, ..., value)"""
        if len(args) < 2:
            return False
        
        keys = args[:-1]
        value = args[-1]
        
        config = self.config
        for key in keys[:-1]:
            if key not in config:
                config[key] = {}
            config = config[key]
        
        config[keys[-1]] = value
        return self.save_config()
    
    def is_platform_enabled(self, platform: str) -> bool:
        """Check if a platform is enabled"""
        return self.get("platforms", platform, "enabled", default=False)
    
    def get_schedule_times(self, platform: Optional[str] = None) -> List[str]:
        """Get posting times for a platform or default"""
        if platform:
            times = self.get("schedule", "platform_specific", platform)
            if times:
                return times
        return self.get("schedule", "default_times", default=["09:00", "12:00", "18:00"])
    
    def validate(self) -> tuple[bool, List[str]]:
        """Validate configuration and return issues"""
        issues = []
        
        # Check required fields
        if not self.config.get("user", {}).get("timezone"):
            issues.append("Timezone not set")
        
        # Check platform configs
        for platform, config in self.config.get("platforms", {}).items():
            if config.get("enabled"):
                if platform == "telegram" and not config.get("bot_token"):
                    if not config.get("use_free_mode"):
                        issues.append(f"Telegram enabled but no bot token (use free mode or add token)")
        
        return (len(issues) == 0), issues


# Initialize global config instance
config_manager = ConfigManager()
