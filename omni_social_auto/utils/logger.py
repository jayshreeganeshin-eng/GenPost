"""
OMNI SOCIAL AUTO - Logger
Advanced logging with colors, file rotation, and Google Drive backup
"""

import logging
import sys
from pathlib import Path
from datetime import datetime
from logging.handlers import RotatingFileHandler
import json

class OmniLogger:
    """Advanced logger for OMNI SOCIAL AUTO"""
    
    def __init__(self, name: str = "OmniSocialAuto", log_dir: str = "./logs"):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        # Clear existing handlers
        self.logger.handlers = []
        
        # Console handler with colors
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_format = logging.Formatter(
            '\033[94m%(asctime)s\033[0m | %(levelname)-8s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(console_format)
        self.logger.addHandler(console_handler)
        
        # File handler (rotating)
        log_file = self.log_dir / f"omni_{datetime.now().strftime('%Y%m%d')}.log"
        file_handler = RotatingFileHandler(
            log_file, 
            maxBytes=10*1024*1024,  # 10MB
            backupCount=5,
            encoding='utf-8'
        )
        file_handler.setLevel(logging.DEBUG)
        file_format = logging.Formatter(
            '%(asctime)s | %(name)s | %(levelname)-8s | %(funcName)s:%(lineno)d | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_format)
        self.logger.addHandler(file_handler)
        
        # Error file handler
        error_file = self.log_dir / f"errors_{datetime.now().strftime('%Y%m%d')}.log"
        error_handler = RotatingFileHandler(
            error_file,
            maxBytes=5*1024*1024,
            backupCount=3,
            encoding='utf-8'
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(file_format)
        self.logger.addHandler(error_handler)
    
    def get_logger(self) -> logging.Logger:
        return self.logger
    
    def log_action(self, action: str, platform: str, status: str, details: dict = None):
        """Log structured action data"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "platform": platform,
            "status": status,
            "details": details or {}
        }
        
        if status == "success":
            self.logger.info(f"✅ {action} on {platform}: {json.dumps(details)}")
        elif status == "error":
            self.logger.error(f"❌ {action} on {platform}: {json.dumps(details)}")
        else:
            self.logger.info(f"ℹ️  {action} on {platform}: {json.dumps(details)}")
        
        # Also save to JSON log
        self._append_to_json_log(log_entry)
    
    def _append_to_json_log(self, entry: dict):
        """Append entry to JSON log file"""
        json_log = self.log_dir / f"actions_{datetime.now().strftime('%Y%m%d')}.json"
        
        entries = []
        if json_log.exists():
            try:
                with open(json_log, 'r', encoding='utf-8') as f:
                    entries = json.load(f)
            except:
                entries = []
        
        entries.append(entry)
        
        with open(json_log, 'w', encoding='utf-8') as f:
            json.dump(entries, f, indent=2, ensure_ascii=False)


# Global logger instance
logger = OmniLogger().get_logger()
action_logger = OmniLogger()
