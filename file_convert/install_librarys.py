"""
install_librarys.py — Tự động cài đặt các thư viện cần thiết cho converter.py

Cách dùng:
    python install_librarys.py -i
    python install_librarys.py --install
"""

import argparse
import subprocess
import sys
from pathlib import Path


# ─────────────────────────────────────────
# Thư viện Python cần cài
# (khớp với import trong converter.py)
# ─────────────────────────────────────────
PYTHON_PACKAGES = [
    "pdf2docx",    # pdf  -> docx
    "reportlab",   # txt  -> pdf, md -> pdf
]

# ─────────────────────────────────────────
# Công cụ ngoài cần kiểm tra
# ─────────────────────────────────────────
EXTERNAL_TOOLS = [
    {
        "name": "LibreOffice (soffice)",
        "command": ["soffice", "--version"],
        "required_for": "ppt/pptx → pdf, doc → pdf, pdf → ppt",
        "install_hint": (
            "Cài bằng: winget install TheDocumentFoundation.LibreOffice\n"
            "Sau đó thêm vào PATH: C:\\Program Files\\LibreOffice\\program"
        ),
    },
]

# ─────────────────────────────────────────
# Font cần kiểm tra (Fira Code)
# ─────────────────────────────────────────
FIRA_CANDIDATES = [
    r"C:\Windows\Fonts\FiraCode-Regular.ttf",
    str(Path.home() / "AppData/Local/Microsoft/Windows/Fonts/FiraCode-Regular.ttf"),
    "/usr/share/fonts/truetype/firacode/FiraCode-Regular.ttf",
    "/usr/share/fonts/firacode/FiraCode-Regular.ttf",
    str(Path.home() / "Library/Fonts/FiraCode-Regular.ttf"),
    "/Library/Fonts/FiraCode-Regular.ttf",
]


# ─────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────
def print_header(text: str):
    print(f"\n{'=' * 52}")
    print(f"  {text}")
    print(f"{'=' * 52}")


def print_step(text: str):
    print(f"\n>>> {text}")


def print_ok(text: str):
    print(f"  [OK]  {text}")


def print_warn(text: str):
    print(f"  [!!]  {text}")


def print_err(text: str):
    print(f"  [XX]  {text}")


# ─────────────────────────────────────────
# Kiểm tra phiên bản Python
# ─────────────────────────────────────────
def check_python_version():
    print_step("Kiểm tra phiên bản Python...")

    major = sys.version_info.major
    minor = sys.version_info.minor
    version_str = f"{major}.{minor}.{sys.version_info.micro}"

    if major < 3 or (major == 3 and minor < 10):
        print_err(
            f"Python {version_str} — Yêu cầu tối thiểu Python 3.10.\n"
            "  Vui lòng nâng cấp tại https://www.python.org/downloads/"
        )
        sys.exit(1)

    print_ok(f"Python {version_str}")


# ─────────────────────────────────────────
# Nâng cấp pip
# ─────────────────────────────────────────
def upgrade_pip():
    print_step("Nâng cấp pip...")

    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", "--upgrade", "pip"],
        capture_output=True,
        text=True,
    )

    if result.returncode == 0:
        print_ok("pip đã được cập nhật.")
    else:
        print_warn("Không thể nâng cấp pip — tiếp tục với phiên bản hiện tại.")
        if result.stderr.strip():
            print(f"  {result.stderr.strip()}")


# ─────────────────────────────────────────
# Cài thư viện Python
# ─────────────────────────────────────────
def install_python_packages():
    print_step(f"Cài đặt thư viện Python: {', '.join(PYTHON_PACKAGES)}")

    failed = []

    for package in PYTHON_PACKAGES:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", package],
            capture_output=True,
            text=True,
        )

        if result.returncode == 0:
            print_ok(f"{package} — đã cài đặt.")
        else:
            print_err(f"{package} — cài đặt thất bại.")
            if result.stderr.strip():
                print(f"  {result.stderr.strip()}")
            failed.append(package)

    if failed:
        print_warn(
            f"Các thư viện sau chưa cài được: {', '.join(failed)}\n"
            f"  Thử cài thủ công: pip install {' '.join(failed)}"
        )
    else:
        print_ok("Tất cả thư viện Python đã được cài đặt thành công.")


