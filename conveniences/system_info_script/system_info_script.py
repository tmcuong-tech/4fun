#!/usr/bin/env python3
"""
System Info Script - Hiển thị từng dòng đơn giản, không JSON
"""

import platform
import psutil
import datetime
import os
import subprocess
import socket
import shutil
import json
import argparse
import sys
import time
from typing import List, Dict, Any, Optional, Tuple

# --- Cấu hình màu sắc ---
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    RESET = '\033[0m'
    
    @staticmethod
    def disable():
        for attr in ['HEADER', 'BLUE', 'CYAN', 'GREEN', 'YELLOW', 'RED', 'BOLD', 'DIM', 'RESET']:
            setattr(Colors, attr, '')

class SystemInfo:
    VERSION = "1.0.0"
    
    def __init__(self, mode: str = "normal"):
        self.mode = mode
        self.info = {}
        self.collect_info()
    
    def collect_info(self):
        if self.mode == "short":
            self.collect_short_info()
        elif self.mode == "all":
            self.collect_all_detailed()
        else:
            self.collect_normal_info()
    
    def collect_short_info(self):
        """Chỉ thông tin cơ bản nhất"""
        self.info['User'] = self._get_user()
        self.info['Hostname'] = socket.gethostname()
        self.info['OS'] = self.get_os_info()
        self.info['Kernel'] = self.get_kernel_info()
        self.info['Uptime'] = self.get_uptime()
        self.info['Shell'] = self.get_shell_info()
        self.info['CPU'] = self.get_cpu_info()
        self.info['Memory'] = self.get_memory_info()
        self.info['Local IP'] = self.get_local_ip()
    
    def collect_normal_info(self):
        """Thu thập thông tin đầy đủ (mặc định)"""
        self.collect_short_info()
        self.info['Display'] = self.get_display_info()
        self.info['WM'] = self.get_window_manager()
        self.info['Theme'] = self.get_theme_info()
        self.info['Terminal'] = self.get_terminal_info()
        self.info['GPU'] = self.get_gpu_info()
        self.info['Swap'] = self.get_swap_info()
        self.info['Disk'] = self.get_disk_info()
        self.info['Battery'] = self.get_battery_info()
        self.info['Locale'] = self.get_locale_info()
    
    def collect_all_detailed(self):
        """Thu thập TẤT CẢ thông tin chi tiết"""
        self.collect_normal_info()
        
        # Thông tin chi tiết (ĐÃ THÊM LẠI)
        self.info['Boot Time'] = self.get_boot_time()
        self.info['Architecture'] = platform.architecture()[0]
        self.info['Machine'] = platform.machine()
        self.info['Processor'] = platform.processor()
        
        # Python info (ĐÃ THÊM LẠI)
        self.info['Python Version'] = platform.python_version()
        self.info['Python Compiler'] = platform.python_compiler()
        self.info['Python Build'] = platform.python_build()[0]
        
        # Node (ĐÃ THÊM LẠI)
        self.info['Node'] = platform.node()
        self.info['Platform'] = platform.platform()
        
        # Network chi tiết (ĐÃ THÊM LẠI All Networks)
        self.info['All Networks'] = self.get_all_networks_simple()
        self.info['Public IP'] = self.get_public_ip()
        self.info['MAC Address'] = self.get_mac_address()
        self.info['Default Gateway'] = self.get_default_gateway()
        self.info['DNS Servers'] = self.get_dns_servers()
        
        # Disk chi tiết
        self.info['Disk IO'] = self.get_disk_io_stats()
        self.info['Disk Partitions'] = self.get_disk_partitions_simple()
        
        # Memory chi tiết
        self.info['Memory Detailed'] = self.get_memory_detailed()
        self.info['Swap Detailed'] = self.get_swap_detailed()
        
        # CPU chi tiết
        self.info['CPU Stats'] = self.get_cpu_stats()
        self.info['CPU Freq Per Core'] = self.get_cpu_freq_per_core()
        self.info['CPU Loadavg'] = self.get_cpu_loadavg()
        
        # Process & Services
        self.info['Top Processes'] = self.get_top_processes_simple()
        self.info['Process Count'] = len(psutil.pids())
        self.info['Boot Services'] = self.get_boot_services()
        
        # Environment
        self.info['Env Vars'] = self.get_env_vars_simple()
        self.info['Path Dirs'] = len(os.environ.get('PATH', '').split(os.pathsep))
        
        # Hardware chi tiết
        self.info['Sensors'] = self.get_sensors()
        self.info['Fans'] = self.get_fans()
        self.info['Temperature'] = self.get_temperature()
        
        # Users
        self.info['Logged Users'] = self.get_logged_users()
        
        # Security
        self.info['SELinux'] = self.get_selinux_status()
        self.info['Firewall Status'] = self.get_firewall_status()
        
        # File system
        self.info['Mounts'] = len(psutil.disk_partitions(all=True))
        
        # Time
        self.info['Timezone'] = self.get_timezone()
        self.info['Time Now'] = datetime.datetime.now().isoformat()
    
    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    
    def _get_user(self) -> str:
        for key in ('USER', 'USERNAME', 'LOGNAME'):
            if val := os.environ.get(key):
                return val
        try:
            return os.getlogin()
        except:
            return 'unknown'
    
    def _run(self, cmd: list, timeout: int = 3) -> str:
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
            return result.stdout.strip() if result.returncode == 0 else ''
        except:
            return ''
    
    def _bytes_to_human(self, b: int) -> str:
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if b < 1024:
                return f"{b:.2f} {unit}"
            b /= 1024
        return f"{b:.2f} PB"
    
    # ------------------------------------------------------------------
    # Basic Collectors
    # ------------------------------------------------------------------
    
    def get_os_info(self) -> str:
        sys = platform.system()
        if sys == 'Windows':
            try:
                import winreg
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r'SOFTWARE\Microsoft\Windows NT\CurrentVersion')
                product_name = winreg.QueryValueEx(key, 'ProductName')[0]
                build = int(winreg.QueryValueEx(key, 'CurrentBuildNumber')[0])
                display_ver = ''
                try:
                    display_ver = winreg.QueryValueEx(key, 'DisplayVersion')[0]
                except:
                    pass
                if build >= 22000:
                    win_name = product_name.replace('Windows 10', 'Windows 11')
                else:
                    win_name = product_name
                ver_str = f' {display_ver}' if display_ver else ''
                return f'{win_name}{ver_str} (Build {build})'
            except:
                return f'Windows {platform.release()}'
        if sys == 'Linux':
            try:
                with open('/etc/os-release') as f:
                    for line in f:
                        if line.startswith('PRETTY_NAME='):
                            return line.split('=', 1)[1].strip().strip('"')
            except:
                pass
            return f'Linux {platform.release()}'
        if sys == 'Darwin':
            ver = platform.mac_ver()[0]
            return f'macOS {ver}' if ver else 'macOS'
        return f'{sys} {platform.release()}'
    
    def get_kernel_info(self) -> str:
        if platform.system() == 'Windows':
            return f'NT {platform.version()}'
        return platform.release()
    
    def get_uptime(self) -> str:
        seconds = int(time.time() - psutil.boot_time())
        days, rem = divmod(seconds, 86400)
        hours, rem = divmod(rem, 3600)
        minutes, _ = divmod(rem, 60)
        parts = []
        if days: parts.append(f'{days}d')
        if hours: parts.append(f'{hours}h')
        parts.append(f'{minutes}m')
        return ' '.join(parts)
    
    def get_boot_time(self) -> str:
        return datetime.datetime.fromtimestamp(psutil.boot_time()).strftime('%Y-%m-%d %H:%M:%S')
    
    def get_shell_info(self) -> str:
        if platform.system() == 'Windows':
            ps_ver = self._run(['powershell', '-NoProfile', '-Command', '$PSVersionTable.PSVersion.ToString()'])
            return f'PowerShell {ps_ver}' if ps_ver else 'cmd.exe'
        shell = os.environ.get('SHELL', 'Unknown')
        return os.path.basename(shell)
    
    def get_display_info(self) -> str:
        if platform.system() == 'Windows':
            try:
                import ctypes
                u32 = ctypes.windll.user32
                width = u32.GetSystemMetrics(0)
                height = u32.GetSystemMetrics(1)
                return f'{width}x{height}'
            except:
                return 'Unknown'
        return os.environ.get('DISPLAY', 'Unknown')
    
    def get_window_manager(self) -> str:
        if platform.system() == 'Windows':
            return 'Desktop Window Manager'
        if platform.system() == 'Darwin':
            return 'Quartz Compositor'
        for env in ('XDG_CURRENT_DESKTOP', 'DESKTOP_SESSION'):
            if val := os.environ.get(env):
                return val
        return 'Unknown'
    
    def get_theme_info(self) -> str:
        if platform.system() == 'Windows':
            try:
                import winreg
                key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Software\Microsoft\Windows\CurrentVersion\Themes\Personalize')
                light = winreg.QueryValueEx(key, 'AppsUseLightTheme')[0]
                return 'Light' if light else 'Dark'
            except:
                return 'Default'
        return 'Default'
    
    def get_terminal_info(self) -> str:
        if platform.system() == 'Windows':
            return 'Windows Terminal' if 'WT_SESSION' in os.environ else 'Console'
        return os.environ.get('TERM_PROGRAM', os.environ.get('TERM', 'Unknown'))
    
    def get_cpu_info(self) -> str:
        cpu_name = ''
        sys = platform.system()
        if sys == 'Windows':
            try:
                import winreg
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r'HARDWARE\DESCRIPTION\System\CentralProcessor\0')
                cpu_name = winreg.QueryValueEx(key, 'ProcessorNameString')[0].strip()
            except:
                cpu_name = platform.processor()
        elif sys == 'Linux':
            try:
                with open('/proc/cpuinfo') as f:
                    for line in f:
                        if 'model name' in line:
                            cpu_name = line.split(':', 1)[1].strip()
                            break
            except:
                cpu_name = platform.processor()
        elif sys == 'Darwin':
            cpu_name = self._run(['sysctl', '-n', 'machdep.cpu.brand_string']) or platform.processor()
        else:
            cpu_name = platform.processor() or 'Unknown'
        
        logical = psutil.cpu_count(logical=True)
        physical = psutil.cpu_count(logical=False)
        freq = psutil.cpu_freq()
        usage = psutil.cpu_percent(interval=0.5)
        
        freq_str = ''
        if freq:
            cur_ghz = freq.current / 1000
            max_ghz = freq.max / 1000 if freq.max else freq.current / 1000
            freq_str = f' @ {cur_ghz:.2f}GHz'
        
        cores_str = f'{physical}C/{logical}T' if physical else f'{logical}T'
        return f'{cpu_name} ({cores_str}){freq_str} [{usage:.0f}%]'
    
    def get_gpu_info(self) -> str:
        sys = platform.system()
        gpus = []
        if sys == 'Windows':
            out = self._run(['powershell', '-Command', 
                "Get-WmiObject Win32_VideoController | Select-Object Name, AdapterRAM | ForEach-Object { "
                "$ram = if ($_.AdapterRAM) { [math]::Round($_.AdapterRAM / 1GB, 1) } else { 0 }; "
                "Write-Output \"$($_.Name)|$ram\" }"])
            for line in out.splitlines():
                if '|' in line:
                    parts = line.split('|')
                    name = parts[0].strip()
                    try:
                        ram = float(parts[1])
                        ram_str = f' ({ram:.1f} GB)' if ram > 0 else ''
                    except:
                        ram_str = ''
                    gpus.append(f'{name}{ram_str}')
        elif sys == 'Linux':
            out = self._run(['lspci', '-mm'])
            for line in out.splitlines():
                if any(k in line for k in ('VGA', '3D controller')):
                    parts = line.split('"')
                    if len(parts) >= 6:
                        gpus.append(f'{parts[3]} {parts[5]}')
        return ', '.join(gpus) if gpus else 'Unknown'
    
    def get_memory_info(self) -> str:
        mem = psutil.virtual_memory()
        used = mem.used / (1024**3)
        total = mem.total / (1024**3)
        return f'{used:.2f} GiB / {total:.2f} GiB ({mem.percent:.0f}%)'
    
    def get_swap_info(self) -> str:
        swap = psutil.swap_memory()
        if swap.total == 0:
            return 'No swap'
        used = swap.used / (1024**3)
        total = swap.total / (1024**3)
        return f'{used:.2f} / {total:.2f} GiB ({swap.percent:.0f}%)'
    
    def get_disk_info(self) -> List[str]:
        disks = []
        seen = set()
        for part in psutil.disk_partitions(all=False):
            if part.fstype in ('', 'squashfs', 'tmpfs', 'devtmpfs', 'overlay'):
                continue
            try:
                usage = psutil.disk_usage(part.mountpoint)
            except PermissionError:
                continue
            key = (usage.total, part.fstype)
            if key in seen:
                continue
            seen.add(key)
            used = usage.used / (1024**3)
            total = usage.total / (1024**3)
            dev = part.device.replace('\\', '').rstrip(':')
            disks.append(f'{dev} [{part.fstype}]: {used:.1f}/{total:.1f}GiB ({usage.percent:.0f}%)')
        return disks
    
    def get_local_ip(self) -> str:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.settimeout(1)
            s.connect(('8.8.8.8', 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            for iface, addrs in psutil.net_if_addrs().items():
                for addr in addrs:
                    if addr.family == socket.AF_INET and not addr.address.startswith('127.'):
                        return addr.address
            return 'Unknown'
    
    def get_battery_info(self) -> str:
        batt = psutil.sensors_battery()
        if not batt:
            return 'No battery'
        pct = batt.percent
        status = 'Charging' if batt.power_plugged else 'Discharging'
        if batt.secsleft > 0 and not batt.power_plugged:
            mins = batt.secsleft // 60
            time_str = f' — {mins // 60}h{mins % 60:02d}m left'
        else:
            time_str = ''
        return f'{pct:.0f}% [{status}]{time_str}'
    
    def get_locale_info(self) -> str:
        try:
            import locale
            lang = locale.getdefaultlocale()[0]
            if lang:
                return lang.replace('_', '-')
        except:
            pass
        return os.environ.get('LANG', 'en-US').split('.')[0].replace('_', '-')
    
    # ------------------------------------------------------------------
    # Detailed Collectors - SIMPLE FORMAT (không JSON)
    # ------------------------------------------------------------------
    
    def get_all_networks_simple(self) -> str:
        """Hiển thị network đơn giản: tên: IP, tên: IP"""
        parts = []
        for name, addrs in psutil.net_if_addrs().items():
            ips = []
            for addr in addrs:
                if addr.family == socket.AF_INET and not addr.address.startswith('127.'):
                    ips.append(addr.address)
            if ips:
                parts.append(f"{name}: {', '.join(ips)}")
        return '; '.join(parts) if parts else 'Unknown'
    
    def get_public_ip(self) -> str:
        try:
            import urllib.request
            with urllib.request.urlopen('https://api.ipify.org', timeout=3) as response:
                return response.read().decode().strip()
        except:
            return 'Unable to determine'
    
    def get_mac_address(self) -> str:
        for name, addrs in psutil.net_if_addrs().items():
            for addr in addrs:
                if addr.family == psutil.AF_LINK:
                    return addr.address
        return 'Unknown'
    
    def get_default_gateway(self) -> str:
        gateways = psutil.net_if_stats()
        for name, stats in gateways.items():
            if stats.isup and name not in ('lo', 'Loopback'):
                return name
        return 'Unknown'
    
    def get_dns_servers(self) -> str:
        dns = []
        if platform.system() == 'Windows':
            out = self._run(['powershell', '-Command', 
                'Get-DnsClientServerAddress | Select-Object -ExpandProperty ServerAddresses'])
            dns = list(set([ip for ip in out.split('\n') if ip and ':' not in ip]))[:3]
        else:
            try:
                with open('/etc/resolv.conf') as f:
                    for line in f:
                        if line.startswith('nameserver'):
                            dns.append(line.split()[1])
            except:
                pass
        return ', '.join(dns) if dns else 'Unknown'
    
    def get_disk_io_stats(self) -> str:
        try:
            io = psutil.disk_io_counters()
            return f"Read: {self._bytes_to_human(io.read_bytes)}, Write: {self._bytes_to_human(io.write_bytes)}"
        except:
            return 'Unknown'
    
    def get_disk_partitions_simple(self) -> str:
        """Hiển thị partitions đơn giản"""
        parts = []
        for part in psutil.disk_partitions(all=True):
            try:
                usage = psutil.disk_usage(part.mountpoint)
                parts.append(f"{part.device} ({usage.percent}%)")
            except:
                parts.append(f"{part.device} (no access)")
        return ', '.join(parts)
    
    def get_memory_detailed(self) -> str:
        mem = psutil.virtual_memory()
        return f"Total: {self._bytes_to_human(mem.total)}, Available: {self._bytes_to_human(mem.available)}, Cached: {self._bytes_to_human(getattr(mem, 'cached', 0))}"
    
    def get_swap_detailed(self) -> str:
        swap = psutil.swap_memory()
        return f"Total: {self._bytes_to_human(swap.total)}, Used: {self._bytes_to_human(swap.used)}, Free: {self._bytes_to_human(swap.free)}"
    
    def get_cpu_stats(self) -> str:
        physical = psutil.cpu_count(logical=False)
        logical = psutil.cpu_count(logical=True)
        per_core = psutil.cpu_percent(interval=0.5, percpu=True)
        return f"Physical: {physical}, Logical: {logical}, Per core: {', '.join(f'{p:.0f}%' for p in per_core)}"
    
    def get_cpu_freq_per_core(self) -> str:
        try:
            freqs = psutil.cpu_freq(percpu=True)
            if freqs:
                return ', '.join([f"Core{i}:{f.current:.0f}MHz" for i, f in enumerate(freqs)])
        except:
            pass
        return 'Unknown'
    
    def get_cpu_loadavg(self) -> str:
        try:
            load = os.getloadavg()
            return f"1min: {load[0]:.2f}, 5min: {load[1]:.2f}, 15min: {load[2]:.2f}"
        except:
            return 'N/A'
    
    def get_top_processes_simple(self) -> str:
        """Hiển thị top processes đơn giản"""
        processes = []
        try:
            for proc in sorted(psutil.process_iter(['pid', 'name', 'cpu_percent']),
                              key=lambda p: (p.info['cpu_percent'] or 0), reverse=True)[:5]:
                processes.append(f"{proc.info['name']}({proc.info['pid']}):{proc.info['cpu_percent'] or 0:.1f}%")
        except:
            pass
        return ', '.join(processes) if processes else 'Unknown'
    
    def get_boot_services(self) -> str:
        services = []
        if platform.system() == 'Windows':
            out = self._run(['powershell', '-Command',
                'Get-Service | Where-Object {$_.StartType -eq "Automatic"} | Select-Object -First 5 -ExpandProperty Name'])
            services = out.split('\n')[:5]
        return ', '.join(services) if services else 'Unknown'
    
    def get_env_vars_simple(self) -> str:
        """Hiển thị số lượng env vars thay vì list đầy đủ"""
        return f"{len(os.environ)} variables"
    
    def get_sensors(self) -> str:
        try:
            temps = psutil.sensors_temperatures()
            if temps:
                parts = []
                for name, entries in temps.items():
                    for entry in entries:
                        parts.append(f"{name}:{entry.current}°C")
                return ', '.join(parts)
        except:
            pass
        return 'No sensors'
    
    def get_fans(self) -> str:
        try:
            fans = psutil.sensors_fans()
            if fans:
                return f"{sum(len(v) for v in fans.values())} fans detected"
        except:
            pass
        return 'No fans'
    
    def get_temperature(self) -> str:
        temps = []
        try:
            for name, entries in psutil.sensors_temperatures().items():
                for entry in entries:
                    temps.append(f"{entry.label or name}: {entry.current}°C")
        except:
            pass
        return ', '.join(temps) if temps else 'No temperature data'
    
    def get_logged_users(self) -> str:
        try:
            users = psutil.users()
            return ', '.join([f"{u.name}@{u.host or 'local'}" for u in users])
        except:
            return 'Unknown'
    
    def get_selinux_status(self) -> str:
        if platform.system() != 'Linux':
            return 'N/A'
        return self._run(['getenforce']) or 'Unknown'
    
    def get_firewall_status(self) -> str:
        if platform.system() == 'Linux':
            return self._run(['ufw', 'status']).split('\n')[0] if self._run(['ufw', 'status']) else 'Unknown'
        return 'Unknown'
    
    def get_timezone(self) -> str:
        try:
            return time.tzname[0] if time.tzname else 'Unknown'
        except:
            return 'Unknown'
    
    # ------------------------------------------------------------------
    # Display (NO LOGO - SIMPLE LINE BY LINE)
    # ------------------------------------------------------------------
    
    def display(self, short: bool = False, all_info: bool = False):
        """Hiển thị từng dòng đơn giản, không JSON"""
        
        # Header đơn giản
        user_host = f"{self.info.get('User', 'user')}@{self.info.get('Hostname', 'host')}"
        separator = "─" * min(60, shutil.get_terminal_size().columns - 4)
        
        print()
        print(f"{Colors.BOLD}{Colors.CYAN}{user_host}{Colors.RESET}")
        print(f"{Colors.DIM}{separator}{Colors.RESET}")
        
        # Xác định keys hiển thị
        if short:
            keys = ['User', 'Hostname', 'OS', 'Kernel', 'Uptime', 'Shell', 'CPU', 'Memory', 'Local IP']
        elif all_info:
            # Sắp xếp theo thứ tự ưu tiên (ĐÃ THÊM LẠI Python và All Networks)
            priority = ['User', 'Hostname', 'OS', 'Kernel', 'Uptime', 'Boot Time', 'Architecture',
                       'Platform', 'Shell', 'Display', 'WM', 'Theme', 'Terminal', 'CPU', 'GPU',
                       'Memory', 'Swap', 'Disk', 'Local IP', 'Public IP', 'MAC Address', 'All Networks',
                       'DNS Servers', 'Default Gateway', 'Battery', 'Locale', 'Timezone', 
                       'Time Now', 'Process Count', 'Python Version', 'Python Compiler', 
                       'Python Build', 'Node', 'Machine', 'Processor']
            other = [k for k in self.info.keys() if k not in priority]
            keys = priority + other
        else:
            keys = ['User', 'Hostname', 'OS', 'Kernel', 'Uptime', 'Shell', 'Display', 'WM', 'Theme',
                   'Terminal', 'CPU', 'GPU', 'Memory', 'Swap', 'Disk', 'Local IP', 'Battery', 'Locale']
        
        # Tìm độ dài key dài nhất để căn chỉnh
        max_key_len = max(len(k) for k in keys if k in self.info) if any(k in self.info for k in keys) else 20
        max_key_len = min(max_key_len, 25)
        
        # Hiển thị từng dòng - MỖI THÔNG TIN 1 DÒNG
        for key in keys:
            if key not in self.info:
                continue
            
            value = self.info[key]
            
            # Chuyển mọi thứ thành string đơn giản
            if isinstance(value, list):
                value = ', '.join(str(v) for v in value)
            elif isinstance(value, dict):
                # Dict hiển thị đơn giản: key: value, key: value
                value = '; '.join(f"{k}: {v}" for k, v in list(value.items())[:5])
                if len(value) > 5:
                    value += " ..."
            elif isinstance(value, tuple):
                value = ', '.join(str(v) for v in value)
            
            value_str = str(value)
            
            # Màu sắc
            key_color = Colors.CYAN + Colors.BOLD
            val_color = Colors.RESET
            
            if 'CPU' in key and ('%' in value_str or 'cores' in value_str):
                val_color = Colors.YELLOW
            elif any(x in key for x in ['Memory', 'Disk', 'Swap']) and 'GiB' in value_str:
                val_color = Colors.GREEN
            elif 'IP' in key:
                val_color = Colors.BLUE
            elif 'Python' in key:
                val_color = Colors.YELLOW
            
            # In 1 dòng duy nhất
            print(f"  {key_color}{key:>{max_key_len}}{Colors.RESET}  {val_color}{value_str}{Colors.RESET}")
        
        print(f"{Colors.DIM}{separator}{Colors.RESET}")
        print()
    
    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.info, indent=indent, ensure_ascii=False, default=str)
    
    def to_yaml(self) -> str:
        try:
            import yaml
            return yaml.dump(self.info, allow_unicode=True, default_flow_style=False)
        except ImportError:
            return "pip install pyyaml"

def main():
    parser = argparse.ArgumentParser(
        description="System Info Script - Hiển thị từng dòng đơn giản",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ví dụ:
  python system_info.py           # Hiển thị đầy đủ thông tin
  python system_info.py -s        # Chỉ thông tin cơ bản
  python system_info.py -a        # Tất cả thông tin chi tiết
  python system_info.py -j        # Xuất JSON
  python system_info.py -o info.txt   # Lưu ra file
        """
    )
    
    parser.add_argument('-v', '--version', action='version', version=f'v{SystemInfo.VERSION}')
    parser.add_argument('-s', '--short', action='store_true', help='Thông tin tóm tắt')
    parser.add_argument('-a', '--all', action='store_true', help='Tất cả thông tin chi tiết')
    parser.add_argument('-j', '--json', action='store_true', help='Xuất JSON')
    parser.add_argument('-y', '--yaml', action='store_true', help='Xuất YAML')
    parser.add_argument('-o', '--output', metavar='FILE', help='Xuất ra file')
    parser.add_argument('--no-color', action='store_true', help='Tắt màu sắc')
    
    args = parser.parse_args()
    
    if args.no_color:
        Colors.disable()
    
    # Xác định mode
    mode = "short" if args.short else ("all" if args.all else "normal")
    
    # Thu thập thông tin
    si = SystemInfo(mode=mode)
    
    # Xuất định dạng đặc biệt
    if args.json:
        output = si.to_json()
    elif args.yaml:
        output = si.to_yaml()
    else:
        # Hiển thị trực tiếp (không logo, từng dòng)
        si.display(short=args.short, all_info=args.all)
        return
    
    # Xuất ra file hoặc stdout
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output)
        print(f"✅ Đã xuất ra: {args.output}")
    else:
        print(output)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n⏹️  Đã hủy.")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)