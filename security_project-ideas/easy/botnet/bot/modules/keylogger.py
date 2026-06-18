#!/usr/bin/env python3
"""
Keylogger Module
Module ghi lại phím bấm cho bot (Giáo dục)
"""

import os
import sys
import threading
import time
from datetime import datetime
from typing import Dict, Optional  # ← Thêm dòng này

class KeyloggerModule:
    """Module keylogger (chỉ dùng cho giáo dục)"""
    
    def __init__(self):
        self.running = False
        self.log_file = None
        self.thread = None
    
    def start(self, log_file: str = None) -> Dict:  # ← Thêm Dict
        """Bắt đầu keylogger"""
        if self.running:
            return {'error': 'Keylogger already running'}
        
        self.running = True
        
        if not log_file:
            log_file = f"keylog_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        self.log_file = log_file
        
        # Start keylogger thread
        self.thread = threading.Thread(target=self._keylogger_loop)
        self.thread.daemon = True
        self.thread.start()
        
        return {
            'success': True,
            'message': 'Keylogger started',
            'log_file': self.log_file
        }
    
    def stop(self) -> Dict:  # ← Thêm Dict
        """Dừng keylogger"""
        self.running = False
        if self.thread:
            self.thread.join(timeout=2)
        
        return {
            'success': True,
            'message': 'Keylogger stopped',
            'log_file': self.log_file
        }
    
    def _keylogger_loop(self):
        """Keylogger loop - Giáo dục"""
        while self.running:
            try:
                with open(self.log_file, 'a') as f:
                    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    f.write(f'[{timestamp}] Keylogger is active (simulated)\n')
                time.sleep(60)
            except Exception:
                time.sleep(60)
    
    def get_logs(self) -> str:
        """Đọc logs keylogger"""
        if self.log_file and os.path.exists(self.log_file):
            with open(self.log_file, 'r') as f:
                return f.read()
        return 'No logs available'