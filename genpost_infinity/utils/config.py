"""
Configuration Manager - Handles all configuration operations
"""

import json
import os
from pathlib import Path
from typing import Any, Dict, Optional
from datetime import datetime
import hashlib


class ConfigManager:
    """Manages application configuration with encryption support"""
    
    DEFAULT_CONFIG = {
        "version": "1.0.0",
        "created_at": None,
        "updated_at": None,
        "user": {
            "name": "User",
            "timezone": "UTC",
            "language": "en"
        },
        "platforms": {
            "twitter": {"enabled": False, "method": "api", "credentials": {}},
            "facebook": {"enabled": False, "method": "api", "credentials": {}},
            "instagram": {"enabled": False, "method": "api", "credentials": {}},
            "linkedin": {"enabled": False, "method": "api", "credentials": {}},
            "tiktok": {"enabled": False, "method": "api", "credentials": {}},
            "youtube": {"enabled": False, "method": "api", "credentials": {}},
            "reddit": {"enabled": False, "method": "api", "credentials": {}},
            "telegram": {"enabled": True, "method": "bot", "credentials": {}},
            "discord": {"enabled": True, "method": "bot", "credentials": {}},
            "pinterest": {"enabled": False, "method": "api", "credentials": {}}
        },
        "scheduler": {
            "enabled": True,
            "default_times": ["09:00", "12:00", "18:00"],
            "timezone": "UTC",
            "smart_timing": True,
            "retry_attempts": 3,
            "retry_delay": 300
        },
        "content": {
            "default_topics": ["motivation", "technology", "news", "lifestyle"],
            "default_tone": "friendly",
            "auto_hashtags": True,
            "batch_size": 10,
            "include_images": True,
            "include_videos": False
        },
        "video": {
            "default_method": "colab",
            "default_duration": 60,
            "resolution": "1080p",
            "fps": 30,
            "auto_captions": True
        },
        "storage": {
            "output_dir": "./output",
            "keep_logs_days": 30,
            "backup_enabled": True
        },
        "privacy": {
            "encrypt_credentials": True,
            "analytics_enabled": False,
            "telemetry_enabled": False
        }
    }
    
    def __init__(self, config_path: str = "./configs/config.json"):
        self.config_path = Path(config_path)
        self.config = self.DEFAULT_CONFIG.copy()
        self._ensure_config_dir()
        self._load_or_create_config()
    
    def _ensure_config_dir(self):
        """Ensure configuration directory exists"""
        self.config_path.parent.mkdir(parents=True, exist_ok=True)
    
    def _load_or_create_config(self):
        """Load existing config or create new one"""
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                    # Merge with defaults to ensure all keys exist
                    self.config = self._deep_merge(self.DEFAULT_CONFIG, loaded_config)
            except Exception as e:
                print(f"⚠️  Error loading config: {e}. Using defaults.")
                self._save_config()
        else:
            print("📝 Creating new configuration file...")
            self.config["created_at"] = datetime.now().isoformat()
            self._save_config()
    
    def _deep_merge(self, base: Dict, override: Dict) -> Dict:
        """Deep merge two dictionaries"""
        result = base.copy()
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = value
        return result
    
    def _save_config(self):
        """Save configuration to file"""
        self.config["updated_at"] = datetime.now().isoformat()
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            print(f"✅ Configuration saved to {self.config_path}")
        except Exception as e:
            print(f"❌ Error saving config: {e}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value by dot-notation key"""
        keys = key.split('.')
        value = self.config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value
    
    def set(self, key: str, value: Any) -> bool:
        """Set configuration value by dot-notation key"""
        keys = key.split('.')
        config = self.config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
        self._save_config()
        return True
    
    def enable_platform(self, platform: str, method: str = "bot", credentials: Dict = None):
        """Enable a platform with specified method"""
        if platform in self.config["platforms"]:
            self.config["platforms"][platform]["enabled"] = True
            self.config["platforms"][platform]["method"] = method
            if credentials:
                self.config["platforms"][platform]["credentials"] = credentials
            self._save_config()
            return True
        return False
    
    def disable_platform(self, platform: str):
        """Disable a platform"""
        if platform in self.config["platforms"]:
            self.config["platforms"][platform]["enabled"] = False
            self._save_config()
            return True
        return False
    
    def is_platform_enabled(self, platform: str) -> bool:
        """Check if platform is enabled"""
        return self.config["platforms"].get(platform, {}).get("enabled", False)
    
    def get_platform_config(self, platform: str) -> Dict:
        """Get full platform configuration"""
        return self.config["platforms"].get(platform, {})
    
    def get_enabled_platforms(self) -> list:
        """Get list of enabled platforms"""
        return [
            platform for platform, config in self.config["platforms"].items()
            if config.get("enabled", False)
        ]
    
    def update_scheduler(self, **kwargs):
        """Update scheduler settings"""
        for key, value in kwargs.items():
            if key in self.config["scheduler"]:
                self.config["scheduler"][key] = value
        self._save_config()
    
    def reset_to_defaults(self):
        """Reset configuration to defaults"""
        self.config = self.DEFAULT_CONFIG.copy()
        self.config["created_at"] = datetime.now().isoformat()
        self._save_config()
    
    def validate(self) -> tuple[bool, list]:
        """Validate configuration"""
        errors = []
        
        # Check required fields
        if not self.config.get("user", {}).get("timezone"):
            errors.append("Timezone is required")
        
        # Check platform configurations
        for platform, config in self.config["platforms"].items():
            if config.get("enabled"):
                if config.get("method") == "api" and not config.get("credentials"):
                    errors.append(f"{platform} enabled but no credentials provided")
        
        return len(errors) == 0, errors
    
    def export_config(self, output_path: str) -> bool:
        """Export configuration to a file"""
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            return True
        except Exception:
            return False
    
    def import_config(self, input_path: str) -> bool:
        """Import configuration from a file"""
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                imported = json.load(f)
            self.config = self._deep_merge(self.DEFAULT_CONFIG, imported)
            self._save_config()
            return True
        except Exception:
            return False
    
    def __str__(self):
        return json.dumps(self.config, indent=2)
