#!/usr/bin/env python3
"""
Server Configuration
Cấu hình và quản lý server
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

from modules.config import Config

class ServerManager:
    """Quản lý server"""
    
    def __init__(self):
        self.host = Config.HOST
        self.port = Config.PORT
        self.debug = Config.DEBUG
    
    def start(self):
        """Khởi động server"""
        print(f"\n{'='*60}")
        print("  PHISHING SIMULATION TOOL - SERVER")
        print(f"  Version: {Config.VERSION}")
        print(f"{'='*60}")
        print(f"\n  Server: http://{self.host}:{self.port}")
        print(f"  Dashboard: http://{self.host}:{self.port}/dashboard")
        print(f"  Debug mode: {self.debug}")
        print(f"\n  Logs: {Config.LOG_DIR}")
        print(f"  Credentials: {Config.CREDENTIALS_FILE}")
        print(f"{'='*60}\n")
        
        # Mở trình duyệt
        if Config.AUTO_OPEN_BROWSER:
            time.sleep(2)
            webbrowser.open(f"http://{self.host}:{self.port}")
        
        # Chạy Flask app
        try:
            from app import app
            app.run(
                host=self.host,
                port=self.port,
                debug=self.debug
            )
        except KeyboardInterrupt:
            print("\n\n[!] Server stopped")
            sys.exit(0)
        except Exception as e:
            print(f"\n[!] Error: {e}")
            sys.exit(1)
    
    def check_dependencies(self):
        """Kiểm tra dependencies"""
        try:
            import flask
            print(f"✅ Flask: {flask.__version__}")
        except ImportError:
            print("❌ Flask not installed")
            return False
        
        try:
            import requests
            print(f"✅ Requests: {requests.__version__}")
        except ImportError:
            print("❌ Requests not installed")
            return False
        
        return True
    
    def show_info(self):
        """Hiển thị thông tin server"""
        info = f"""
╔══════════════════════════════════════════════════════════════╗
║              PHISHING SIMULATION TOOL                       ║
║                    v{Config.VERSION}                         ║
╚══════════════════════════════════════════════════════════════╝

📋 Thông tin cấu hình:
  - Server: http://{self.host}:{self.port}
  - Dashboard: http://{self.host}:{self.port}/dashboard
  - Debug: {self.debug}
  - Log dir: {Config.LOG_DIR}

🔑 Token admin:
  - {Config.ADMIN_TOKEN}

⚠️  WARNING: This tool is for educational purposes only!
   Do not use for illegal activities.
        """
        print(info)

def main():
    """Hàm chính"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Phishing Simulation Tool - Server Management"
    )
    parser.add_argument('--start', action='store_true', help='Start server')
    parser.add_argument('--info', action='store_true', help='Show server info')
    parser.add_argument('--check', action='store_true', help='Check dependencies')
    parser.add_argument('--host', default=Config.HOST, help='Server host')
    parser.add_argument('--port', type=int, default=Config.PORT, help='Server port')
    parser.add_argument('--debug', action='store_true', help='Debug mode')
    
    args = parser.parse_args()
    
    # Cập nhật cấu hình
    if args.host:
        Config.HOST = args.host
    if args.port:
        Config.PORT = args.port
    if args.debug:
        Config.DEBUG = True
    
    # Khởi tạo server manager
    manager = ServerManager()
    
    if args.info:
        manager.show_info()
        return
    
    if args.check:
        manager.check_dependencies()
        return
    
    if args.start or not args:
        manager.start()
    
if __name__ == "__main__":
    main()