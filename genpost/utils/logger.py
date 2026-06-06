"""Logging Utility for GenPost"""

import logging
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional

class GenPostLogger:
    """Custom logger for GenPost"""
    
    def __init__(self, name: str = "GenPost", log_file: Optional[str] = None, level: str = "INFO"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(getattr(logging, level.upper()))
        
        # Clear existing handlers
        self.logger.handlers = []
        
        # Console handler with colors
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.DEBUG)
        console_format = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(console_format)
        self.logger.addHandler(console_handler)
        
        # File handler if specified
        if log_file:
            log_path = Path(log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)
            file_handler = logging.FileHandler(log_path)
            file_handler.setLevel(logging.DEBUG)
            file_format = logging.Formatter(
                '%(asctime)s | %(name)s | %(levelname)-8s | %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S'
            )
            file_handler.setFormatter(file_format)
            self.logger.addHandler(file_handler)
    
    def get_logger(self) -> logging.Logger:
        return self.logger
    
    def info(self, message: str):
        self.logger.info(f"✅ {message}")
    
    def success(self, message: str):
        self.logger.info(f"🎉 {message}")
    
    def warning(self, message: str):
        self.logger.warning(f"⚠️ {message}")
    
    def error(self, message: str):
        self.logger.error(f"❌ {message}")
    
    def debug(self, message: str):
        self.logger.debug(f"🔍 {message}")


# Global logger instance
_logger: Optional[GenPostLogger] = None

def get_logger(log_file: Optional[str] = None, level: str = "INFO") -> GenPostLogger:
    """Get or create logger instance"""
    global _logger
    if _logger is None:
        _logger = GenPostLogger(log_file=log_file, level=level)
    return _logger
