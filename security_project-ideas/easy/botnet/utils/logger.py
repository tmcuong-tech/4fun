#!/usr/bin/env python3
"""
Logger Utility
Công cụ logging cho botnet
"""

import os
import sys
import json
import time
import logging
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any

class Logger:
    """Quản lý logging cho botnet"""
    
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self, log_file: Optional[str] = None, level: str = "INFO"):
        if hasattr(self, 'initialized'):
            return
        
        self.initialized = True
        self.log_file = log_file
        self.level = getattr(logging, level.upper(), logging.INFO)
        
        # Setup logger
        self.logger = logging.getLogger('BotNet')
        self.logger.setLevel(self.level)
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(self.level)
        console_format = logging.Formatter(
            '%(asctime)s [%(levelname)s] %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(console_format)
        self.logger.addHandler(console_handler)
        
        # File handler
        if log_file:
            log_path = Path(log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)
            
            file_handler = logging.FileHandler(log_file, encoding='utf-8')
            file_handler.setLevel(self.level)
            file_format = logging.Formatter(
                '%(asctime)s [%(levelname)s] %(filename)s:%(lineno)d - %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S'
            )
            file_handler.setFormatter(file_format)
            self.logger.addHandler(file_handler)
    
    @classmethod
    def get_instance(cls):
        """Get singleton instance"""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    def debug(self, message: str):
        """Log debug message"""
        self.logger.debug(message)
    
    def info(self, message: str):
        """Log info message"""
        self.logger.info(message)
    
    def warning(self, message: str):
        """Log warning message"""
        self.logger.warning(message)
    
    def error(self, message: str):
        """Log error message"""
        self.logger.error(message)
    
    def critical(self, message: str):
        """Log critical message"""
        self.logger.critical(message)
    
    def log_json(self, data: Dict[str, Any]):
        """Log JSON data"""
        try:
            json_str = json.dumps(data, indent=2, ensure_ascii=False)
            self.info(f"JSON Data:\n{json_str}")
        except Exception as e:
            self.error(f"Failed to log JSON: {e}")
    
    def log_exception(self, e: Exception, context: str = ""):
        """Log exception with context"""
        self.error(f"Exception in {context}: {str(e)}")
        self.logger.exception(f"Stack trace for exception in {context}")
    
    def log_bot_activity(self, bot_id: str, activity: str, details: Dict = None):
        """Log bot activity"""
        message = f"Bot {bot_id}: {activity}"
        if details:
            message += f" - {json.dumps(details)}"
        self.info(message)
    
    def log_command(self, bot_id: str, command: str, result: Any = None):
        """Log command execution"""
        message = f"Bot {bot_id} executed: {command}"
        if result:
            message += f" -> {result}"
        self.info(message)
    
    def clear_logs(self):
        """Clear log file"""
        if self.log_file and Path(self.log_file).exists():
            try:
                with open(self.log_file, 'w') as f:
                    f.write('')
                self.info("Logs cleared")
            except Exception as e:
                self.error(f"Failed to clear logs: {e}")

# Global logger instance
logger = Logger.get_instance()