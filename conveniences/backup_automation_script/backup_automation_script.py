#!/usr/bin/env python3
"""
Backup Automation Script
Usage: python backup.py -f <file_path> [-d <date>] [options]

Arguments:
    -f, --file      Path to file or directory to backup (supports wildcards like *.txt, folder/*)
    -d, --date      Date in format DD-MM-YYYY (optional, defaults to current date & time)
    -p, --path      Output path for backup files (optional, defaults to ./backup/)
    -c, --compress  Compress backup to zip
    -v, --verbose   Show detailed output
    --pattern       Backup pattern (e.g., *.txt, *.py)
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
import platform
from pathlib import Path
from typing import Optional, Dict, Any, List

# ─── Cross-platform helpers ───────────────────────────────────────────────────

IS_WINDOWS = platform.system() == "Windows"

def safe_path(*parts) -> str:
    """Tạo đường dẫn tương thích Windows & Linux"""
    return str(Path(*parts))

def normalize(path: str) -> str:
    """Chuẩn hoá đường dẫn theo hệ điều hành"""
    return str(Path(path).resolve())


class BackupAutomation:
    """Quản lý backup tự động – tương thích Windows & Linux"""

    DEFAULT_BACKUP_DIR = "backup"   # thư mục mặc định khi không truyền -p

    def __init__(self, verbose: bool = False):
        self.verbose = verbose
        self.backup_history_file = safe_path(os.getcwd(), "backup_history.json")
        self.backup_history: List[Dict[str, Any]] = self._load_history()
        self.files_backed_up: List[str] = []
        self.total_size: int = 0

    # ── Lịch sử ──────────────────────────────────────────────────────────────

    def _load_history(self) -> List[Dict[str, Any]]:
        if os.path.exists(self.backup_history_file):
            try:
                with open(self.backup_history_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return []
        return []

    def _save_history(self):
        try:
            with open(self.backup_history_file, "w", encoding="utf-8") as f:
                json.dump(self.backup_history, f, indent=2, ensure_ascii=False)
        except Exception as e:
            self._log(f"Không thể lưu lịch sử: {e}", "WARNING")

    # ── Logging ──────────────────────────────────────────────────────────────

    def _log(self, message: str, level: str = "INFO"):
        if self.verbose or level in ("ERROR", "WARNING"):
            ts = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"[{ts}] [{level}] {message}")

    # ── Tiện ích ─────────────────────────────────────────────────────────────

    def _get_current_datetime_str(self) -> str:
        """Trả về chuỗi ngày-giờ hiện tại dạng DD-MM-YYYY_HH-MM-SS"""
        return datetime.datetime.now().strftime("%d-%m-%Y_%H-%M-%S")

    def _get_current_date_str(self) -> str:
        """Trả về chuỗi ngày hiện tại dạng DD-MM-YYYY"""
        return datetime.datetime.now().strftime("%d-%m-%Y")

    def _validate_date(self, date_str: str) -> bool:
        try:
            datetime.datetime.strptime(date_str, "%d-%m-%Y")
            return True
        except ValueError:
            return False

    def _make_backup_name(self, original_path: str, date_str: str) -> str:
        """
        Tạo tên backup: filename_DD-MM-YYYY_HH-MM-SS_backup
        Nếu date_str đã có giờ (do lấy tự động) thì dùng thẳng, ngược lại
        ghép thêm giờ hiện tại để tránh trùng.
        """
        base = Path(original_path).stem or Path(original_path).name or "backup"
        # Loại bỏ ký tự không hợp lệ trên Windows
        if IS_WINDOWS:
            for ch in r'\/:*?"<>|':
                base = base.replace(ch, "_")
        return f"{base}_{date_str}_backup"

    def _get_file_info(self, file_path: str) -> Dict[str, Any]:
        try:
            st = os.stat(file_path)
            return {
                "size": st.st_size,
                "size_mb": st.st_size / (1024 * 1024),
                "modified": datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
                "md5": self._md5(file_path),
            }
        except Exception as e:
            self._log(f"Không thể lấy thông tin file: {e}", "ERROR")
            return {}

    def _md5(self, file_path: str) -> str:
        try:
            h = hashlib.md5()
            with open(file_path, "rb") as f:
                for chunk in iter(lambda: f.read(65536), b""):
                    h.update(chunk)
            return h.hexdigest()
        except Exception:
            return "N/A"

    # ── Mở rộng pattern ──────────────────────────────────────────────────────

    def _expand_pattern(self, pattern: str) -> List[str]:
        files = []
        if "*" in pattern or "?" in pattern:
            dir_part = os.path.dirname(pattern) or "."
            name_part = os.path.basename(pattern)
            if os.path.isdir(dir_part):
                for root, _, fnames in os.walk(dir_part):
                    for fn in fnames:
                        if fnmatch.fnmatch(fn, name_part):
                            files.append(safe_path(root, fn))
        elif os.path.isfile(pattern):
            files.append(pattern)
        elif os.path.isdir(pattern):
            for root, _, fnames in os.walk(pattern):
                for fn in fnames:
                    files.append(safe_path(root, fn))
        return files

    # ── Sao chép file ────────────────────────────────────────────────────────

    def _copy_file(self, src: str, dest_dir: str, keep_structure: bool,
                   common_base: str):
        """Copy một file vào dest_dir, xử lý trùng tên."""
        if keep_structure:
            rel = os.path.relpath(src, common_base)
            dest = safe_path(dest_dir, rel)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
        else:
            dest = safe_path(dest_dir, os.path.basename(src))
            # Tránh ghi đè khi trùng tên
            if os.path.exists(dest):
                stem, ext = os.path.splitext(os.path.basename(src))
                counter = 1
                while os.path.exists(dest):
                    dest = safe_path(dest_dir, f"{stem}_{counter}{ext}")
                    counter += 1
        shutil.copy2(src, dest)
        info = self._get_file_info(src)
        self.files_backed_up.append(src)
        self.total_size += info.get("size", 0)
        self._log(f"  ✅ {os.path.basename(src)} ({info.get('size_mb', 0):.2f} MB)")

    # ── Hàm backup chính ─────────────────────────────────────────────────────

    def backup(
        self,
        source_path: str,
        date_str: Optional[str],
        output_path: Optional[str],
        compress: bool = False,
        glob_pattern: Optional[str] = None,
        recursive: bool = False,
        keep_structure: bool = False,
    ) -> bool:
        """
        Điểm vào chính.

        Parameters
        ----------
        source_path   : file / thư mục / glob cần backup
        date_str      : None  →  lấy ngày-giờ hiện tại tự động
                        chuỗi DD-MM-YYYY  → dùng ngày đó + giờ hiện tại
        output_path   : None  →  <cwd>/backup/
                        chuỗi path       → thư mục đó
        """
        # ── Xử lý date_str ──────────────────────────────────────────────────
        if date_str is None:
            # Không truyền -d → lấy ngày + giờ hiện tại
            effective_date = self._get_current_datetime_str()
            self._log(f"Không có tham số -d, dùng thời gian hiện tại: {effective_date}")
        elif self._validate_date(date_str):
            # Truyền ngày hợp lệ → ghép giờ hiện tại để tên file không bị trùng
            time_part = datetime.datetime.now().strftime("%H-%M-%S")
            effective_date = f"{date_str}_{time_part}"
        else:
            self._log(f"Định dạng ngày không hợp lệ '{date_str}', dùng thời gian hiện tại.", "WARNING")
            effective_date = self._get_current_datetime_str()

        # ── Xử lý output_path ───────────────────────────────────────────────
        if output_path is None:
            dest_root = safe_path(os.getcwd(), self.DEFAULT_BACKUP_DIR)
            self._log(f"Không có tham số -p, lưu vào: {dest_root}")
        else:
            dest_root = str(Path(output_path))

        os.makedirs(dest_root, exist_ok=True)

        # ── Thu thập danh sách file ──────────────────────────────────────────
        if glob_pattern:
            base_dir = source_path if os.path.isdir(source_path) else os.path.dirname(source_path) or "."
            files = self._collect_by_pattern(base_dir, glob_pattern, recursive)
        elif "*" in source_path or "?" in source_path:
            files = self._expand_pattern(source_path)
        elif os.path.isfile(source_path):
            files = [source_path]
        elif os.path.isdir(source_path):
            files = self._collect_dir(source_path, recursive)
        else:
            self._log(f"❌ Không tìm thấy: {source_path}", "ERROR")
            return False

        if not files:
            self._log("❌ Không có file nào phù hợp để backup.", "ERROR")
            return False

        # ── Tạo thư mục backup con ──────────────────────────────────────────
        backup_name = self._make_backup_name(source_path, effective_date)
        backup_dir = safe_path(dest_root, backup_name)
        os.makedirs(backup_dir, exist_ok=True)

        # common base để giữ cấu trúc
        try:
            common_base = os.path.commonpath(files)
            if os.path.isfile(common_base):
                common_base = os.path.dirname(common_base)
        except ValueError:
            common_base = os.getcwd()

        self.files_backed_up = []
        self.total_size = 0

        for f in files:
            try:
                self._copy_file(f, backup_dir, keep_structure, common_base)
            except Exception as e:
                self._log(f"⚠️  Bỏ qua {f}: {e}", "WARNING")

        # ── Nén (tuỳ chọn) ──────────────────────────────────────────────────
        zip_path = None
        if compress:
            zip_path = backup_dir + ".zip"
            self._compress(backup_dir, zip_path)
            shutil.rmtree(backup_dir, ignore_errors=True)
            self._log(f"   Đã nén thành: {zip_path}")

        # ── Ghi lịch sử ─────────────────────────────────────────────────────
        self.backup_history.append({
            "source": normalize(source_path),
            "backup_dir": normalize(zip_path or backup_dir),
            "backup_name": backup_name,
            "backup_date": effective_date,
            "backup_time": datetime.datetime.now().strftime("%H:%M:%S"),
            "files_count": len(self.files_backed_up),
            "total_size_mb": round(self.total_size / (1024 * 1024), 3),
            "compressed": compress,
            "os": platform.system(),
        })
        self._save_history()

        # ── Tóm tắt ─────────────────────────────────────────────────────────
        print(f"\n✅ Backup thành công!")
        print(f"   Số file     : {len(self.files_backed_up)}")
        print(f"   Dung lượng  : {self.total_size / (1024 * 1024):.2f} MB")
        print(f"   Lưu tại     : {normalize(zip_path or backup_dir)}")
        return True

    # ── Helpers thu thập file ────────────────────────────────────────────────

    def _collect_dir(self, directory: str, recursive: bool) -> List[str]:
        files = []
        if recursive:
            for root, _, fnames in os.walk(directory):
                for fn in fnames:
                    files.append(safe_path(root, fn))
        else:
            for item in os.listdir(directory):
                full = safe_path(directory, item)
                if os.path.isfile(full):
                    files.append(full)
        return files

    def _collect_by_pattern(self, base_dir: str, pattern: str, recursive: bool) -> List[str]:
        files = []
        if recursive:
            for root, _, fnames in os.walk(base_dir):
                for fn in fnames:
                    if fnmatch.fnmatch(fn, pattern):
                        files.append(safe_path(root, fn))
        else:
            for item in os.listdir(base_dir):
                full = safe_path(base_dir, item)
                if os.path.isfile(full) and fnmatch.fnmatch(item, pattern):
                    files.append(full)
        return files

    # ── Nén ─────────────────────────────────────────────────────────────────

    def _compress(self, source_dir: str, zip_path: str):
        self._log(f"Đang nén {source_dir} → {zip_path}")
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for root, _, fnames in os.walk(source_dir):
                for fn in fnames:
                    fp = safe_path(root, fn)
                    arcname = os.path.relpath(fp, os.path.dirname(source_dir))
                    zf.write(fp, arcname)

    # ── Lịch sử ─────────────────────────────────────────────────────────────

    def list_backups(self, limit: int = 10):
        if not self.backup_history:
            print("📂 Chưa có backup nào.")
            return
        print("\n📂 Lịch sử Backup:")
        print("=" * 70)
        for i, bk in enumerate(self.backup_history[-limit:], 1):
            print(f"{i:>3}. {bk.get('backup_name', 'Unknown')}")
            print(f"       Nguồn      : {bk.get('source', '?')}")
            print(f"       Lưu tại    : {bk.get('backup_dir', '?')}")
            print(f"       Thời gian  : {bk.get('backup_date', '?')}")
            print(f"       Số file    : {bk.get('files_count', '?')}")
            print(f"       Dung lượng : {bk.get('total_size_mb', 0):.2f} MB")
            print(f"       Nén        : {'Có' if bk.get('compressed') else 'Không'}")
            print(f"       Hệ điều hành: {bk.get('os', '?')}")
            print("-" * 70)

    # ── Help ─────────────────────────────────────────────────────────────────

    def show_help(self):
        print("""
