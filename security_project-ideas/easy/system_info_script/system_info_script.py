#!/usr/bin/env python3
"""
System Info Script - Hiển thị thông tin hệ thống như fastfetch/neofetch

Usage:
    python system_info.py [options]

Options:
    -h, --help              Hiển thị hướng dẫn sử dụng
    -v, --version           Hiển thị phiên bản
    -c, --color             Bật/tắt màu sắc (mặc định: True)
    -j, --json              Xuất thông tin dạng JSON
    -s, --short             Hiển thị thông tin tóm tắt (ít hơn)
    -a, --all               Hiển thị tất cả thông tin chi tiết
    -o, --output FILE       Xuất kết quả ra file
    --no-logo               Không hiển thị logo ASCII
    --config FILE           Sử dụng file cấu hình tùy chỉnh
    --theme THEME           Chọn theme hiển thị (dark/light)
    --export-format FORMAT  Định dạng xuất (text/json/yaml)
    --filter KEY1,KEY2,...  Chỉ hiển thị các key được chỉ định
    --exclude KEY1,KEY2,... Ẩn các key được chỉ định
    --watch                 Theo dõi và cập nhật thông tin real-time (mỗi 2s)
    --interval SECONDS      Thời gian cập nhật khi --watch (mặc định: 2)
"""

import platform
import psutil
import datetime
import os
import subprocess
import socket
import shutil
import json
import yaml
import argparse
import sys
import time
from typing import List, Tuple, Dict, Any, Optional

# --- Cấu hình màu sắc ---
class Colors:
    """Lớp quản lý màu sắc cho terminal"""
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'
    
    @staticmethod
    def disable():
        """Tắt màu sắc"""
        for attr in dir(Colors):
            if not attr.startswith('_') and isinstance(getattr(Colors, attr), str):
                setattr(Colors, attr, '')

