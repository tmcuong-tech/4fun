#!/usr/bin/env python3
"""
Network Utilities
Công cụ mạng cho botnet
"""

import os
import socket
import ipaddress
import subprocess
import re
from typing import Dict, List, Optional, Tuple
from urllib.parse import urlparse

class NetworkUtils:
    """Utilities for network operations"""
    
    @staticmethod
    def get_local_ip() -> str:
        """Get local IP address"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return "127.0.0.1"
    
    @staticmethod
    def get_public_ip() -> Optional[str]:
        """Get public IP address"""
        try:
            import requests
            response = requests.get('https://api.ipify.org', timeout=5)
            if response.status_code == 200:
                return response.text.strip()
        except:
            pass
        return None
    
    @staticmethod
    def get_hostname() -> str:
        """Get hostname"""
        return socket.gethostname()
    
    @staticmethod
    def resolve_host(host: str) -> Optional[str]:
        """Resolve hostname to IP"""
        try:
            return socket.gethostbyname(host)
        except:
            return None
    
    @staticmethod
    def reverse_lookup(ip: str) -> Optional[str]:
        """Reverse DNS lookup"""
        try:
            return socket.gethostbyaddr(ip)[0]
        except:
            return None
    
    @staticmethod
    def is_ip_valid(ip: str) -> bool:
        """Check if IP is valid"""
        try:
            ipaddress.ip_address(ip)
            return True
        except:
            return False
    
    @staticmethod
    def is_port_open(target: str, port: int, timeout: float = 2) -> bool:
        """Check if port is open"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex((target, port))
            sock.close()
            return result == 0
        except:
            return False
    
    @staticmethod
    def get_open_ports(target: str, ports: List[int], timeout: float = 2) -> List[int]:
        """Get list of open ports"""
        open_ports = []
        for port in ports:
            if NetworkUtils.is_port_open(target, port, timeout):
                open_ports.append(port)
        return open_ports
    
    @staticmethod
    def ping(host: str, count: int = 4) -> Tuple[bool, Optional[float]]:
        """Ping host and return avg RTT"""
        try:
            if os.name == 'nt':
                cmd = ['ping', '-n', str(count), host]
            else:
                cmd = ['ping', '-c', str(count), host]
            
            output = subprocess.check_output(cmd, stderr=subprocess.STDOUT,
                                            universal_newlines=True, timeout=10)
            
            # Parse ping output
            if 'TTL' in output or 'ttl' in output:
                # Extract average time
                if os.name == 'nt':
                    match = re.search(r'Average = (\d+)ms', output)
                else:
                    match = re.search(r'min/avg/max = [\d.]+/([\d.]+)/[\d.]+ ms', output)
                
                if match:
                    return True, float(match.group(1))
                return True, None
            return False, None
            
        except:
            return False, None
    
    @staticmethod
    def traceroute(host: str, max_hops: int = 30) -> List[Dict]:
        """Perform traceroute"""
        hops = []
        try:
            if os.name == 'nt':
                cmd = ['tracert', '-h', str(max_hops), host]
            else:
                cmd = ['traceroute', '-m', str(max_hops), host]
            
            output = subprocess.check_output(cmd, stderr=subprocess.STDOUT,
                                            universal_newlines=True, timeout=30)
            
            for line in output.split('\n'):
                if os.name == 'nt':
                    match = re.match(r'\s*(\d+)\s+(\d+)\s*ms\s+(\d+)\s*ms\s+(\d+)\s*ms\s+(.*)', line)
                    if match:
                        hops.append({
                            'hop': int(match.group(1)),
                            'rtt1': int(match.group(2)),
                            'rtt2': int(match.group(3)),
                            'rtt3': int(match.group(4)),
                            'host': match.group(5).strip()
                        })
                else:
                    match = re.match(r'\s*(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+(.*)', line)
                    if match:
                        hops.append({
                            'hop': int(match.group(1)),
                            'rtt1': float(match.group(2)),
                            'rtt2': float(match.group(3)),
                            'rtt3': float(match.group(4)),
                            'rtt4': float(match.group(5)),
                            'host': match.group(6).strip()
                        })
            
            return hops
        except:
            return []
    
    @staticmethod
    def get_network_interfaces() -> List[Dict]:
        """Get network interfaces info"""
        interfaces = []
        try:
            if os.name == 'nt':
                # Windows
                import netifaces
                for iface in netifaces.interfaces():
                    addrs = netifaces.ifaddresses(iface)
                    interface = {
                        'name': iface,
                        'ip': addrs.get(netifaces.AF_INET, [{}])[0].get('addr', 'N/A'),
                        'mac': addrs.get(netifaces.AF_LINK, [{}])[0].get('addr', 'N/A')
                    }
                    interfaces.append(interface)
            else:
                # Linux
                result = subprocess.run(['ifconfig'], capture_output=True, text=True)
                current_iface = {}
                for line in result.stdout.split('\n'):
                    if line and not line.startswith(' '):
                        if current_iface:
                            interfaces.append(current_iface)
                        name = line.split(':')[0].strip()
                        current_iface = {'name': name}
                    elif 'inet ' in line:
                        match = re.search(r'inet (\d+\.\d+\.\d+\.\d+)', line)
                        if match:
                            current_iface['ip'] = match.group(1)
                    elif 'ether ' in line:
                        match = re.search(r'ether ([0-9a-f:]+)', line)
                        if match:
                            current_iface['mac'] = match.group(1)
                
                if current_iface:
                    interfaces.append(current_iface)
            
            return interfaces
        except:
            return []
    
    @staticmethod
    def parse_url(url: str) -> Dict:
        """Parse URL and extract components"""
        try:
            parsed = urlparse(url)
            return {
                'scheme': parsed.scheme,
                'host': parsed.hostname,
                'port': parsed.port,
                'path': parsed.path,
                'query': parsed.query,
                'fragment': parsed.fragment
            }
        except:
            return {}

# Global network utils instance
network = NetworkUtils()