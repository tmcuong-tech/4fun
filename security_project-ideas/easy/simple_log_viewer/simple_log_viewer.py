#!/usr/bin/env python3
"""
Simple Log Viewer - Công cụ xem và phân tích log file

Usage:
    python log_viewer.py [options] [log_file]

Options:
    -h, --help              Hiển thị hướng dẫn sử dụng
    -v, --version           Hiển thị phiên bản
    
    # Hiển thị
    -f, --follow            Theo dõi log real-time (tail -f)
    -n, --lines N           Số dòng hiển thị (mặc định: 50)
    -t, --tail              Hiển thị từ cuối file
    
    # Lọc
    --filter PATTERN        Lọc log theo pattern
    --exclude PATTERN       Loại bỏ log theo pattern
    --level LEVEL           Lọc theo level (INFO, WARNING, ERROR, DEBUG)
    --date DATE             Lọc theo ngày (YYYY-MM-DD)
    --time START-END        Lọc theo khoảng thời gian (HH:MM-HH:MM)
    --regex PATTERN         Sử dụng regex để lọc
    
    # Định dạng
    --json                  Xem log dạng JSON
    --csv                   Xuất log ra CSV
    --html                  Xuất log ra HTML
    
    # Phân tích
    --stats                 Hiển thị thống kê log
    --top N                 Hiển thị N dòng log phổ biến nhất
    --errors                Chỉ hiển thị lỗi
    --warnings              Chỉ hiển thị cảnh báo
    
    # Output
    -o, --output FILE       Xuất kết quả ra file
    --color                 Bật màu sắc (mặc định: auto)
    --no-color              Tắt màu sắc
    
    # Khác
    --watch                 Theo dõi và cập nhật liên tục
    --interval SECONDS      Thời gian cập nhật (mặc định: 2)
"""

import os
import sys
import re
import json
import csv
import time
import datetime
import argparse
import subprocess
from typing import List, Dict, Any, Optional, Tuple
from collections import Counter, defaultdict
from pathlib import Path

# --- Constants ---
VERSION = "1.0.0"

# --- Colors ---
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'
    
    # Level colors
    LEVEL_COLORS = {
        'ERROR': RED,
        'WARNING': YELLOW,
        'INFO': GREEN,
        'DEBUG': BLUE,
        'CRITICAL': RED + BOLD,
        'FATAL': RED + BOLD,
    }
    
    @staticmethod
    def disable():
        """Tắt màu sắc"""
        for attr in dir(Colors):
            if not attr.startswith('_') and isinstance(getattr(Colors, attr), str):
                setattr(Colors, attr, '')

# --- Log Parser ---
class LogParser:
    """Parser cho các định dạng log khác nhau"""
    
    @staticmethod
    def parse_line(line: str) -> Dict[str, Any]:
        """Phân tích một dòng log"""
        result = {
            'raw': line,
            'timestamp': None,
            'level': None,
            'message': line,
            'source': None,
            'pid': None,
            'thread': None
        }
        
        # Pattern cho log thông thường
        patterns = [
            # [2024-01-15 10:30:45] [INFO] Message
            (r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]\s*\[(\w+)\]\s*(.*)', 
             lambda m: {'timestamp': m.group(1), 'level': m.group(2), 'message': m.group(3)}),
            
            # 2024-01-15 10:30:45 INFO Message
            (r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s+(\w+)\s+(.*)',
             lambda m: {'timestamp': m.group(1), 'level': m.group(2), 'message': m.group(3)}),
            
            # [INFO] Message
            (r'\[(\w+)\]\s*(.*)',
             lambda m: {'level': m.group(1), 'message': m.group(2)}),
            
            # ERROR: Message
            (r'^(ERROR|WARNING|INFO|DEBUG|CRITICAL|FATAL):\s*(.*)',
             lambda m: {'level': m.group(1), 'message': m.group(2)}),
        ]
        
        for pattern, handler in patterns:
            match = re.match(pattern, line)
            if match:
                parsed = handler(match)
                result.update(parsed)
                break
        
        # Trích xuất PID và Thread nếu có
        pid_match = re.search(r'\[PID:(\d+)\]', result['message'])
        if pid_match:
            result['pid'] = pid_match.group(1)
        
        thread_match = re.search(r'\[Thread:(\w+)\]', result['message'])
        if thread_match:
            result['thread'] = thread_match.group(1)
        
        return result

