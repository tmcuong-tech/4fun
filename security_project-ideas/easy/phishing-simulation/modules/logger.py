#!/usr/bin/env python3
"""
Logger Module
Quản lý logging và lưu trữ thông tin
"""

import os
import json
import datetime
import hashlib
from pathlib import Path
from typing import Dict, List, Any, Optional

from .config import Config

class Logger:
    """Quản lý logging"""
    
    def __init__(self):
        self.log_file = Config.CREDENTIALS_FILE
        self.max_entries = Config.MAX_LOG_ENTRIES
    
    def log_credential(self, email: str, password: str, ip: str, 
                       user_agent: str, timestamp: str) -> None:
        """Ghi log thông tin đăng nhập"""
        
        log_entry = {
            'timestamp': timestamp,
            'email': email,
            'password': password,
            'ip': ip,
            'user_agent': user_agent,
            'id': hashlib.md5(f"{timestamp}{email}{ip}".encode()).hexdigest()[:8]
        }
        
        # Ghi vào file
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry, ensure_ascii=False) + '\n')
            
            # Giới hạn số dòng
            self._trim_logs()
            
            # In ra console
            self._print_log(log_entry)
            
        except Exception as e:
            print(f"Error writing log: {e}")
    
    def _print_log(self, entry: Dict) -> None:
        """In log ra console"""
        print(f"""
{'-'*60}
[+] ID: {entry.get('id', 'N/A')}
[+] Time: {entry.get('timestamp', 'N/A')}
[+] IP: {entry.get('ip', 'N/A')}
[+] Email: {entry.get('email', 'N/A')}
[+] Password: {entry.get('password', 'N/A')}
[+] UA: {entry.get('user_agent', 'N/A')[:50]}...
{'-'*60}
""")
    
    def get_logs(self, limit: int = 100) -> List[Dict]:
        """Lấy danh sách logs"""
        logs = []
        
        if not self.log_file.exists():
            return logs
        
        try:
            with open(self.log_file, 'r', encoding='utf-8') as f:
                for line in f:
                    try:
                        log = json.loads(line.strip())
                        logs.append(log)
                    except json.JSONDecodeError:
                        continue
            
            # Giới hạn số lượng
            return logs[-limit:]
            
        except Exception as e:
            print(f"Error reading logs: {e}")
            return logs
    
    def get_stats(self) -> Dict[str, Any]:
        """Lấy thống kê"""
        logs = self.get_logs(limit=self.max_entries)
        
        stats = {
            'total': len(logs),
            'unique_ips': len(set(log.get('ip', '') for log in logs)),
            'unique_emails': len(set(log.get('email', '') for log in logs)),
            'last_hour': 0,
            'last_day': 0,
            'today': 0
        }
        
        if logs:
            now = datetime.datetime.now()
            today_str = now.strftime("%Y-%m-%d")
            
            for log in logs:
                try:
                    log_time = datetime.datetime.strptime(
                        log.get('timestamp', ''),
                        "%Y-%m-%d %H:%M:%S"
                    )
                    
                    # Today
                    if log_time.strftime("%Y-%m-%d") == today_str:
                        stats['today'] += 1
                    
                    # Last 24 hours
                    if (now - log_time).total_seconds() < 86400:
                        stats['last_day'] += 1
                    
                    # Last hour
                    if (now - log_time).total_seconds() < 3600:
                        stats['last_hour'] += 1
                        
                except:
                    continue
        
        return stats
    
    def clear_logs(self) -> None:
        """Xóa logs"""
        if self.log_file.exists():
            self.log_file.unlink()
            print("✅ Logs cleared")
    
    def _trim_logs(self) -> None:
        """Giới hạn số dòng trong log"""
        if not self.log_file.exists():
            return
        
        try:
            with open(self.log_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            if len(lines) > self.max_entries:
                # Giữ lại các dòng mới nhất
                lines = lines[-self.max_entries:]
                
                with open(self.log_file, 'w', encoding='utf-8') as f:
                    f.writelines(lines)
                    
        except Exception as e:
            print(f"Error trimming logs: {e}")
    
    def log_error(self, error: str) -> None:
        """Ghi log lỗi"""
        error_entry = {
            'timestamp': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'type': 'ERROR',
            'message': str(error)
        }
        
        try:
            error_file = Config.LOG_DIR / "errors.log"
            with open(error_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(error_entry, ensure_ascii=False) + '\n')
        except:
            pass