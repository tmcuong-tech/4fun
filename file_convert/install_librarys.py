"""
install_librarys.py — Tự động cài đặt các thư viện cần thiết cho convert.py

Cách dùng:
    python install_librarys.py -i
    python install_librarys.py --install
"""

import argparse
import subprocess
import sys
from pathlib import Path


# ─────────────────────────────────────────
# Danh sách thư viện Python cần cài
# ─────────────────────────────────────────
PYTHON_PACKAGES = [
    "pypdf",
    "reportlab",
]

# ─────────────────────────────────────────
# Công cụ ngoài cần kiểm tra
# ─────────────────────────────────────────
EXTERNAL_TOOLS = [
    {
        "name": "LibreOffice (soffice)",
        "command": ["soffice", "--version"],
        "install_hint": (
            "Cài bằng: winget install TheDocumentFoundation.LibreOffice\n"
            "Sau đó thêm vào PATH: C:\\Program Files\\LibreOffice\\program"
        ),
    },
    {
        "name": "Pandoc",
        "command": ["pandoc", "--version"],
        "install_hint": "Cài bằng: winget install JohnMacFarlane.Pandoc",
    },
]


# ─────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────
def print_header(text: str):
    print(f"\n{'=' * 50}")
    print(f"  {text}")
    print(f"{'=' * 50}")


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
            f"Python {version_str} — Yêu cầu tối thiểu Python 3.10. "
            "Vui lòng nâng cấp tại https://www.python.org/downloads/"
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
        print_warn("Không thể nâng cấp pip. Tiếp tục với phiên bản hiện tại.")
        print(result.stderr.strip())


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
            print(result.stderr.strip())
            failed.append(package)

    if failed:
        print_warn(
            f"\nCác thư viện sau chưa cài được: {', '.join(failed)}\n"
            f"Thử cài thủ công: pip install {' '.join(failed)}"
        )
    else:
        print_ok("Tất cả thư viện Python đã được cài đặt thành công.")


# ─────────────────────────────────────────
# Kiểm tra công cụ ngoài
# ─────────────────────────────────────────
def check_external_tools():
    print_step("Kiểm tra công cụ ngoài (LibreOffice, Pandoc)...")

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
                # Lấy dòng đầu tiên của output làm version string
                version_line = (result.stdout or result.stderr).splitlines()[0]
                print_ok(f"{tool['name']} — {version_line.strip()}")
            else:
                raise FileNotFoundError

        except (FileNotFoundError, subprocess.TimeoutExpired):
            print_warn(f"{tool['name']} — không tìm thấy.")
            for line in tool["install_hint"].splitlines():
                print(f"           {line}")
            all_ok = False

    if not all_ok:
        print(
            "\n  Ghi chú: Sau khi cài LibreOffice hoặc Pandoc,\n"
            "  hãy mở terminal mới rồi chạy lại script để kiểm tra."
        )


# ─────────────────────────────────────────
# Xác minh import sau khi cài
# ─────────────────────────────────────────
def verify_imports():
    print_step("Xác minh import thư viện...")

    checks = {
        "pypdf": "from pypdf import PdfReader",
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
        description="Cài đặt tự động các thư viện cần thiết cho convert.py",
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
        help="Cài đặt tất cả thư viện cần thiết",
    )

    args = parser.parse_args()

    if not args.install:
        parser.print_help()
        sys.exit(0)

    print_header("Universal Document Converter — Cài đặt môi trường")

    check_python_version()
    upgrade_pip()
    install_python_packages()
    check_external_tools()
    success = verify_imports()

    print_header("Hoàn tất")

    if success:
        print(
            "\n  Môi trường Python đã sẵn sàng.\n"
            "  Dùng convert.py để bắt đầu chuyểuyển đổi tài liệu.\n"
            "\n  Ví dụ:\n"
            "    python convert.py -f report.docx -d pdf\n"
        )
    else:
        print(
            "\n  Một số thư viện chưa import được.\n"
            "  Kiểm tra lại các lỗi phía trên và thử cài thủ công.\n"
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
