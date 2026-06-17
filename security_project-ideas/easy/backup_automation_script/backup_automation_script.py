#!/usr/bin/env python3
"""
Backup Automation Script
Usage: python backup.py -f <file_path> [-d <date>] [options]

Arguments:
    -f, --file      Path to file or directory to backup (supports wildcards like *.txt, folder/*)
    -d, --date      Date in format DD-MM-YYYY (optional, defaults to current date)
    -o, --output    Output directory for backup files (optional)
    -c, --compress  Compress backup to zip
    -v, --verbose   Show detailed output
    -p, --pattern   Backup pattern (e.g., *.txt, *.py)
    -r, --recursive Recursive backup for directories
    -k, --keep      Keep original directory structure in backup
    -l, --list [n]  Show recent backups
    -h, --help      Show this help message
"""

import os
import sys
import shutil
import argparse
import datetime
import zipfile
import json
import hashlib
import fnmatch
from pathlib import Path
from typing import Optional, Dict, Any, List, Tuple

class BackupAutomation:
    """Lớp quản lý backup tự động"""
    
    def __init__(self, verbose: bool = False):
        self.verbose = verbose
        self.backup_history_file = "backup_history.json"
        self.backup_history = self.load_history()
        self.files_backed_up = []
        self.total_size = 0
    
    def load_history(self) -> List[Dict[str, Any]]:
        """Tải lịch sử backup từ file JSON"""
        if os.path.exists(self.backup_history_file):
            try:
                with open(self.backup_history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_history(self):
        """Lưu lịch sử backup vào file JSON"""
        try:
            with open(self.backup_history_file, 'w', encoding='utf-8') as f:
                json.dump(self.backup_history, f, indent=2, ensure_ascii=False)
        except Exception as e:
            self.log(f"Không thể lưu lịch sử: {e}", "WARNING")
    
    def log(self, message: str, level: str = "INFO"):
        """In log với định dạng"""
        if self.verbose or level in ["ERROR", "WARNING"]:
            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"[{timestamp}] [{level}] {message}")
    
    def get_backup_filename(self, original_path: str, date_str: str, ext: str = "") -> str:
        """Tạo tên file backup"""
        base_name = os.path.splitext(os.path.basename(original_path))[0]
        backup_name = f"{base_name}_{date_str}_backup"
        if ext:
            backup_name += ext
        return backup_name
    
    def get_backup_dirname(self, original_path: str, date_str: str) -> str:
        """Tạo tên thư mục backup"""
        base_name = os.path.basename(original_path)
        if not base_name or base_name == '*':
            base_name = "backup"
        return f"{base_name}_{date_str}_backup"
    
    def validate_date(self, date_str: str) -> bool:
        """Kiểm tra định dạng ngày tháng"""
        try:
            datetime.datetime.strptime(date_str, "%d-%m-%Y")
            return True
        except ValueError:
            return False
    
    def get_current_date(self) -> str:
        """Lấy ngày hiện tại theo định dạng DD-MM-YYYY"""
        return datetime.datetime.now().strftime("%d-%m-%Y")
    
    def get_file_info(self, file_path: str) -> Dict[str, Any]:
        """Lấy thông tin file"""
        try:
            stat = os.stat(file_path)
            return {
                'size': stat.st_size,
                'size_mb': stat.st_size / (1024 * 1024),
                'modified_time': datetime.datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
                'created_time': datetime.datetime.fromtimestamp(stat.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
                'md5': self.get_file_md5(file_path)
            }
        except Exception as e:
            self.log(f"Không thể lấy thông tin file: {e}", "ERROR")
            return {}
    
    def get_file_md5(self, file_path: str) -> str:
        """Tính MD5 hash của file"""
        try:
            hash_md5 = hashlib.md5()
            with open(file_path, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except:
            return "N/A"
    
    def expand_pattern(self, pattern: str) -> List[str]:
        """Mở rộng pattern để lấy danh sách file"""
        files = []
        
        # Nếu là pattern với *
        if '*' in pattern or '?' in pattern:
            dir_path = os.path.dirname(pattern) or '.'
            pattern_name = os.path.basename(pattern)
            
            if os.path.exists(dir_path):
                for root, dirs, files_in_dir in os.walk(dir_path):
                    for file in files_in_dir:
                        if fnmatch.fnmatch(file, pattern_name):
                            files.append(os.path.join(root, file))
        else:
            # Nếu là đường dẫn cụ thể
            if os.path.exists(pattern):
                if os.path.isfile(pattern):
                    files.append(pattern)
                elif os.path.isdir(pattern):
                    # Nếu là thư mục, lấy tất cả file trong đó
                    for root, dirs, files_in_dir in os.walk(pattern):
                        for file in files_in_dir:
                            files.append(os.path.join(root, file))
        
        return files
    
    def backup_files(self, source_paths: List[str], dest_dir: str, date_str: str, 
                    keep_structure: bool = False) -> bool:
        """Backup nhiều file"""
        try:
            if not source_paths:
                self.log("❌ Không có file nào để backup", "ERROR")
                return False
            
            # Tạo thư mục đích
            os.makedirs(dest_dir, exist_ok=True)
            
            backup_dir_name = self.get_backup_dirname(
                os.path.commonpath(source_paths) if len(source_paths) > 1 else source_paths[0],
                date_str
            )
            backup_dir = os.path.join(dest_dir, backup_dir_name)
            os.makedirs(backup_dir, exist_ok=True)
            
            self.files_backed_up = []
            self.total_size = 0
            
            for source_path in source_paths:
                if not os.path.exists(source_path):
                    self.log(f"⚠️  Bỏ qua: {source_path} (không tồn tại)", "WARNING")
                    continue
                
                if os.path.isfile(source_path):
                    # Backup file
                    if keep_structure:
                        # Giữ cấu trúc thư mục
                        rel_path = os.path.relpath(source_path, os.path.commonpath(source_paths))
                        dest_file = os.path.join(backup_dir, rel_path)
                        os.makedirs(os.path.dirname(dest_file), exist_ok=True)
                        shutil.copy2(source_path, dest_file)
                    else:
                        # Copy vào thư mục backup
                        shutil.copy2(source_path, backup_dir)
                    
                    self.files_backed_up.append(source_path)
                    file_info = self.get_file_info(source_path)
                    self.total_size += file_info.get('size', 0)
                    self.log(f"  ✅ {os.path.basename(source_path)} ({file_info.get('size_mb', 0):.2f} MB)")
                
                elif os.path.isdir(source_path):
                    # Backup thư mục con
                    self._backup_subdirectory(source_path, backup_dir, date_str, keep_structure)
            
            # Lưu thông tin backup
            backup_info = {
                'source': [os.path.abspath(p) for p in source_paths],
                'backup': os.path.abspath(backup_dir),
                'backup_name': backup_dir_name,
                'backup_date': date_str,
                'backup_time': datetime.datetime.now().strftime("%H:%M:%S"),
                'files_count': len(self.files_backed_up),
                'total_size_mb': self.total_size / (1024 * 1024),
                'type': 'multiple_files' if len(source_paths) > 1 else 'file'
            }
            
            self.backup_history.append(backup_info)
            self.save_history()
            
            self.log(f"\n✅ Backup thành công!")
            self.log(f"   Số file: {len(self.files_backed_up)}")
            self.log(f"   Tổng dung lượng: {self.total_size / (1024 * 1024):.2f} MB")
            self.log(f"   Thư mục backup: {backup_dir}")
            
            return True
            
        except Exception as e:
            self.log(f"❌ Lỗi backup: {e}", "ERROR")
            return False
    
    def _backup_subdirectory(self, source_dir: str, backup_dir: str, date_str: str, keep_structure: bool):
        """Backup một thư mục con"""
        try:
            dir_name = os.path.basename(source_dir)
            
            if keep_structure:
                # Giữ cấu trúc thư mục
                dest_dir = os.path.join(backup_dir, dir_name)
                os.makedirs(dest_dir, exist_ok=True)
                
                for root, dirs, files in os.walk(source_dir):
                    for file in files:
                        src_file = os.path.join(root, file)
                        rel_path = os.path.relpath(src_file, source_dir)
                        dest_file = os.path.join(dest_dir, rel_path)
                        os.makedirs(os.path.dirname(dest_file), exist_ok=True)
                        shutil.copy2(src_file, dest_file)
                        self.files_backed_up.append(src_file)
                        file_info = self.get_file_info(src_file)
                        self.total_size += file_info.get('size', 0)
            else:
                # Copy tất cả file vào thư mục backup chính
                for root, dirs, files in os.walk(source_dir):
                    for file in files:
                        src_file = os.path.join(root, file)
                        dest_file = os.path.join(backup_dir, os.path.basename(src_file))
                        # Xử lý trùng tên file
                        counter = 1
                        while os.path.exists(dest_file):
                            name, ext = os.path.splitext(os.path.basename(src_file))
                            dest_file = os.path.join(backup_dir, f"{name}_{counter}{ext}")
                            counter += 1
                        shutil.copy2(src_file, dest_file)
                        self.files_backed_up.append(src_file)
                        file_info = self.get_file_info(src_file)
                        self.total_size += file_info.get('size', 0)
                
                # Backup thư mục con
                for item in os.listdir(source_dir):
                    item_path = os.path.join(source_dir, item)
                    if os.path.isdir(item_path):
                        self._backup_subdirectory(item_path, backup_dir, date_str, keep_structure)
        
        except Exception as e:
            self.log(f"❌ Lỗi backup thư mục con {source_dir}: {e}", "ERROR")
    
    def backup_with_pattern(self, source_path: str, dest_dir: str, date_str: str, 
                           pattern: str = None, recursive: bool = False,
                           keep_structure: bool = False) -> bool:
        """Backup với pattern"""
        files_to_backup = []
        
        # Nếu có pattern
        if pattern:
            # Tìm file theo pattern
            base_dir = source_path if os.path.isdir(source_path) else os.path.dirname(source_path)
            if recursive:
                for root, dirs, files in os.walk(base_dir):
                    for file in files:
                        if fnmatch.fnmatch(file, pattern):
                            files_to_backup.append(os.path.join(root, file))
            else:
                for item in os.listdir(base_dir):
                    item_path = os.path.join(base_dir, item)
                    if os.path.isfile(item_path) and fnmatch.fnmatch(item, pattern):
                        files_to_backup.append(item_path)
        else:
            # Không có pattern, backup tất cả
            if os.path.isdir(source_path):
                for root, dirs, files in os.walk(source_path):
                    for file in files:
                        files_to_backup.append(os.path.join(root, file))
            else:
                files_to_backup = [source_path]
        
        return self.backup_files(files_to_backup, dest_dir, date_str, keep_structure)
    
    def backup(self, source_path: str, date_str: Optional[str] = None, 
              output_dir: Optional[str] = None, compress: bool = False,
              pattern: Optional[str] = None, recursive: bool = False,
              keep_structure: bool = False) -> bool:
        """Hàm backup chính"""
        # Xử lý ngày tháng
        if date_str is None:
            date_str = self.get_current_date()
        elif not self.validate_date(date_str):
            self.log(f"Định dạng ngày không hợp lệ: {date_str}. Sử dụng ngày hiện tại.", "WARNING")
            date_str = self.get_current_date()
        
        # Xử lý thư mục đầu ra
        if output_dir is None:
            output_dir = os.path.join(os.getcwd(), "backups")
        
        # Kiểm tra source
        if not os.path.exists(source_path) and not pattern:
            self.log(f"❌ Không tìm thấy: {source_path}", "ERROR")
            return False
        
        # Nếu có pattern hoặc là thư mục
        if pattern or os.path.isdir(source_path):
            return self.backup_with_pattern(source_path, output_dir, date_str, pattern, recursive, keep_structure)
        elif os.path.isfile(source_path):
            # Backup một file
            return self.backup_files([source_path], output_dir, date_str, keep_structure)
        else:
            self.log(f"❌ Đường dẫn không hợp lệ: {source_path}", "ERROR")
            return False
    
    def list_backups(self, limit: int = 10):
        """Hiển thị danh sách backup gần đây"""
        if not self.backup_history:
            print("📂 Chưa có backup nào.")
            return
        
        print("\n📂 Lịch sử Backup:")
        print("=" * 80)
        for i, backup in enumerate(self.backup_history[-limit:], 1):
            print(f"{i}. {backup.get('backup_name', 'Unknown')}")
            print(f"   Nguồn: {backup.get('source', 'Unknown')}")
            if isinstance(backup['source'], list):
                print(f"   Số file: {len(backup['source'])}")
            print(f"   Ngày: {backup.get('backup_date', 'Unknown')}")
            print(f"   Loại: {backup.get('type', 'Unknown')}")
            if 'files_count' in backup:
                print(f"   File count: {backup['files_count']}")
            if 'total_size_mb' in backup:
                print(f"   Tổng dung lượng: {backup['total_size_mb']:.2f} MB")
            print("-" * 40)
    
    def show_help(self):
        """Hiển thị hướng dẫn sử dụng"""
        help_text = """
╔══════════════════════════════════════════════════════════════╗
║              BACKUP AUTOMATION SCRIPT                        ║
╚══════════════════════════════════════════════════════════════╝

CÁCH SỬ DỤNG:
    python backup.py -f <đường_dẫn> [options]

THAM SỐ BẮT BUỘC:
    -f, --file <path>    Đường dẫn đến file, thư mục hoặc pattern cần backup

THAM SỐ TÙY CHỌN:
    -d, --date <date>    Ngày backup (định dạng: DD-MM-YYYY)
                         Mặc định: ngày hiện tại
    
    -o, --output <dir>   Thư mục lưu backup
                         Mặc định: ./backups
    
    -c, --compress       Nén backup thành file zip (chỉ với thư mục)
    
    -p, --pattern <pat>  Backup pattern (ví dụ: *.txt, *.py)
                         Sử dụng với -f để chỉ định thư mục
    
    -r, --recursive      Backup đệ quy cho thư mục
    
    -k, --keep           Giữ nguyên cấu trúc thư mục trong backup
    
    -v, --verbose        Hiển thị chi tiết quá trình backup
    
    -l, --list [n]       Hiển thị n backup gần nhất (mặc định: 10)
    
    -h, --help           Hiển thị hướng dẫn này

VÍ DỤ:
    # Backup một file
    python backup.py -f document.txt
    
    # Backup một thư mục
    python backup.py -f ./project
    
    # Backup tất cả file .txt trong thư mục
    python backup.py -f ./documents -p "*.txt"
    
    # Backup đệ quy tất cả file .py
    python backup.py -f ./src -p "*.py" -r
    
    # Backup với ngày chỉ định
    python backup.py -f data.csv -d 15-12-2024
    
    # Backup giữ cấu trúc thư mục
    python backup.py -f ./project -k
    
    # Backup thư mục và nén
    python backup.py -f ./project -c -v
    
    # Backup vào thư mục chỉ định
    python backup.py -f photo.jpg -o ./my_backups
    
    # Xem lịch sử backup
    python backup.py -l
    python backup.py -l 20

FILE BACKUP ĐƯỢC TẠO:
    File: tên_file_ngày_tháng_năm_backup.txt
    Ví dụ: myfile_15-12-2024_backup.txt
    
    Thư mục: tên_thư_mục_ngày_tháng_năm_backup/
    Ví dụ: project_15-12-2024_backup/
        """
        print(help_text)

def main():
    """Hàm chính"""
    parser = argparse.ArgumentParser(
        description="Backup Automation Script",
        add_help=False
    )
    
    parser.add_argument('-f', '--file', help='Đường dẫn đến file hoặc thư mục cần backup')
    parser.add_argument('-d', '--date', help='Ngày backup (DD-MM-YYYY)')
    parser.add_argument('-o', '--output', help='Thư mục lưu backup')
    parser.add_argument('-c', '--compress', action='store_true', help='Nén backup thành zip')
    parser.add_argument('-p', '--pattern', help='Pattern để lọc file (ví dụ: *.txt)')
    parser.add_argument('-r', '--recursive', action='store_true', help='Backup đệ quy')
    parser.add_argument('-k', '--keep', action='store_true', help='Giữ cấu trúc thư mục')
    parser.add_argument('-v', '--verbose', action='store_true', help='Hiển thị chi tiết')
    parser.add_argument('-l', '--list', nargs='?', const=10, type=int, help='Hiển thị lịch sử backup')
    parser.add_argument('-h', '--help', action='store_true', help='Hiển thị hướng dẫn')
    
    args = parser.parse_args()
    
    # Tạo đối tượng backup
    backup = BackupAutomation(verbose=args.verbose)
    
    # Xử lý các lệnh
    if args.help:
        backup.show_help()
        return
    
    if args.list is not None:
        backup.list_backups(args.list)
        return
    
    if not args.file:
        print("❌ Lỗi: Thiếu tham số -f/--file")
        print("   Sử dụng -h để xem hướng dẫn")
        return
    
    # Thực hiện backup
    success = backup.backup(
        source_path=args.file,
        date_str=args.date,
        output_dir=args.output,
        compress=args.compress,
        pattern=args.pattern,
        recursive=args.recursive,
        keep_structure=args.keep
    )
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⏹️ Đã hủy bỏ quá trình backup.")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Lỗi không xác định: {e}")
        sys.exit(1)