╔══════════════════════════════════════════════════════════════╗
║              BACKUP AUTOMATION SCRIPT                        ║
╚══════════════════════════════════════════════════════════════╝

CÁCH SỬ DỤNG:
    python backup.py -f <đường_dẫn> [options]

THAM SỐ BẮT BUỘC:
    -f, --file <path>      File, thư mục hoặc glob (*.txt) cần backup

THAM SỐ TÙY CHỌN:
    -d, --date <date>      Ngày backup (DD-MM-YYYY).
                           Mặc định: lấy ngày + giờ hiện tại tự động.

    -p, --path <dir>       Thư mục lưu backup.
                           Mặc định: <thư_mục_hiện_tại>/backup/

    --pattern <pat>        Lọc file theo pattern (vd: *.txt, *.py)

    -r, --recursive        Backup đệ quy trong thư mục con

    -k, --keep             Giữ nguyên cấu trúc thư mục gốc

    -c, --compress         Nén kết quả thành file .zip

    -v, --verbose          Hiển thị chi tiết

    -l, --list [n]         Xem n backup gần nhất (mặc định 10)

    -h, --help             Hiển thị hướng dẫn

TÊN FILE / THƯ MỤC BACKUP:
    <tên_gốc>_DD-MM-YYYY_HH-MM-SS_backup[.zip]
    Ví dụ: report_19-06-2026_14-30-00_backup/

