#!/usr/bin/env python3
"""
Configuration Module
Cấu hình cho ứng dụng
"""

import os
from pathlib import Path

class Config:
    """Cấu hình ứng dụng"""
    
    # Server
    VERSION = "2.1.0"
    HOST = "0.0.0.0"
    PORT = 5000
    DEBUG = True
    SECRET_KEY = "phishing_simulation_secret_key_2024"
    
    # Paths
    BASE_DIR = Path(__file__).parent.parent
    LOG_DIR = BASE_DIR / "logs"
    CREDENTIALS_FILE = LOG_DIR / "credentials.txt"
    STATIC_DIR = BASE_DIR / "static"
    TEMPLATES_DIR = BASE_DIR / "templates"
    
    # URLs
    REDIRECT_URL = "https://www.facebook.com"
    AUTO_OPEN_BROWSER = True
    
    # ===== URL MASKING =====
    USE_MASKING = False  # Bật/tắt URL Masking
    PROXY_LOGIN = False  # Bật/tắt proxy cho login
    REAL_SERVER_URL = "https://akjvcbnvalnvao.com"  # Server thật của bạn
    MASK_DOMAIN = "https://facebook.com"  # Domain muốn hiển thị
    
    # Notifications
    ENABLE_NOTIFICATIONS = False
    NOTIFICATION_WEBHOOK = ""  # Webhook URL
    NOTIFICATION_EMAIL = ""    # Email address
    
    # Security
    ADMIN_TOKEN = "admin_token_12345"
    
    # Logging
    MAX_LOG_ENTRIES = 10000
    LOG_LEVEL = "INFO"
    
    # Create directories
    @classmethod
    def init_dirs(cls):
        """Tạo các thư mục cần thiết"""
        dirs = [
            cls.LOG_DIR,
            cls.STATIC_DIR / "css",
            cls.STATIC_DIR / "js",
            cls.TEMPLATES_DIR
        ]
        
        for dir_path in dirs:
            if not dir_path.exists():
                dir_path.mkdir(parents=True, exist_ok=True)
                print(f"📁 Created: {dir_path}")
    
    @classmethod
    def get_env(cls, key: str, default: str = None) -> str:
        """Lấy biến môi trường"""
        return os.environ.get(key, default)

# Initialize directories
Config.init_dirs()