# ─────────────────────────────────────────
# Kiểm tra công cụ ngoài
# ─────────────────────────────────────────
def check_external_tools():
    print_step("Kiểm tra công cụ ngoài...")

    all_ok = True

    for tool in EXTERNAL_TOOLS:
        try:
            result = subprocess.run(
                tool["command"],
                capture_output=True,
                text=True,
                timeout=10,
            )

            if result.returncode == 0:
                version_line = (result.stdout or result.stderr).splitlines()[0]
                print_ok(f"{tool['name']} — {version_line.strip()}")
            else:
                raise FileNotFoundError

        except (FileNotFoundError, subprocess.TimeoutExpired):
            print_warn(f"{tool['name']} — không tìm thấy.")
            print(f"           Cần cho: {tool['required_for']}")
            for line in tool["install_hint"].splitlines():
                print(f"           {line}")
            all_ok = False

    if not all_ok:
        print(
            "\n  Ghi chú: Sau khi cài LibreOffice, hãy mở terminal mới\n"
            "  rồi chạy lại script để kiểm tra."
        )


# ─────────────────────────────────────────
# Kiểm tra font Fira Code
# ─────────────────────────────────────────
def check_fira_code():
    print_step("Kiểm tra font Fira Code...")

    found = next((p for p in FIRA_CANDIDATES if Path(p).exists()), None)

    if found:
        print_ok(f"Fira Code — tìm thấy tại: {found}")
    else:
        print_warn("Fira Code — không tìm thấy.")
        print(
            "           Tải tại: https://github.com/tonsky/FiraCode/releases\n"
            "           Giải nén rồi double-click từng file .ttf → Install.\n"
            "           (hoặc: winget install tonsky.FiraCode)"
        )


# ─────────────────────────────────────────
# Xác minh import sau khi cài
# ─────────────────────────────────────────
def verify_imports():
    print_step("Xác minh import thư viện...")

    checks = {
        "pdf2docx":  "from pdf2docx import Converter",
        "reportlab": "from reportlab.pdfgen import canvas",
    }

    all_ok = True

    for name, stmt in checks.items():
        try:
            exec(stmt)
            print_ok(f"{name} — import thành công.")
        except ImportError as e:
            print_err(f"{name} — import thất bại: {e}")
            all_ok = False

    return all_ok


# ─────────────────────────────────────────
# Main
# ─────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(
        description="Cài đặt tự động các thư viện cần thiết cho converter.py",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Ví dụ:\n"
            "  python install_librarys.py -i\n"
            "  python install_librarys.py --install\n"
        ),
    )

    parser.add_argument(
        "-i", "--install",
        action="store_true",
        help="Cài đặt tất cả thư viện và kiểm tra môi trường",
    )

    args = parser.parse_args()

    if not args.install:
        parser.print_help()
        sys.exit(0)

    print_header("File Converter — Cài đặt môi trường")

    check_python_version()
    upgrade_pip()
    install_python_packages()
    check_external_tools()
    check_fira_code()
    success = verify_imports()

    print_header("Hoàn tất")

    if success:
        print(
            "\n  Môi trường Python đã sẵn sàng.\n"
            "  Dùng converter.py để bắt đầu chuyển đổi tài liệu.\n"
            "\n  Các luồng hỗ trợ:\n"
            "    python converter.py -f slide.pptx  -d pdf\n"
            "    python converter.py -f report.doc  -d pdf\n"
            "    python converter.py -f notes.txt   -d md\n"
            "    python converter.py -f notes.txt   -d pdf\n"
            "    python converter.py -f deck.pdf    -d pptx\n"
            "    python converter.py -f doc.pdf     -d docx\n"
            "    python converter.py -f readme.md   -d pdf\n"
        )
    else:
        print(
            "\n  Một số thư viện chưa import được.\n"
            "  Kiểm tra lại các lỗi phía trên và thử cài thủ công.\n"
        )
        sys.exit(1)


if __name__ == "__main__":
    main()