VÍ DỤ:
    # Backup một file, lưu vào ./backup/ (mặc định)
    python backup.py -f report.txt

    # Chỉ định ngày
    python backup.py -f report.txt -d 19-06-2026

    # Chỉ định thư mục lưu
    python backup.py -f report.txt -p D:\\MyBackups        # Windows
    python backup.py -f report.txt -p /mnt/nas/backups    # Linux

    # Backup toàn bộ thư mục, giữ cấu trúc
    python backup.py -f ./project -k -v

    # Backup đệ quy chỉ file .py và nén
    python backup.py -f ./src --pattern "*.py" -r -c

    # Xem lịch sử
    python backup.py -l
    python backup.py -l 20
""")


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Backup Automation Script",
        add_help=False,
    )
    parser.add_argument("-f", "--file",      help="File / thư mục / glob cần backup")
    parser.add_argument("-d", "--date",      help="Ngày backup (DD-MM-YYYY); mặc định: thời gian hiện tại")
    parser.add_argument("-p", "--path",      help="Thư mục lưu backup; mặc định: ./backup/")
    parser.add_argument("-c", "--compress",  action="store_true", help="Nén thành .zip")
    parser.add_argument("--pattern",         help="Lọc file theo glob pattern (*.txt ...)")
    parser.add_argument("-r", "--recursive", action="store_true", help="Backup đệ quy")
    parser.add_argument("-k", "--keep",      action="store_true", help="Giữ cấu trúc thư mục")
    parser.add_argument("-v", "--verbose",   action="store_true", help="Hiển thị chi tiết")
    parser.add_argument("-l", "--list",      nargs="?", const=10, type=int,
                        help="Xem n backup gần nhất")
    parser.add_argument("-h", "--help",      action="store_true", help="Hiển thị hướng dẫn")

    args = parser.parse_args()
    mgr = BackupAutomation(verbose=args.verbose)

    if args.help:
        mgr.show_help()
        return

    if args.list is not None:
        mgr.list_backups(args.list)
        return

    if not args.file:
        print("❌ Thiếu tham số -f/--file")
        print("   Dùng -h để xem hướng dẫn.")
        sys.exit(1)

    success = mgr.backup(
        source_path=args.file,
        date_str=args.date,          # None nếu không truyền -d
        output_path=args.path,       # None nếu không truyền -p
        compress=args.compress,
        glob_pattern=args.pattern,
        recursive=args.recursive,
        keep_structure=args.keep,
    )
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⏹️  Đã huỷ backup.")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Lỗi không xác định: {e}")
        sys.exit(1)