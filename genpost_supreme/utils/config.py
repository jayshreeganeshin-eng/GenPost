"""Configuration Manager for GenPost Supreme

Handles all configuration settings with support for multiple platforms,
schedulers, and content preferences.
"Free to Free, Online to Online, Generate to Post!"
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime, timedelta


DEFAULT_CONFIG = {
    "version": "3.0.0",
    "setup_completed": False,
    "platforms": {
        "twitter": {
            "enabled": True,
            "use_api": False,
            "api_key": "",
            "api_secret": "",
            "access_token": "",
            "access_token_secret": "",
            "bearer_token": ""
        },
        "facebook": {
            "enabled": False,
            "use_api": False,
            "page_id": "",
            "access_token": ""
        },
        "instagram": {
            "enabled": False,
            "use_api": False,
            "username": "",
            "password": "",
            "access_token": ""
        },
        "linkedin": {
            "enabled": True,
            "use_api": False,
            "client_id": "",
            "client_secret": "",
            "access_token": ""
        },
        "tiktok": {
            "enabled": False,
            "use_api": False,
            "client_key": "",
            "client_secret": "",
            "access_token": ""
        },
        "telegram": {
            "enabled": True,
            "use_api": True,
            "bot_token": "",
            "channel_id": ""
        },
        "discord": {
            "enabled": True,
            "use_api": True,
            "bot_token": "",
            "channel_id": ""
        },
        "reddit": {
            "enabled": False,
            "use_api": False,
            "client_id": "",
            "client_secret": "",
            "username": "",
            "password": "",
            "subreddit": ""
        },
        "youtube": {
            "enabled": False,
            "use_api": False,
            "api_key": "",
            "client_id": "",
            "client_secret": ""
        },
        "pinterest": {
            "enabled": False,
            "use_api": False,
            "access_token": ""
        }
    },
    "scheduler": {
        "enabled": True,
        "timezone": "UTC",
        "post_times": ["09:00", "12:00", "18:00"],
        "interval_minutes": 180,
        "max_posts_per_day": 10
    },
    "content": {
        "default_tone": "friendly",
        "languages": ["en"],
        "auto_hashtags": True,
        "include_emojis": True,
        "topics": ["technology", "motivation", "news"],
        "max_hashtags": 10
    },
    "video": {
        "method": "colab",
        "resolution": "1080p",
        "duration_seconds": 30,
        "output_dir": "generated_videos"
    },
    "automation": {
        "auto_retry": True,
        "max_retries": 3,
        "retry_delay_seconds": 60,
        "log_level": "INFO",
        "notify_on_error": True
    },
    "tier": {
        "current": "free_unlimited",
        "credits": -1,  # -1 means unlimited
        "features": {
            "ai_models": ["gpt-4", "claude", "gemini", "llama", "mistral"],
            "platforms": "all",
            "scheduling": "unlimited",
            "storage": "local"
        }
    }
}


class ConfigManager:
    """
    Manages configuration for GenPost Supreme.
    
    Features:
    - Dot notation access (e.g., config.get('platforms.telegram.enabled'))
    - Merge with defaults on load
    - Auto-save on changes
    - Setup completion tracking
    """
    
    def __init__(self, config_path: str = "config.json"):
        """
        Initialize the configuration manager.
        
        Args:
            config_path: Path to the configuration file
        """
        self.config_path = Path(config_path)
        self.config = DEFAULT_CONFIG.copy()
        self.load()
    
    def load(self) -> Dict[str, Any]:
        """Load configuration from file"""
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r') as f:
                    saved_config = json.load(f)
                    self._merge_config(saved_config)
                print(f"✅ Configuration loaded from {self.config_path}")
            except Exception as e:
                print(f"⚠️ Error loading config: {e}. Using defaults.")
        else:
            print("ℹ️ No config file found. Using defaults. Run --setup to configure.")
        return self.config
    
    def _merge_config(self, saved: Dict[str, Any]):
        """Merge saved config with defaults"""
        for key, value in saved.items():
            if key in self.config:
                if isinstance(value, dict) and isinstance(self.config[key], dict):
                    self.config[key].update(value)
                else:
                    self.config[key] = value
    
    def save(self) -> bool:
        """Save configuration to file"""
        try:
            with open(self.config_path, 'w') as f:
                json.dump(self.config, f, indent=2)
            print(f"✅ Configuration saved to {self.config_path}")
            return True
        except Exception as e:
            print(f"❌ Error saving config: {e}")
            return False
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value by dot notation key.
        
        Args:
            key: Dot-separated key path (e.g., 'platforms.telegram.enabled')
            default: Default value if key not found
            
        Returns:
            Configuration value or default
        """
        keys = key.split('.')
        value = self.config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value
    
    def set(self, key: str, value: Any) -> bool:
        """
        Set configuration value by dot notation key.
        
        Args:
            key: Dot-separated key path
            value: Value to set
            
        Returns:
            True if successful
        """
        keys = key.split('.')
        config = self.config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
        return True
    
    def is_platform_enabled(self, platform: str) -> bool:
        """Check if a platform is enabled"""
        return self.get(f'platforms.{platform}.enabled', False)
    
    def uses_api(self, platform: str) -> bool:
        """Check if platform uses API or bot method"""
        return self.get(f'platforms.{platform}.use_api', False)
    
    def get_platform_credentials(self, platform: str) -> Dict[str, str]:
        """Get credentials for a platform"""
        return self.get(f'platforms.{platform}', {})
    
    def mark_setup_complete(self):
        """Mark setup as completed"""
        self.config['setup_completed'] = True
        self.save()
    
    def is_setup_complete(self) -> bool:
        """Check if setup is complete"""
        return self.config.get('setup_completed', False)
    
    def get_next_post_time(self) -> Optional[datetime]:
        """Get next scheduled post time"""
        times = self.get('scheduler.post_times', ['09:00'])
        now = datetime.now()
        
        for time_str in times:
            hour, minute = map(int, time_str.split(':'))
            post_time = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
            if post_time > now:
                return post_time
        
        # If no time today, return first time tomorrow
        hour, minute = map(int, times[0].split(':'))
        tomorrow = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
        tomorrow += timedelta(days=1)
        return tomorrow
    
    def get_enabled_platforms(self) -> list:
        """Get list of enabled platforms"""
        enabled = []
        platforms = self.get('platforms', {})
        for platform, config in platforms.items():
            if config.get('enabled', False):
                enabled.append(platform)
        return enabled
    
    def get_tier_info(self) -> Dict[str, Any]:
        """Get current tier information"""
        return self.get('tier', {})


# Singleton instance
_config_instance: Optional[ConfigManager] = None


def get_config(config_path: str = "config.json") -> ConfigManager:
    """
    Get singleton config instance.
    
    Args:
        config_path: Path to configuration file
        
    Returns:
        ConfigManager instance
    """
    global _config_instance
    if _config_instance is None:
        _config_instance = ConfigManager(config_path)
    return _config_instance
