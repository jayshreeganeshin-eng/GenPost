"""
Advanced Logger - Comprehensive logging system with colors and file output
"""

import logging
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional
import json


class ColoredFormatter(logging.Formatter):
    """Custom formatter with colors for console output"""
    
    COLORS = {
        'DEBUG': '\033[36m',     # Cyan
        'INFO': '\033[32m',      # Green
        'WARNING': '\033[33m',   # Yellow
        'ERROR': '\033[31m',     # Red
        'CRITICAL': '\033[35m',  # Magenta
        'RESET': '\033[0m'       # Reset
    }
    
    EMOJIS = {
        'DEBUG': '🔍',
        'INFO': '✅',
        'WARNING': '⚠️ ',
        'ERROR': '❌',
        'CRITICAL': '🔥'
    }
    
    def format(self, record):
        log_color = self.COLORS.get(record.levelname, self.COLORS['RESET'])
        emoji = self.EMOJIS.get(record.levelname, '')
        record.levelname = f"{log_color}{emoji} {record.levelname}{self.COLORS['RESET']}"
        return super().format(record)


class InfinityEngineLogger:
    """Main logger for GenPost Infinity"""
    
    def __init__(self, name: str = "GenPost", log_dir: str = "./output/logs"):
        self.name = name
        self.log_dir = Path(log_dir)
        self._ensure_log_dir()
        
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        # Clear existing handlers
        self.logger.handlers.clear()
        
        # Console handler with colors
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_formatter = ColoredFormatter(
            '%(asctime)s | %(levelname)s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(console_formatter)
        self.logger.addHandler(console_handler)
        
        # File handler (detailed logs)
        file_handler = logging.FileHandler(
            self.log_dir / f"{name}_{datetime.now().strftime('%Y%m%d')}.log",
            encoding='utf-8'
        )
        file_handler.setLevel(logging.DEBUG)
        file_formatter = logging.Formatter(
            '%(asctime)s | %(name)s | %(levelname)s | %(funcName)s:%(lineno)d | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_formatter)
        self.logger.addHandler(file_handler)
        
        # JSON log handler for analytics
        json_handler = logging.FileHandler(
            self.log_dir / f"events_{datetime.now().strftime('%Y%m%d')}.jsonl",
            encoding='utf-8'
        )
        json_handler.setLevel(logging.INFO)
        json_handler.setFormatter(logging.Formatter('%(message)s'))
        self.logger.addHandler(json_handler)
    
    def _ensure_log_dir(self):
        """Ensure log directory exists"""
        self.log_dir.mkdir(parents=True, exist_ok=True)
    
    def debug(self, message: str, **kwargs):
        self.logger.debug(message, extra=kwargs if kwargs else {})
    
    def info(self, message: str, **kwargs):
        self.logger.info(message, extra=kwargs if kwargs else {})
        self._log_json('INFO', message, kwargs)
    
    def warning(self, message: str, **kwargs):
        self.logger.warning(message, extra=kwargs if kwargs else {})
        self._log_json('WARNING', message, kwargs)
    
    def error(self, message: str, **kwargs):
        self.logger.error(message, extra=kwargs if kwargs else {})
        self._log_json('ERROR', message, kwargs)
    
    def critical(self, message: str, **kwargs):
        self.logger.critical(message, extra=kwargs if kwargs else {})
        self._log_json('CRITICAL', message, kwargs)
    
    def _log_json(self, level: str, message: str, extra: dict):
        """Log event as JSON for analytics"""
        try:
            json_log = {
                'timestamp': datetime.now().isoformat(),
                'level': level,
                'message': message,
                'extra': extra
            }
            # Find JSON handler and write
            for handler in self.logger.handlers:
                if isinstance(handler, logging.FileHandler) and handler.baseFilename.endswith('.jsonl'):
                    handler.stream.write(json.dumps(json_log, ensure_ascii=False) + '\n')
                    handler.stream.flush()
                    break
        except Exception:
            pass
    
    def log_event(self, event_type: str, data: dict):
        """Log structured event"""
        event = {
            'timestamp': datetime.now().isoformat(),
            'event_type': event_type,
            'data': data
        }
        self.info(f"EVENT: {event_type}", **event)
    
    def get_logs(self, lines: int = 100) -> list:
        """Get recent log entries"""
        log_file = self.log_dir / f"{self.name}_{datetime.now().strftime('%Y%m%d')}.log"
        if not log_file.exists():
            return []
        
        with open(log_file, 'r', encoding='utf-8') as f:
            all_lines = f.readlines()
            return all_lines[-lines:]
    
    def clear_old_logs(self, days: int = 30):
        """Clear logs older than specified days"""
        from datetime import timedelta
        
        cutoff = datetime.now() - timedelta(days=days)
        for log_file in self.log_dir.glob("*.log"):
            if datetime.fromtimestamp(log_file.stat().st_mtime) < cutoff:
                log_file.unlink()
                self.info(f"Cleared old log: {log_file.name}")


# Global logger instance
logger = InfinityEngineLogger()


def get_logger(name: str = "GenPost") -> InfinityEngineLogger:
    """Get or create a logger instance"""
    return InfinityEngineLogger(name)