class SystemInfo:
    """Lớp thu thập và hiển thị thông tin hệ thống"""
    
    VERSION = "1.0.0"
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.info = {}
        self.collect_all_info()
    
    def collect_all_info(self):
        """Thu thập tất cả thông tin hệ thống"""
        self.info['user'] = self._get_user()
        self.info['hostname'] = socket.gethostname()
        self.info['os'] = self.get_os_info()
        self.info['kernel'] = self.get_kernel_info()
        self.info['uptime'] = self.get_uptime()
        self.info['shell'] = self.get_shell_info()
        self.info['display'] = self.get_display_info()
        self.info['wm'] = self.get_window_manager()
        self.info['theme'] = self.get_theme_info()
        self.info['icons'] = self.get_icons_info()
        self.info['font'] = self.get_font_info()
        self.info['cursor'] = self.get_cursor_info()
        self.info['terminal'] = self.get_terminal_info()
        self.info['terminal_font'] = self.get_terminal_font()
        self.info['cpu'] = self.get_cpu_info()
        self.info['gpu'] = self.get_gpu_info()
        self.info['memory'] = self.get_memory_info()
        self.info['swap'] = self.get_swap_info()
        self.info['disk'] = self.get_disk_info()
        self.info['local_ip'] = self.get_local_ip()
        self.info['battery'] = self.get_battery_info()
        self.info['locale'] = self.get_locale_info()
    
    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    
    def _get_user(self) -> str:
        """Lấy tên user, tránh lỗi khi không có TTY."""
        for key in ('USER', 'USERNAME', 'LOGNAME'):
            val = os.environ.get(key)
            if val:
                return val
        try:
            return os.getlogin()
        except Exception:
            pass
        try:
            import pwd
            return pwd.getpwuid(os.getuid()).pw_name
        except Exception:
            return 'unknown'
    
    def _run(self, cmd: list, timeout: int = 3) -> str:
        """Chạy lệnh shell và trả về stdout, hoặc '' nếu lỗi."""
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout
            )
            return result.stdout.strip() if result.returncode == 0 else ''
        except Exception:
            return ''
    
    # ------------------------------------------------------------------
    # Collectors
    # ------------------------------------------------------------------
    
    def get_os_info(self) -> str:
        sys = platform.system()
        if sys == 'Windows':
            try:
                import winreg
                key = winreg.OpenKey(
                    winreg.HKEY_LOCAL_MACHINE,
                    r'SOFTWARE\Microsoft\Windows NT\CurrentVersion'
                )
                product_name = winreg.QueryValueEx(key, 'ProductName')[0]
                build = int(winreg.QueryValueEx(key, 'CurrentBuildNumber')[0])
                
                display_ver = ''
                try:
                    display_ver = winreg.QueryValueEx(key, 'DisplayVersion')[0]
                except Exception:
                    pass
                
                if build >= 22000:
                    win_name = product_name.replace('Windows 10', 'Windows 11')
                    if 'Windows 11' not in win_name:
                        win_name = product_name.replace('Windows', 'Windows 11')
                else:
                    win_name = product_name
                
                ver_str = f' {display_ver}' if display_ver else ''
                return f'{win_name}{ver_str} (Build {build})'
            except Exception:
                return f'Windows {platform.release()}'
        if sys == 'Linux':
            try:
                with open('/etc/os-release') as f:
                    for line in f:
                        if line.startswith('PRETTY_NAME='):
                            return line.split('=', 1)[1].strip().strip('"')
            except Exception:
                pass
            return f'Linux {platform.release()}'
        if sys == 'Darwin':
            ver = platform.mac_ver()[0]
            return f'macOS {ver}' if ver else 'macOS'
        return f'{sys} {platform.release()}'
    
    def get_kernel_info(self) -> str:
        sys = platform.system()
        if sys == 'Windows':
            return f'NT {platform.version()}'
        return platform.release()
    
    def get_uptime(self) -> str:
        seconds = int(datetime.datetime.now().timestamp() - psutil.boot_time())
        days = seconds // 86400
        hours = (seconds % 86400) // 3600
        minutes = (seconds % 3600) // 60
        parts = []
        if days:
            parts.append(f'{days}d')
        if hours:
            parts.append(f'{hours}h')
        parts.append(f'{minutes}m')
        return ' '.join(parts)
    
    def get_shell_info(self) -> str:
        sys = platform.system()
        if sys == 'Windows':
            ps_ver = self._run(['powershell', '-NoProfile', '-Command',
                                '$PSVersionTable.PSVersion.ToString()'])
            if ps_ver:
                return f'PowerShell {ps_ver}'
            return 'cmd.exe'
        shell_path = os.environ.get('SHELL', '')
        if not shell_path:
            return 'Unknown'
        name = os.path.basename(shell_path)
        version = self._run([shell_path, '--version'])
        if version:
            first_line = version.splitlines()[0]
            return first_line
        return name
    
    def get_display_info(self) -> str:
        sys = platform.system()
        if sys == 'Windows':
            try:
                import ctypes
                u32 = ctypes.windll.user32
                width = u32.GetSystemMetrics(0)
                height = u32.GetSystemMetrics(1)
                try:
                    shcore = ctypes.windll.shcore
                    dpi_x = ctypes.c_uint()
                    dpi_y = ctypes.c_uint()
                    monitor = u32.MonitorFromPoint(
                        ctypes.wintypes.POINT(0, 0), 1
                    )
                    shcore.GetDpiForMonitor(
                        monitor, 0,
                        ctypes.byref(dpi_x), ctypes.byref(dpi_y)
                    )
                    scale = int(dpi_x.value / 96 * 100)
                except Exception:
                    scale = 100
                return f'{width}x{height} @ {scale}%'
            except Exception:
                return 'Unknown'
        if sys == 'Linux':
            out = self._run(['xrandr', '--current'])
            for line in out.splitlines():
                if '*' in line:
                    parts = line.split()
                    if parts:
                        return parts[0]
            disp = os.environ.get('DISPLAY', '')
            return disp if disp else 'Unknown'
        if sys == 'Darwin':
            out = self._run(['system_profiler', 'SPDisplaysDataType'])
            for line in out.splitlines():
                if 'Resolution' in line:
                    return line.split(':', 1)[1].strip()
        return 'Unknown'
    
    def get_window_manager(self) -> str:
        sys = platform.system()
        if sys == 'Windows':
            return 'Desktop Window Manager'
        if sys == 'Darwin':
            return 'Quartz Compositor'
        for env in ('XDG_CURRENT_DESKTOP', 'DESKTOP_SESSION', 'XDG_SESSION_TYPE'):
            val = os.environ.get(env)
            if val:
                return val
        return 'Unknown'
    
    def get_theme_info(self) -> str:
        sys = platform.system()
        if sys == 'Windows':
            try:
                import winreg
                key = winreg.OpenKey(
                    winreg.HKEY_CURRENT_USER,
                    r'Software\Microsoft\Windows\CurrentVersion\Themes\Personalize'
                )
                light = winreg.QueryValueEx(key, 'AppsUseLightTheme')[0]
                return 'Light' if light else 'Dark'
            except Exception:
                return 'Default'
        if sys == 'Linux':
            out = self._run(['gsettings', 'get', 'org.gnome.desktop.interface', 'gtk-theme'])
            if out:
                return out.strip("'")
        return 'Default'
    
    def get_icons_info(self) -> str:
        if platform.system() == 'Linux':
            out = self._run(['gsettings', 'get', 'org.gnome.desktop.interface', 'icon-theme'])
            if out:
                return out.strip("'")
        return 'Default'
    
    def get_font_info(self) -> str:
        if platform.system() == 'Linux':
            out = self._run(['gsettings', 'get', 'org.gnome.desktop.interface', 'font-name'])
            if out:
                return out.strip("'")
        if platform.system() == 'Windows':
            return 'Segoe UI 9'
        return 'Default'
    
    def get_cursor_info(self) -> str:
        if platform.system() == 'Linux':
            out = self._run(['gsettings', 'get', 'org.gnome.desktop.interface', 'cursor-theme'])
            if out:
                return out.strip("'")
        return 'Default'
    
    def get_terminal_info(self) -> str:
        sys = platform.system()
        if sys == 'Windows':
            if 'WT_SESSION' in os.environ:
                return 'Windows Terminal'
            if os.environ.get('TERM_PROGRAM'):
                return os.environ['TERM_PROGRAM']
            return 'Command Prompt'
        for key in ('TERM_PROGRAM', 'COLORTERM', 'TERM'):
            val = os.environ.get(key)
            if val:
                return val
        return 'Unknown'
    
    def get_terminal_font(self) -> str:
        if platform.system() == 'Windows':
            try:
                import winreg
                key = winreg.OpenKey(
                    winreg.HKEY_CURRENT_USER,
                    r'Console'
                )
                font = winreg.QueryValueEx(key, 'FaceName')[0]
                size = winreg.QueryValueEx(key, 'FontSize')[0] >> 16
                return f'{font} {size}pt' if font else 'Cascadia Mono 11pt'
            except Exception:
                return 'Cascadia Mono 11pt'
        return os.environ.get('TERM', 'Default')
    
    def get_cpu_info(self) -> str:
        cpu_name = ''
        sys = platform.system()
        if sys == 'Windows':
            try:
                import winreg
                key = winreg.OpenKey(
                    winreg.HKEY_LOCAL_MACHINE,
                    r'HARDWARE\DESCRIPTION\System\CentralProcessor\0'
                )
                cpu_name = winreg.QueryValueEx(key, 'ProcessorNameString')[0].strip()
            except Exception:
                cpu_name = platform.processor()
        elif sys == 'Linux':
            try:
                with open('/proc/cpuinfo') as f:
                    for line in f:
                        if 'model name' in line:
                            cpu_name = line.split(':', 1)[1].strip()
                            break
            except Exception:
                cpu_name = platform.processor()
        elif sys == 'Darwin':
            out = self._run(['sysctl', '-n', 'machdep.cpu.brand_string'])
            cpu_name = out if out else platform.processor()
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
            freq_str = f' @ {cur_ghz:.2f}/{max_ghz:.2f} GHz'
        
        cores_str = f'{physical}C/{logical}T' if physical else f'{logical}T'
        return f'{cpu_name} ({cores_str}){freq_str} [{usage:.0f}%]'
    
    def get_gpu_info(self) -> str:
        sys = platform.system()
        gpus = []
        
        if sys == 'Windows':
            gpus = self._get_gpu_windows()
        elif sys == 'Linux':
            gpus = self._get_gpu_linux()
        elif sys == 'Darwin':
            gpus = self._get_gpu_macos()
        
        return '\n              '.join(gpus) if gpus else 'Unknown'
    
    def _get_gpu_windows(self) -> list:
        gpus = []
        
        ps_script = (
            "Get-WmiObject Win32_VideoController | "
            "Select-Object Name, AdapterRAM, DriverVersion, VideoModeDescription | "
            "ForEach-Object { "
            "  $ram = if ($_.AdapterRAM) { [math]::Round($_.AdapterRAM / 1GB, 1) } else { 0 }; "
            "  $ver = if ($_.DriverVersion) { $_.DriverVersion } else { 'N/A' }; "
            "  Write-Output \"$($_.Name)|$ram|$ver\" "
            "}"
        )
        out = self._run(
            ['powershell', '-NoProfile', '-NonInteractive', '-Command', ps_script],
            timeout=6
        )
        
        seen = set()
        for line in out.splitlines():
            line = line.strip()
            if not line or '|' not in line:
                continue
            parts = line.split('|')
            name = parts[0].strip()
            if not name or name in seen:
                continue
            seen.add(name)
            
            try:
                ram_gb = float(parts[1].strip())
                ram_str = f' ({ram_gb:.1f} GB)' if ram_gb > 0 else ''
            except Exception:
                ram_str = ''
            
            driver = parts[2].strip() if len(parts) > 2 else ''
            driver_str = f' [Driver: {driver}]' if driver and driver != 'N/A' else ''
            
            gpus.append(f'{name}{ram_str}{driver_str}')
        
        if not gpus:
            gpus = self._get_gpu_windows_registry()
        
        return gpus
    
    def _get_gpu_windows_registry(self) -> list:
        gpus = []
        try:
            import winreg
            base = r'SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}'
            reg = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, base)
            i = 0
            while True:
                try:
                    sub_name = winreg.EnumKey(reg, i)
                    i += 1
                    if not sub_name.isdigit():
                        continue
                    sub = winreg.OpenKey(reg, sub_name)
                    try:
                        name = winreg.QueryValueEx(sub, 'DriverDesc')[0]
                        if name:
                            vram_str = ''
                            try:
                                vram = winreg.QueryValueEx(sub, 'HardwareInformation.MemorySize')[0]
                                if isinstance(vram, bytes):
                                    import struct
                                    vram = struct.unpack('<Q', vram.ljust(8, b'\x00'))[0]
                                vram_gb = int(vram) / (1024**3)
                                if vram_gb > 0:
                                    vram_str = f' ({vram_gb:.1f} GB)'
                            except Exception:
                                pass
                            gpus.append(f'{name}{vram_str}')
                    except Exception:
                        pass
                except OSError:
                    break
        except Exception:
            pass
        return gpus
    
    def _get_gpu_linux(self) -> list:
        gpus = []
        out = self._run(['lspci', '-mm'])
        if out:
            for line in out.splitlines():
                if any(k in line for k in ('VGA', '3D controller', 'Display')):
                    parts = line.split('"')
                    if len(parts) >= 6:
                        vendor = parts[3].strip()
                        device = parts[5].strip()
                        gpus.append(f'{vendor} {device}')
                    else:
                        gpus.append(line.split(':', 2)[-1].strip())
        if not gpus:
            try:
                for d in os.listdir('/sys/class/drm'):
                    vendor_f = f'/sys/class/drm/{d}/device/vendor'
                    device_f = f'/sys/class/drm/{d}/device/device'
                    if os.path.exists(vendor_f):
                        with open(vendor_f) as f:
                            v = f.read().strip()
                        with open(device_f) as f:
                            d_id = f.read().strip()
                        gpus.append(f'GPU {v}:{d_id}')
            except Exception:
                pass
        return gpus
    
    def _get_gpu_macos(self) -> list:
        gpus = []
        out = self._run(['system_profiler', 'SPDisplaysDataType'], timeout=8)
        for line in out.splitlines():
            line = line.strip()
            if line.startswith('Chipset Model:'):
                gpus.append(line.split(':', 1)[1].strip())
            elif line.startswith('VRAM') and gpus:
                vram = line.split(':', 1)[1].strip()
                gpus[-1] += f' ({vram})'
        return gpus
    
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
        return f'{used:.2f} GiB / {total:.2f} GiB ({swap.percent:.0f}%)'
    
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
            disks.append(
                f'{dev} [{part.fstype}]: '
                f'{used:.1f} / {total:.1f} GiB ({usage.percent:.0f}%)'
            )
        return disks
    
    def get_local_ip(self) -> str:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.settimeout(1)
            s.connect(('8.8.8.8', 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception:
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
        import locale
        try:
            lang = locale.getdefaultlocale()[0]
            if lang:
                return lang.replace('_', '-')
        except Exception:
            pass
        return os.environ.get('LANG', 'en-US').split('.')[0].replace('_', '-')
    
    def to_dict(self, short: bool = False) -> Dict[str, Any]:
        """Chuyển thông tin thành dictionary"""
        if short:
            return {
                'user': self.info['user'],
                'hostname': self.info['hostname'],
                'os': self.info['os'],
                'kernel': self.info['kernel'],
                'uptime': self.info['uptime'],
                'cpu': self.info['cpu'],
                'memory': self.info['memory'],
                'local_ip': self.info['local_ip']
            }
        return self.info.copy()
    
    def to_json(self, short: bool = False, indent: int = 2) -> str:
        """Xuất thông tin dạng JSON"""
        return json.dumps(self.to_dict(short), indent=indent, ensure_ascii=False)
    
    def to_yaml(self, short: bool = False) -> str:
        """Xuất thông tin dạng YAML"""
        try:
            return yaml.dump(self.to_dict(short), allow_unicode=True, default_flow_style=False)
        except:
            return "YAML export requires pyyaml: pip install pyyaml"
    
    # ------------------------------------------------------------------
    # Display
    # ------------------------------------------------------------------
    
    def display(self, short: bool = False, no_logo: bool = False, 
                filter_keys: Optional[List[str]] = None,
                exclude_keys: Optional[List[str]] = None):
        """Hiển thị thông tin với định dạng đẹp"""
        
        # Lọc thông tin
        info_lines = self._prepare_info_lines(short, filter_keys, exclude_keys)
        
        # Logo ASCII
        if not no_logo:
            logo = self._get_logo()
            logo_w = max(len(l) for l in logo)
        else:
            logo = []
            logo_w = 0
        
        # Header
        user_host = f'{self.info["user"]}@{self.info["hostname"]}'
        separator = '─' * len(user_host)
        
        # Tạo rows
        total_rows = max(len(logo), len(info_lines) + 2)
        rows = [''] * total_rows
        
        # Điền logo
        for i, line in enumerate(logo):
            rows[i] = f'{Colors.BLUE}{Colors.BOLD}{line.ljust(logo_w)}{Colors.RESET}'
        
        # Điền info
        if rows and user_host:
            if logo_w > 0:
                rows[0] += '  '
            rows[0] += f'{Colors.BOLD}{Colors.CYAN}{user_host}{Colors.RESET}'
        
        if len(rows) > 1:
            if logo_w > 0:
                rows[1] += '  '
            rows[1] += separator
        
        for j, (key, val) in enumerate(info_lines):
            row_idx = j + 2
            if row_idx >= len(rows):
                rows.append('')
            if logo_w > 0:
                rows[row_idx] += '  '
            rows[row_idx] += f'{Colors.CYAN}{Colors.BOLD}{key:<13}{Colors.RESET} {val}'
        
        # In kết quả
        print()
        for row in rows:
            print(row)
        print()
    
    def _prepare_info_lines(self, short: bool, filter_keys: Optional[List[str]], 
                           exclude_keys: Optional[List[str]]) -> List[Tuple[str, str]]:
        """Chuẩn bị danh sách thông tin cần hiển thị"""
        # Danh sách thông tin cơ bản
        if short:
            keys = ['OS', 'Host', 'Kernel', 'Uptime', 'Shell', 'CPU', 'Memory', 'Local IP']
        else:
            keys = [
                'OS', 'Host', 'Kernel', 'Uptime', 'Shell', 'Display', 'WM', 'Theme',
                'Icons', 'Font', 'Cursor', 'Terminal', 'Term Font', 'CPU', 'GPU',
                'Memory', 'Swap', 'Local IP', 'Battery', 'Locale'
            ]
        
        # Xây dựng danh sách info lines
        info_lines = []
        for key in keys:
            if key in self.info:
                info_lines.append((key, self.info[key]))
        
        # Thêm disk info
        if not short:
            for disk in self.info.get('disk', []):
                info_lines.append(('Disk', disk))
        
        # Áp dụng filter và exclude
        if filter_keys:
            filter_set = set(filter_keys)
            info_lines = [(k, v) for k, v in info_lines if k in filter_set]
        
        if exclude_keys:
            exclude_set = set(exclude_keys)
            info_lines = [(k, v) for k, v in info_lines if k not in exclude_set]
        
        return info_lines
    
    def _get_logo(self) -> List[str]:
        """Lấy logo ASCII tương ứng với hệ điều hành"""
        sys = platform.system()
        
        # Logo Windows
        if sys == 'Windows':
            return [
                r"         _nnnn_",
                r"        dGGGGMMb",
                r"       @p~qp~~qMb",
                r"       M|@||@) M|",
                r"       @,----.JM|",
                r"      JS^\__/  qKL",
                r"     dZP        qKRb",
                r"    dZP          qKKb",
                r"   fZP            SMMb",
                r"   HZM            MMMM",
                r"   FqM            MMMM",
                r' __| ".        |\dS"qML',
                r" |    `.       | `' \Zq",
                r"_)      \.___.,|     .'",
                r"\____   )MMMMMP|   .'",
                r"     `-'       `--' ",
            ]
        
        # Logo Linux
        elif sys == 'Linux':
            return [
                r"     .--.      ",
                r"    /    \     ",
                r"   ## a  a     ",
                r"   (   '._)    ",
                r"   |'--._ |    ",
                r"   /     /     ",
                r"  /_.' '._|    ",
                r"               ",
            ]
        
        # Logo macOS
        elif sys == 'Darwin':
            return [
                r"       .--.       ",
                r"      /    \      ",
                r"     ## a  a      ",
                r"     (   '._)     ",
                r"     |'--._ |     ",
                r"     /     /      ",
                r"    /_.' '._|     ",
                r"                  ",
            ]
        
        # Logo generic
        else:
            return [
                r"    ______    ",
                r"   /  ___/\   ",
                r"  /  /  / /   ",
                r" /  /__/ /    ",
                r"/______/     ",
                r"              ",
            ]

def watch_mode(args):
    """Chế độ theo dõi real-time"""
    interval = args.interval or 2
    try:
        while True:
            # Clear screen
            os.system('cls' if platform.system() == 'Windows' else 'clear')
            
            # Thu thập và hiển thị thông tin
            si = SystemInfo()
            si.display(
                short=args.short,
                no_logo=args.no_logo,
                filter_keys=args.filter.split(',') if args.filter else None,
                exclude_keys=args.exclude.split(',') if args.exclude else None
            )
            
            print(f"{Colors.YELLOW}⏱️  Cập nhật mỗi {interval} giây. Nhấn Ctrl+C để thoát.{Colors.RESET}")
            time.sleep(interval)
    except KeyboardInterrupt:
        print(f"\n{Colors.GREEN}✅ Đã dừng theo dõi.{Colors.RESET}")

def main():
    parser = argparse.ArgumentParser(
        description="System Info Script - Hiển thị thông tin hệ thống như fastfetch/neofetch",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ví dụ:
  python system_info.py                    # Hiển thị thông tin đầy đủ
  python system_info.py -s                 # Hiển thị thông tin tóm tắt
  python system_info.py -j                 # Xuất dạng JSON
  python system_info.py --no-logo          # Không hiển thị logo
  python system_info.py --filter OS,CPU    # Chỉ hiển thị OS và CPU
  python system_info.py --exclude GPU,Disk # Ẩn GPU và Disk
  python system_info.py --watch            # Theo dõi real-time (mỗi 2s)
  python system_info.py -o info.txt        # Xuất ra file
        """
    )
    
    parser.add_argument('-v', '--version', action='version', 
                       version=f'System Info Script v{SystemInfo.VERSION}')
    parser.add_argument('-c', '--color', action='store_true', default=True,
                       help='Bật/tắt màu sắc (mặc định: bật)')
    parser.add_argument('--no-color', action='store_true',
                       help='Tắt màu sắc')
    parser.add_argument('-j', '--json', action='store_true',
                       help='Xuất thông tin dạng JSON')
    parser.add_argument('-y', '--yaml', action='store_true',
                       help='Xuất thông tin dạng YAML (cần pyyaml)')
    parser.add_argument('-s', '--short', action='store_true',
                       help='Hiển thị thông tin tóm tắt')
    parser.add_argument('-a', '--all', action='store_true',
                       help='Hiển thị tất cả thông tin chi tiết')
    parser.add_argument('-o', '--output', metavar='FILE',
                       help='Xuất kết quả ra file')
    parser.add_argument('--no-logo', action='store_true',
                       help='Không hiển thị logo ASCII')
    parser.add_argument('--filter', metavar='KEY1,KEY2,...',
                       help='Chỉ hiển thị các key được chỉ định')
    parser.add_argument('--exclude', metavar='KEY1,KEY2,...',
                       help='Ẩn các key được chỉ định')
    parser.add_argument('--watch', action='store_true',
                       help='Theo dõi và cập nhật thông tin real-time')
    parser.add_argument('--interval', type=int, default=2, metavar='SECONDS',
                       help='Thời gian cập nhật khi --watch (mặc định: 2)')
    
    args = parser.parse_args()
    
    # Xử lý màu sắc
    if args.no_color:
        Colors.disable()
    
    # Chế độ watch
    if args.watch:
        watch_mode(args)
        return
    
    # Thu thập thông tin
    si = SystemInfo()
    
    # Xuất định dạng đặc biệt
    if args.json:
        output = si.to_json(short=args.short)
    elif args.yaml:
        output = si.to_yaml(short=args.short)
    else:
        # Hiển thị thông tin
        si.display(
            short=args.short,
            no_logo=args.no_logo,
            filter_keys=args.filter.split(',') if args.filter else None,
            exclude_keys=args.exclude.split(',') if args.exclude else None
        )
        return
    
    # Xuất ra file hoặc stdout
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output)
        print(f"{Colors.GREEN}✅ Đã xuất kết quả ra file: {args.output}{Colors.RESET}")
    else:
        print(output)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}⏹️  Đã hủy bỏ.{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"{Colors.RED}❌ Lỗi: {e}{Colors.RESET}")
        import traceback
        traceback.print_exc()
        sys.exit(1)