# --- Log Viewer ---
class LogViewer:
    """Lớp chính để xem và phân tích log"""
    
    def __init__(self, file_path: str = None, use_color: bool = True):
        self.file_path = file_path
        self.use_color = use_color
        self.lines = []
        self.parsed_lines = []
        self.stats = {}
        self.parser = LogParser()
        
        if file_path and os.path.exists(file_path):
            self.load_file(file_path)
    
    def load_file(self, file_path: str):
        """Tải file log"""
        self.file_path = file_path
        self.lines = []
        self.parsed_lines = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                self.lines = f.readlines()
            
            # Phân tích từng dòng
            for line in self.lines:
                self.parsed_lines.append(self.parser.parse_line(line.rstrip('\n')))
            
            self._calculate_stats()
            
        except Exception as e:
            print(f"{Colors.RED}❌ Lỗi đọc file: {e}{Colors.RESET}")
    
    def _calculate_stats(self):
        """Tính toán thống kê"""
        self.stats = {
            'total_lines': len(self.parsed_lines),
            'levels': defaultdict(int),
            'dates': defaultdict(int),
            'hours': defaultdict(int),
            'sources': defaultdict(int),
        }
        
        for parsed in self.parsed_lines:
            if parsed['level']:
                self.stats['levels'][parsed['level']] += 1
            
            if parsed['timestamp']:
                try:
                    dt = datetime.datetime.fromisoformat(parsed['timestamp'])
                    date = dt.strftime('%Y-%m-%d')
                    hour = dt.strftime('%H:00')
                    self.stats['dates'][date] += 1
                    self.stats['hours'][hour] += 1
                except:
                    pass
            
            if parsed['source']:
                self.stats['sources'][parsed['source']] += 1
    
    def get_lines(self, tail: int = None, filter_pattern: str = None, 
                 exclude_pattern: str = None, level: str = None,
                 date: str = None, time_range: str = None,
                 use_regex: bool = False) -> List[Dict[str, Any]]:
        """Lấy danh sách dòng log theo điều kiện"""
        result = self.parsed_lines
        
        # Tail
        if tail:
            result = result[-tail:]
        
        # Lọc theo level
        if level:
            level = level.upper()
            result = [p for p in result if p['level'] == level]
        
        # Lọc theo ngày
        if date:
            result = [p for p in result if p['timestamp'] and p['timestamp'].startswith(date)]
        
        # Lọc theo khoảng thời gian
        if time_range:
            try:
                start_time, end_time = time_range.split('-')
                result = [p for p in result if p['timestamp'] and 
                         start_time <= p['timestamp'].split()[1][:5] <= end_time]
            except:
                pass
        
        # Lọc theo pattern
        if filter_pattern:
            if use_regex:
                regex = re.compile(filter_pattern)
                result = [p for p in result if regex.search(p['raw'])]
            else:
                pattern = filter_pattern.lower()
                result = [p for p in result if pattern in p['raw'].lower()]
        
        # Loại bỏ theo pattern
        if exclude_pattern:
            if use_regex:
                regex = re.compile(exclude_pattern)
                result = [p for p in result if not regex.search(p['raw'])]
            else:
                pattern = exclude_pattern.lower()
                result = [p for p in result if pattern not in p['raw'].lower()]
        
        return result
    
    def display(self, tail: int = None, filter_pattern: str = None,
               exclude_pattern: str = None, level: str = None,
               date: str = None, time_range: str = None,
               use_regex: bool = False, show_stats: bool = False,
               top: int = None, errors_only: bool = False,
               warnings_only: bool = False):
        """Hiển thị log"""
        
        # Lọc dữ liệu
        if errors_only:
            lines = self.get_lines(tail, filter_pattern, exclude_pattern, 'ERROR', date, time_range, use_regex)
        elif warnings_only:
            lines = self.get_lines(tail, filter_pattern, exclude_pattern, 'WARNING', date, time_range, use_regex)
        else:
            lines = self.get_lines(tail, filter_pattern, exclude_pattern, level, date, time_range, use_regex)
        
        # Hiển thị thống kê
        if show_stats:
            self.display_stats()
            print()
        
        # Hiển thị top
        if top:
            self.display_top(top)
            print()
        
        # Hiển thị log
        if not lines:
            print(f"{Colors.YELLOW}📭 Không có log nào phù hợp.{Colors.RESET}")
            return
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN} LOG ({len(lines)} dòng){Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")
        
        for parsed in lines:
            self._display_line(parsed)
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
    
    def _display_line(self, parsed: Dict[str, Any]):
        """Hiển thị một dòng log có màu"""
        if not self.use_color:
            print(parsed['raw'])
            return
        
        # Màu cho level
        level = parsed['level']
        level_color = Colors.LEVEL_COLORS.get(level, Colors.WHITE)
        
        # Định dạng hiển thị
        parts = []
        
        if parsed['timestamp']:
            parts.append(f"{Colors.CYAN}{parsed['timestamp']}{Colors.RESET}")
        
        if level:
            parts.append(f"{level_color}[{level}]{Colors.RESET}")
        
        parts.append(parsed['message'])
        
        # Thêm thông tin PID nếu có
        if parsed['pid']:
            parts.append(f"{Colors.MAGENTA}[PID:{parsed['pid']}]{Colors.RESET}")
        
        print(' '.join(parts))
    
    def display_stats(self):
        """Hiển thị thống kê log"""
        if not self.stats:
            print(f"{Colors.YELLOW}📭 Không có dữ liệu thống kê.{Colors.RESET}")
            return
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN} THỐNG KÊ LOG{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        
        # Tổng số dòng
        print(f"{Colors.BOLD}Total Lines:{Colors.RESET} {self.stats['total_lines']}")
        
        # Phân bố level
        if self.stats['levels']:
            print(f"\n{Colors.BOLD}Levels:{Colors.RESET}")
            for level, count in sorted(self.stats['levels'].items(), key=lambda x: x[1], reverse=True):
                color = Colors.LEVEL_COLORS.get(level, Colors.WHITE)
                bar = '█' * int((count / max(self.stats['levels'].values())) * 30)
                print(f"  {color}{level:<10}{Colors.RESET} {count:>6} {bar}")
        
        # Phân bố theo ngày
        if self.stats['dates']:
            print(f"\n{Colors.BOLD}By Date:{Colors.RESET}")
            for date, count in sorted(self.stats['dates'].items()):
                bar = '█' * int((count / max(self.stats['dates'].values())) * 30)
                print(f"  {date} {count:>6} {bar}")
        
        # Phân bố theo giờ
        if self.stats['hours']:
            print(f"\n{Colors.BOLD}By Hour:{Colors.RESET}")
            for hour, count in sorted(self.stats['hours'].items()):
                bar = '█' * int((count / max(self.stats['hours'].values())) * 30)
                print(f"  {hour} {count:>6} {bar}")
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
    
    def display_top(self, n: int = 10):
        """Hiển thị top N dòng log phổ biến nhất"""
        messages = [p['message'] for p in self.parsed_lines]
        counter = Counter(messages)
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN} TOP {n} LOG PHỔ BIẾN NHẤT{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        
        for i, (message, count) in enumerate(counter.most_common(n), 1):
            print(f"{Colors.YELLOW}{i:>3}.{Colors.RESET} {count:>6} lần - {message[:80]}")
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
    
    def follow(self, filter_pattern: str = None, level: str = None):
        """Theo dõi log real-time (tail -f)"""
        if not self.file_path:
            print(f"{Colors.RED}❌ Chưa có file log.{Colors.RESET}")
            return
        
        print(f"{Colors.GREEN}📋 Đang theo dõi: {self.file_path}{Colors.RESET}")
        print(f"{Colors.YELLOW}📋 Nhấn Ctrl+C để dừng{Colors.RESET}\n")
        
        try:
            # Sử dụng tail -f nếu có
            cmd = ['tail', '-f', self.file_path]
            process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            
            for line in process.stdout:
                parsed = self.parser.parse_line(line.rstrip('\n'))
                
                # Áp dụng filter
                if filter_pattern and filter_pattern.lower() not in parsed['raw'].lower():
                    continue
                if level and parsed['level'] != level.upper():
                    continue
                
                self._display_line(parsed)
                
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}⏹️ Đã dừng theo dõi.{Colors.RESET}")
        except Exception as e:
            print(f"{Colors.RED}❌ Lỗi: {e}{Colors.RESET}")
    
    def export_json(self, output_file: str, tail: int = None):
        """Xuất log ra JSON"""
        lines = self.get_lines(tail)
        data = [p['raw'] for p in lines]
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"{Colors.GREEN}✅ Đã xuất JSON ra: {output_file}{Colors.RESET}")
    
    def export_csv(self, output_file: str, tail: int = None):
        """Xuất log ra CSV"""
        lines = self.get_lines(tail)
        
        with open(output_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Timestamp', 'Level', 'Message', 'PID', 'Thread'])
            
            for parsed in lines:
                writer.writerow([
                    parsed['timestamp'],
                    parsed['level'],
                    parsed['message'],
                    parsed['pid'],
                    parsed['thread']
                ])
        
        print(f"{Colors.GREEN}✅ Đã xuất CSV ra: {output_file}{Colors.RESET}")
    
    def export_html(self, output_file: str, tail: int = None):
        """Xuất log ra HTML"""
        lines = self.get_lines(tail)
        
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Log Viewer - {self.file_path}</title>
            <meta charset="utf-8">
            <style>
                body {{ font-family: monospace; margin: 20px; background: #f5f5f5; }}
                .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 20px; }}
                h1 {{ color: #333; }}
                .log-line {{ padding: 2px 5px; border-bottom: 1px solid #eee; }}
                .ERROR {{ color: #ff0000; }}
                .WARNING {{ color: #ff9900; }}
                .INFO {{ color: #009900; }}
                .DEBUG {{ color: #0066cc; }}
                .timestamp {{ color: #666; }}
                .level {{ font-weight: bold; }}
                .pid {{ color: #9900cc; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>📋 Log Viewer</h1>
                <p><strong>File:</strong> {self.file_path}</p>
                <p><strong>Total:</strong> {len(lines)} lines</p>
                <hr>
        """
        
        for parsed in lines:
            level_class = parsed['level'] or ''
            timestamp = parsed['timestamp'] or ''
            message = parsed['message']
            pid = parsed['pid'] or ''
            
            html += f"""
                <div class="log-line">
                    <span class="timestamp">{timestamp}</span>
                    <span class="level {level_class}">[{level_class}]</span>
                    <span>{message}</span>
                    {f'<span class="pid">[PID:{pid}]</span>' if pid else ''}
                </div>
            """
        
        html += """
            </div>
        </body>
        </html>
        """
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(f"{Colors.GREEN}✅ Đã xuất HTML ra: {output_file}{Colors.RESET}")
    
    def watch(self, interval: int = 2, filter_pattern: str = None,
              exclude_pattern: str = None, level: str = None,
              use_regex: bool = False):
        """Theo dõi và cập nhật log liên tục"""
        try:
            last_size = os.path.getsize(self.file_path) if os.path.exists(self.file_path) else 0
            
            while True:
                # Clear screen
                os.system('cls' if os.name == 'nt' else 'clear')
                
                # Đọc file
                self.load_file(self.file_path)
                
                # Hiển thị
                self.display(
                    tail=100,
                    filter_pattern=filter_pattern,
                    exclude_pattern=exclude_pattern,
                    level=level,
                    use_regex=use_regex
                )
                
                print(f"\n{Colors.YELLOW}⏱️  Cập nhật mỗi {interval} giây. Nhấn Ctrl+C để thoát.{Colors.RESET}")
                time.sleep(interval)
                
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}✅ Đã dừng theo dõi.{Colors.RESET}")
        except Exception as e:
            print(f"{Colors.RED}❌ Lỗi: {e}{Colors.RESET}")

# --- CLI Interface ---
def main():
    parser = argparse.ArgumentParser(
        description="Simple Log Viewer - Công cụ xem và phân tích log file",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ví dụ:
  # Xem log cơ bản
  python log_viewer.py app.log
  
  # Xem 100 dòng cuối
  python log_viewer.py app.log -n 100
  
  # Theo dõi real-time
  python log_viewer.py app.log -f
  
  # Lọc theo level ERROR
  python log_viewer.py app.log --level ERROR
  
  # Lọc theo pattern
  python log_viewer.py app.log --filter "database connection"
  
  # Thống kê log
  python log_viewer.py app.log --stats
  
  # Top 10 log phổ biến
  python log_viewer.py app.log --top 10
  
  # Xuất ra JSON
  python log_viewer.py app.log -o log.json
        """
    )
    
    parser.add_argument('log_file', nargs='?', help='Đường dẫn đến file log')
    parser.add_argument('-v', '--version', action='version', version=f'Simple Log Viewer v{VERSION}')
    
    # Display options
    parser.add_argument('-n', '--lines', type=int, default=50, help='Số dòng hiển thị')
    parser.add_argument('-f', '--follow', action='store_true', help='Theo dõi real-time')
    parser.add_argument('-t', '--tail', action='store_true', help='Hiển thị từ cuối file')
    
    # Filter options
    parser.add_argument('--filter', help='Lọc log theo pattern')
    parser.add_argument('--exclude', help='Loại bỏ log theo pattern')
    parser.add_argument('--level', choices=['INFO', 'WARNING', 'ERROR', 'DEBUG', 'CRITICAL'], 
                       help='Lọc theo level')
    parser.add_argument('--date', help='Lọc theo ngày (YYYY-MM-DD)')
    parser.add_argument('--time', help='Lọc theo khoảng thời gian (HH:MM-HH:MM)')
    parser.add_argument('--regex', action='store_true', help='Sử dụng regex để lọc')
    
    # Analysis options
    parser.add_argument('--stats', action='store_true', help='Hiển thị thống kê')
    parser.add_argument('--top', type=int, help='Hiển thị top N log phổ biến nhất')
    parser.add_argument('--errors', action='store_true', help='Chỉ hiển thị lỗi')
    parser.add_argument('--warnings', action='store_true', help='Chỉ hiển thị cảnh báo')
    
    # Output options
    parser.add_argument('-o', '--output', help='Xuất kết quả ra file')
    parser.add_argument('--json', action='store_true', help='Xuất ra JSON')
    parser.add_argument('--csv', action='store_true', help='Xuất ra CSV')
    parser.add_argument('--html', action='store_true', help='Xuất ra HTML')
    parser.add_argument('--no-color', action='store_true', help='Tắt màu sắc')
    
    # Watch options
    parser.add_argument('--watch', action='store_true', help='Theo dõi và cập nhật liên tục')
    parser.add_argument('--interval', type=int, default=2, help='Thời gian cập nhật (giây)')
    
    args = parser.parse_args()
    
    # Xử lý màu sắc
    if args.no_color:
        Colors.disable()
    
    # Nếu không có file log và không ở chế độ khác
    if not args.log_file:
        print(f"{Colors.RED}❌ Vui lòng chỉ định file log.{Colors.RESET}")
        print(f"   Sử dụng -h để xem hướng dẫn")
        return
    
    # Kiểm tra file
    if not os.path.exists(args.log_file):
        print(f"{Colors.RED}❌ File '{args.log_file}' không tồn tại!{Colors.RESET}")
        return
    
    # Tạo viewer
    viewer = LogViewer(args.log_file, use_color=not args.no_color)
    
    # Chế độ theo dõi real-time
    if args.watch:
        viewer.watch(
            interval=args.interval,
            filter_pattern=args.filter,
            exclude_pattern=args.exclude,
            level=args.level,
            use_regex=args.regex
        )
        return
    
    # Chế độ follow (tail -f)
    if args.follow:
        viewer.follow(
            filter_pattern=args.filter,
            level=args.level
        )
        return
    
    # Xuất file
    if args.output or args.json or args.csv or args.html:
        output_file = args.output or f"log_output.{'json' if args.json else 'csv' if args.csv else 'html'}"
        
        if args.json:
            viewer.export_json(output_file, args.lines if args.tail else None)
        elif args.csv:
            viewer.export_csv(output_file, args.lines if args.tail else None)
        elif args.html:
            viewer.export_html(output_file, args.lines if args.tail else None)
        else:
            # Mặc định xuất text
            lines = viewer.get_lines(args.lines if args.tail else None)
            with open(output_file, 'w', encoding='utf-8') as f:
                for line in lines:
                    f.write(line['raw'] + '\n')
            print(f"{Colors.GREEN}✅ Đã xuất ra: {output_file}{Colors.RESET}")
        return
    
    # Hiển thị bình thường
    viewer.display(
        tail=args.lines if args.tail else None,
        filter_pattern=args.filter,
        exclude_pattern=args.exclude,
        level=args.level,
        date=args.date,
        time_range=args.time,
        use_regex=args.regex,
        show_stats=args.stats,
        top=args.top,
        errors_only=args.errors,
        warnings_only=args.warnings
    )

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}⏹️ Đã hủy bỏ.{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"{Colors.RED}❌ Lỗi: {e}{Colors.RESET}")
        import traceback
        traceback.print_exc()
        sys.exit(1)