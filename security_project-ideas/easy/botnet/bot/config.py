#!/usr/bin/env python3
"""
Bot Configuration
Cấu hình cho bot client
"""

import os
import json
from pathlib import Path
from typing import Dict, Any, Optional

class BotConfig:
    """Cấu hình bot"""
    
    # Server settings
    SERVER_HOST = "127.0.0.1"
    SERVER_PORT = 4444
    USE_SSL = False
    
    # Bot identification
    BOT_ID = None  # Auto-generate if None
    GROUP = "default"
    PRIORITY = 1
    
    # Connection settings
    RECONNECT_INTERVAL = 10  # seconds
    HEARTBEAT_INTERVAL = 30  # seconds
    COMMAND_INTERVAL = 5     # seconds
    MAX_RETRIES = 5
    
    # Encryption
    ENCRYPTION_KEY = b"your_32_byte_encryption_key_here_1234"
    USE_ENCRYPTION = True
    
    # Stealth
    STEALTH_MODE = True
    RANDOM_DELAY = True
    MIN_DELAY = 0.1
    MAX_DELAY = 2.0
    
    # Logging
    LOG_LEVEL = "INFO"
    LOG_FILE = Path("logs/bot.log")
    
    # Modules
    ENABLED_MODULES = {
        'ddos': True,
        'scanner': True,
        'keylogger': False,  # Disabled by default
        'stealth': True
    }
    
    # DDoS settings
    DDOS_MAX_THREADS = 100
    DDOS_DEFAULT_DURATION = 30
    
    # Scanner settings
    SCAN_MAX_THREADS = 50
    SCAN_TIMEOUT = 2
    SCAN_DEFAULT_PORTS = [21, 22, 23, 25, 53, 80, 110, 111, 135, 139, 143, 
                          443, 445, 993, 995, 1723, 3306, 3389, 5432, 5900, 
                          8080, 8443]
    
    @classmethod
    def load(cls, config_file: Optional[str] = None):
        """Load configuration from file"""
        if config_file and Path(config_file).exists():
            try:
                with open(config_file, 'r') as f:
                    config = json.load(f)
                    for key, value in config.items():
                        if hasattr(cls, key):
                            # Handle nested dicts
                            if isinstance(value, dict) and hasattr(cls, key):
                                current = getattr(cls, key)
                                if isinstance(current, dict):
                                    current.update(value)
                                else:
                                    setattr(cls, key, value)
                            else:
                                setattr(cls, key, value)
            except Exception as e:
                print(f"[-] Error loading config: {e}")
    
    @classmethod
    def save(cls, config_file: str = "bot_config.json"):
        """Save configuration to file"""
        config = {
            key: value for key, value in cls.__dict__.items()
            if not key.startswith("_") and not callable(value)
        }
        try:
            with open(config_file, 'w') as f:
                json.dump(config, f, indent=4)
        except Exception as e:
            print(f"[-] Error saving config: {e}")
    
    @classmethod
    def get_log_path(cls) -> Path:
        """Get log file path"""
        cls.LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
        return cls.LOG_FILE

# Load default config
BotConfig.load()