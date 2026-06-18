#!/usr/bin/env python3
"""
Scanner Module
Module quét port cho bot
"""

import socket
import threading
import queue
from typing import List, Dict  # ← Thêm dòng này

class ScannerModule:
    """Module quét port"""
    
    def __init__(self):
        self.results = []
    
    def scan(self, target: str, ports: List[int] = None) -> Dict:  # ← Thêm Dict
        """Quét port trên target"""
        if ports is None:
            ports = [21, 22, 23, 25, 53, 80, 110, 111, 135, 139, 143, 443, 445,
                    993, 995, 1723, 3306, 3389, 5432, 5900, 8080, 8443]
        
        self.results = []
        
        # Use threading for faster scanning
        threads = []
        q = queue.Queue()
        
        # Add ports to queue
        for port in ports:
            q.put(port)
        
        # Create threads
        for _ in range(min(50, len(ports))):
            t = threading.Thread(target=self._scan_worker, args=(target, q))
            t.daemon = True
            t.start()
            threads.append(t)
        
        # Wait for completion
        q.join()
        
        return {
            'target': target,
            'open_ports': self.results,
            'count': len(self.results)
        }
    
    def _scan_worker(self, target: str, q: queue.Queue):
        """Worker thread for scanning"""
        while True:
            try:
                port = q.get(timeout=1)
                if self._check_port(target, port):
                    self.results.append(port)
                q.task_done()
            except queue.Empty:
                break
            except Exception:
                q.task_done()
    
    def _check_port(self, target: str, port: int) -> bool:
        """Check if port is open"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result = sock.connect_ex((target, port))
            sock.close()
            return result == 0
        except:
            return False