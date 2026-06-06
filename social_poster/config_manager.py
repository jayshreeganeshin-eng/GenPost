"""
Configuration Manager for GenPost
Handles loading and managing configuration settings
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional
import yaml


class ConfigManager:
    """Manages configuration for social media posting and video generation"""
    
    def __init__(self, config_path: str = "config.json"):
        """
        Initialize ConfigManager
        
        Args:
            config_path: Path to configuration file
        """
        self.config_path = Path(config_path)
        self.config: Dict[str, Any] = {}
        self.load_config()
    
    def load_config(self) -> None:
        """Load configuration from file"""
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r') as f:
                    if self.config_path.suffix == '.json':
                        self.config = json.load(f)
                    elif self.config_path.suffix in ['.yaml', '.yml']:
                        self.config = yaml.safe_load(f)
            except Exception as e:
                print(f"Error loading config: {e}")
                self.config = self._default_config()
        else:
            self.config = self._default_config()
            self.save_config()
    
    def _default_config(self) -> Dict[str, Any]:
        """Return default configuration"""
        return {
            "api_keys": {
                "twitter": "",
                "facebook": "",
                "instagram": "",
                "linkedin": "",
                "tiktok": "",
                "pinterest": ""
            },
            "automation": {
                "browser": "chrome",
                "headless": True,
                "delay_between_actions": 2,
                "max_retries": 3
            },
            "video_generation": {
                "default_method": "google_colab",
                "resolution": "1080p",
                "format": "mp4",
                "fps": 30,
                "audio_bitrate": "192k",
                "video_codec": "libx264"
            },
            "telegram": {
                "bot_token": "",
                "channel_id": "",
                "group_id": ""
            },
            "content": {
                "default_language": "en",
                "auto_hashtags": True,
                "max_hashtags": 10,
                "tone": "friendly"
            },
            "scheduling": {
                "timezone": "UTC",
                "default_time": "09:00",
                "batch_size": 5
            }
        }
    
    def save_config(self) -> None:
        """Save configuration to file"""
        try:
            with open(self.config_path, 'w') as f:
                if self.config_path.suffix == '.json':
                    json.dump(self.config, f, indent=2)
                elif self.config_path.suffix in ['.yaml', '.yml']:
                    yaml.dump(self.config, f)
            print(f"Configuration saved to {self.config_path}")
        except Exception as e:
            print(f"Error saving config: {e}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value by dot-notation key
        
        Args:
            key: Dot-notation key (e.g., 'api_keys.twitter')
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
    
    def set(self, key: str, value: Any) -> None:
        """
        Set configuration value by dot-notation key
        
        Args:
            key: Dot-notation key (e.g., 'api_keys.twitter')
            value: Value to set
        """
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
        self.save_config()
    
    def get_api_key(self, platform: str) -> Optional[str]:
        """Get API key for a specific platform"""
        return self.get(f"api_keys.{platform}")
    
    def set_api_key(self, platform: str, api_key: str) -> None:
        """Set API key for a specific platform"""
        self.set(f"api_keys.{platform}", api_key)
    
    def validate_config(self) -> bool:
        """Validate configuration"""
        required_sections = ['api_keys', 'automation', 'video_generation']
        
        for section in required_sections:
            if section not in self.config:
                print(f"Missing required section: {section}")
                return False
        
        return True
    
    def load_from_env(self) -> None:
        """Load configuration from environment variables"""
        env_mapping = {
            'TWITTER_API_KEY': 'api_keys.twitter',
            'FACEBOOK_API_KEY': 'api_keys.facebook',
            'INSTAGRAM_API_KEY': 'api_keys.instagram',
            'LINKEDIN_API_KEY': 'api_keys.linkedin',
            'TIKTOK_API_KEY': 'api_keys.tiktok',
            'TELEGRAM_BOT_TOKEN': 'telegram.bot_token',
            'TELEGRAM_CHANNEL_ID': 'telegram.channel_id'
        }
        
        for env_var, config_key in env_mapping.items():
            value = os.getenv(env_var)
            if value:
                self.set(config_key, value)
    
    def __repr__(self) -> str:
        return f"ConfigManager(config_path={self.config_path})"
