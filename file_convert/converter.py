#!/usr/bin/env python3
"""
File Converter Script - Chuyển đổi định dạng file

Các luồng chuyển đổi được hỗ trợ:
  ppt/pptx -> pdf
  doc -> pdf
  txt -> md
  txt -> pdf
  pdf -> ppt/pptx
  pdf -> docx
  md -> pdf

Yêu cầu:
  - LibreOffice (cho doc, ppt/pptx, pdf -> ppt)
  - pdf2docx (cho pdf -> docx)
  - reportlab (cho txt/md -> pdf)

Usage:
    python file_converter.py -f <file1> <file2> ... -d <extension>

Options:
    -f, --files     Danh sách file nguồn cần chuyển đổi
    -d, --dest      Extension đích: pdf, docx, pptx, md
    -h, --help      Hiển thị hướng dẫn này

Examples:
    # Chuyển file.txt sang PDF
    python file_converter.py -f document.txt -d pdf
    
    # Chuyển nhiều file sang PDF
    python file_converter.py -f file1.txt file2.md -d pdf
    
    # Chuyển file PDF sang DOCX
    python file_converter.py -f document.pdf -d docx
    
    # Chuyển file PPT sang PDF
    python file_converter.py -f presentation.ppt -d pdf
    
    # Chuyển file DOC sang PDF
    python file_converter.py -f report.doc -d pdf
    
    # Chuyển file TXT sang MD
    python file_converter.py -f note.txt -d md
"""

import os
import sys
import re
import shutil
import subprocess
from pathlib import Path
from typing import Optional, Tuple, Dict, Callable

# =========================
# Kiểm tra thư viện
# =========================
try:
    from pdf2docx import Converter
except ImportError:
    print("⚠️  pdf2docx not installed. Install with: pip install pdf2docx")
    print("   PDF -> DOCX conversion will not work")
    Converter = None

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted
    from reportlab.pdfgen import canvas
except ImportError:
    print("⚠️  reportlab not installed. Install with: pip install reportlab")
    print("   TXT/MD -> PDF conversion will not work")

# =========================
# Màu sắc
# =========================
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

    @staticmethod
    def red(text): return f"{Colors.RED}{text}{Colors.RESET}"
    @staticmethod
    def green(text): return f"{Colors.GREEN}{text}{Colors.RESET}"
    @staticmethod
    def yellow(text): return f"{Colors.YELLOW}{text}{Colors.RESET}"
    @staticmethod
    def blue(text): return f"{Colors.BLUE}{text}{Colors.RESET}"
    @staticmethod
    def cyan(text): return f"{Colors.CYAN}{text}{Colors.RESET}"
    @staticmethod
    def bold(text): return f"{Colors.BOLD}{text}{Colors.RESET}"

# =========================
# LibreOffice detect
# =========================
SOFFICE = shutil.which("soffice") or shutil.which("libreoffice")

if not SOFFICE:
    # Kiểm tra các đường dẫn Windows phổ biến
    windows_paths = [
        r"C:\Program Files\LibreOffice\program\soffice.exe",
        r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
    ]
    for path in windows_paths:
        if Path(path).exists():
            SOFFICE = path
            break

if not SOFFICE:
    print(Colors.yellow("⚠️  LibreOffice not found. Install LibreOffice for DOC/PPT conversions."))
    print(Colors.yellow("   Download: https://www.libreoffice.org/download/"))

# =========================
# Utils
# =========================
def unique_output(path: Path) -> Path:
    """Trả về path không trùng bằng cách thêm _1, _2, … vào stem."""
    if not path.exists():
        return path
    i = 1
    while True:
        new_path = path.with_name(f"{path.stem}_{i}{path.suffix}")
        if not new_path.exists():
            return new_path
        i += 1


def normalize_ext(value: str) -> str:
    """Chuẩn hoá extension từ nhiều dạng đầu vào: 'docx', '.docx', 'hehe.docx' → 'docx'"""
    return Path(value).suffix.lstrip(".").lower() or value.lstrip(".").lower()


def check_file_exists(src: Path) -> bool:
    """Kiểm tra file tồn tại và hiển thị thông báo"""
    if not src.exists():
        print(Colors.red(f"❌ Không tìm thấy: {src}"))
        return False
    return True

# =========================
# TXT -> MD
# =========================
def txt_to_md(src: Path) -> None:
    """
    Chuyển đổi TXT sang MD với các tính năng:
    - Tự động phát hiện headings (dòng bắt đầu bằng #)
    - Chuyển đổi danh sách
    - Tạo link cho URL
    - Tạo email links
    - Giữ nguyên code blocks
    """
    if not check_file_exists(src):
        return
    
    dst = unique_output(src.with_suffix(".md"))
    
    try:
        content = src.read_text(encoding="utf-8", errors="ignore")
        lines = content.splitlines()
        
        md_lines = []
        in_code_block = False
        in_list = False
        
        for i, line in enumerate(lines):
            original = line
            stripped = line.strip()
            
            # === CODE BLOCK ===
            if stripped.startswith('```'):
                in_code_block = not in_code_block
                md_lines.append(line)
                continue
            
            if in_code_block:
                md_lines.append(line)
                continue
            
            # === DÒNG TRỐNG ===
            if not stripped:
                md_lines.append('')
                in_list = False
                continue
            
            # === HEADINGS (nếu dòng bắt đầu bằng #) ===
            if re.match(r'^#{1,6}\s+', stripped):
                md_lines.append(line)
                in_list = False
                continue
            
            # === DANH SÁCH CÓ THỨ TỰ ===
            if re.match(r'^\d+\.\s+', stripped):
                md_lines.append(line)
                in_list = True
                continue
            
            # === DANH SÁCH KHÔNG THỨ TỰ ===
            if re.match(r'^[\-\*\+]\s+', stripped):
                md_lines.append(line)
                in_list = True
                continue
            
            # === ĐƯỜNG KẺ NGANG ===
            if re.match(r'^[-*_]{3,}$', stripped):
                md_lines.append('---')
                in_list = False
                continue
            
            # === XỬ LÝ DÒNG VĂN BẢN ===
            processed = line
            
            # Chuyển đổi URL thành link Markdown
            urls = re.findall(r'https?://[^\s<>]+', processed)
            for url in urls:
                # Loại bỏ dấu câu ở cuối URL
                clean_url = re.sub(r'[.,;:!?)]$', '', url)
                display_text = clean_url[:50] + '...' if len(clean_url) > 50 else clean_url
                markdown_link = f'[{display_text}]({clean_url})'
                processed = processed.replace(url, markdown_link)
            
            # Chuyển đổi email thành mailto link
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', processed)
            for email in emails:
                processed = processed.replace(email, f'[{email}](mailto:{email})')
            
            # Chuyển đổi **bold** và *italic* từ văn bản
            processed = re.sub(r'\*\*(.+?)\*\*', r'**\1**', processed)  # Giữ nguyên bold
            processed = re.sub(r'\*(.+?)\*', r'*\1*', processed)       # Giữ nguyên italic
            
            md_lines.append(processed)
        
        # Nếu file kết thúc mà không có dòng trống, thêm vào
        if md_lines and md_lines[-1] != '':
            md_lines.append('')
        
        # Ghi file MD
        md_content = '\n'.join(md_lines)
        dst.write_text(md_content, encoding="utf-8")
        print(Colors.green(f"✅ Created: {dst}"))
        
        # Hiển thị thông tin
        print(Colors.blue(f"   Original: {src.stat().st_size} bytes"))
        print(Colors.blue(f"   Output: {dst.stat().st_size} bytes"))
        print(Colors.blue(f"   Lines: {len(lines)} → {len(md_lines)}"))
        
    except Exception as e:
        print(Colors.red(f"❌ Lỗi: {e}"))


# =========================
# TXT -> PDF
# =========================
def txt_to_pdf(src: Path) -> None:
    """Chuyển đổi TXT sang PDF sử dụng reportlab"""
    if not check_file_exists(src):
        return
    try:
        dst = unique_output(src.with_suffix(".pdf"))
        c = canvas.Canvas(str(dst))
        x, y = 40, 800

        with open(src, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                c.drawString(x, y, line.rstrip()[:120])
                y -= 18
                if y < 40:
                    c.showPage()
                    y = 800

        c.save()
        print(Colors.green(f"✅ Created: {dst}"))
    except Exception as e:
        print(Colors.red(f"❌ Lỗi: {e}"))


# =========================
# PDF -> DOCX
# =========================
def pdf_to_docx(src: Path) -> None:
    """Chuyển đổi PDF sang DOCX sử dụng pdf2docx"""
    if not check_file_exists(src):
        return
    if Converter is None:
        print(Colors.red("❌ pdf2docx not installed. Run: pip install pdf2docx"))
        return
    try:
        dst = unique_output(src.with_suffix(".docx"))
        cv = Converter(str(src))
        cv.convert(str(dst))
        cv.close()
        print(Colors.green(f"✅ Created: {dst}"))
    except Exception as e:
        print(Colors.red(f"❌ Lỗi: {e}"))


# =========================
# LibreOffice helper
# =========================
def _libreoffice_convert(src: Path, to_fmt: str) -> Optional[Path]:
    """Chạy LibreOffice headless để convert."""
    if not SOFFICE:
        print(Colors.red("❌ LibreOffice not found. Please install LibreOffice."))
        return None

    try:
        subprocess.run(
            [SOFFICE, "--headless", "--convert-to", to_fmt, str(src), "--outdir", str(src.parent)],
            check=True,
            capture_output=True,
            text=True,
        )
        expected = src.with_suffix(f".{to_fmt}")
        return expected
    except subprocess.CalledProcessError as e:
        print(Colors.red(f"❌ LibreOffice error: {e.stderr}"))
        return None
    except Exception as e:
        print(Colors.red(f"❌ Error: {e}"))
        return None


# =========================
# DOC -> PDF
# =========================
def doc_to_pdf(src: Path) -> None:
    """Chuyển đổi DOC sang PDF sử dụng LibreOffice"""
    if not check_file_exists(src):
        return
    result = _libreoffice_convert(src, "pdf")
    if result:
        print(Colors.green(f"✅ DOC->PDF: {result}"))


# =========================
# PPT / PPTX -> PDF
# =========================
def ppt_to_pdf(src: Path) -> None:
    """Chuyển đổi PPT/PPTX sang PDF sử dụng LibreOffice"""
    if not check_file_exists(src):
        return
    result = _libreoffice_convert(src, "pdf")
    if result:
        print(Colors.green(f"✅ PPT->PDF: {result}"))


# =========================
# PDF -> PPTX
# =========================
def pdf_to_ppt(src: Path) -> None:
    """Chuyển đổi PDF sang PPTX sử dụng LibreOffice"""
    if not check_file_exists(src):
        return
    result = _libreoffice_convert(src, "pptx")
    if result:
        print(Colors.green(f"✅ PDF->PPTX: {result}"))


# =========================
# MD -> PDF (dùng reportlab)
# =========================
def md_to_pdf(src: Path) -> None:
    """Chuyển đổi MD sang PDF sử dụng reportlab"""
    if not check_file_exists(src):
        return
    try:
        dst = unique_output(src.with_suffix(".pdf"))
        text = src.read_text(encoding="utf-8", errors="ignore")

        doc = SimpleDocTemplate(
            str(dst),
            pagesize=A4,
            leftMargin=20 * mm,
            rightMargin=20 * mm,
            topMargin=20 * mm,
            bottomMargin=20 * mm,
        )

        base = getSampleStyleSheet()
        styles = {
            "h1": ParagraphStyle("h1", parent=base["Heading1"], fontSize=20, spaceAfter=6),
            "h2": ParagraphStyle("h2", parent=base["Heading2"], fontSize=16, spaceAfter=4),
            "h3": ParagraphStyle("h3", parent=base["Heading3"], fontSize=13, spaceAfter=3),
            "body": ParagraphStyle("body", parent=base["Normal"], fontSize=11, leading=16),
            "code": ParagraphStyle("code", parent=base["Code"], fontSize=9, leading=13,
                                   fontName="Courier"),
            "bullet": ParagraphStyle("bullet", parent=base["Normal"], fontSize=11,
                                     leading=16, leftIndent=12, bulletIndent=0),
        }

        story = []
        in_code_block = False
        code_lines: list[str] = []

        def flush_code():
            if code_lines:
                story.append(Preformatted("\n".join(code_lines), styles["code"]))
                story.append(Spacer(1, 4 * mm))
            code_lines.clear()

        def escape(s: str) -> str:
            """Escape XML special chars cho Paragraph."""
            return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

        for line in text.splitlines():
            # code block fence
            if line.strip().startswith("```"):
                if in_code_block:
                    flush_code()
                    in_code_block = False
                else:
                    in_code_block = True
                continue

            if in_code_block:
                code_lines.append(line)
                continue

            # headings
            m = re.match(r"^(#{1,3})\s+(.*)", line)
            if m:
                level = len(m.group(1))
                content = escape(m.group(2))
                key = f"h{level}"
                story.append(Paragraph(content, styles[key]))
                story.append(Spacer(1, 2 * mm))
                continue

            # bullet / list
            m = re.match(r"^[\*\-\+]\s+(.*)", line)
            if m:
                content = escape(m.group(1))
                story.append(Paragraph(f"• {content}", styles["bullet"]))
                continue

            # numbered list
            m = re.match(r"^\d+\.\s+(.*)", line)
            if m:
                content = escape(m.group(1))
                story.append(Paragraph(f"• {content}", styles["bullet"]))
                continue

            # blank line
            if not line.strip():
                story.append(Spacer(1, 3 * mm))
                continue

            # normal paragraph
            content = escape(line)
            content = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", content)
            content = re.sub(r"\*(.+?)\*", r"<i>\1</i>", content)
            content = re.sub(r"`(.+?)`", r"<font name='Courier'>\1</font>", content)
            story.append(Paragraph(content, styles["body"]))

        flush_code()
        doc.build(story)
        print(Colors.green(f"✅ Created: {dst}"))
    except Exception as e:
        print(Colors.red(f"❌ Lỗi: {e}"))


# =========================
# Dispatcher
# =========================
_CONVERTERS: Dict[Tuple[str, str], Callable] = {
    ("ppt", "pdf"): ppt_to_pdf,
    ("pptx", "pdf"): ppt_to_pdf,
    ("doc", "pdf"): doc_to_pdf,
    ("txt", "md"): txt_to_md,
    ("pdf", "ppt"): pdf_to_ppt,
    ("pdf", "pptx"): pdf_to_ppt,
    ("pdf", "docx"): pdf_to_docx,
    ("md", "pdf"): md_to_pdf,
    ("txt", "pdf"): txt_to_pdf,
}


def convert(src: Path, target_ext: str) -> None:
    """Thực hiện chuyển đổi file"""
    s = src.suffix.lstrip(".").lower()
    t = normalize_ext(target_ext)

    fn = _CONVERTERS.get((s, t))
    if fn is None:
        print(Colors.yellow(f"⚠️  Không hỗ trợ: {s} -> {t}"))
        print(Colors.yellow(f"   Các luồng hỗ trợ: {', '.join([f'{a}->{b}' for (a,b) in _CONVERTERS.keys()])}"))
        return

    try:
        fn(src)
    except subprocess.CalledProcessError as e:
        print(Colors.red(f"❌ Lỗi khi chạy lệnh ngoài:\n{e.stderr}"))
    except Exception as e:
        print(Colors.red(f"❌ Lỗi: {src.name} → {e}"))


# =========================
# Show help
# =========================
def show_help():
    """Hiển thị hướng dẫn sử dụng"""
    help_text = f"""
{Colors.BOLD}{Colors.CYAN}╔══════════════════════════════════════════════════════════════╗
║              FILE CONVERTER SCRIPT                          ║
║         Chuyển đổi định dạng file đa năng                   ║
╚══════════════════════════════════════════════════════════════╝{Colors.RESET}

{Colors.BOLD}CÁC LUỒNG CHUYỂN ĐỔI HỖ TRỢ:{Colors.RESET}
  {Colors.GREEN}ppt/pptx -> pdf{Colors.RESET}  (sử dụng LibreOffice)
  {Colors.GREEN}doc -> pdf{Colors.RESET}      (sử dụng LibreOffice)
  {Colors.GREEN}txt -> md{Colors.RESET}       (sao chép nội dung)
  {Colors.GREEN}txt -> pdf{Colors.RESET}      (sử dụng reportlab)
  {Colors.GREEN}pdf -> ppt/pptx{Colors.RESET} (sử dụng LibreOffice)
  {Colors.GREEN}pdf -> docx{Colors.RESET}     (sử dụng pdf2docx)
  {Colors.GREEN}md -> pdf{Colors.RESET}       (sử dụng reportlab)

{Colors.BOLD}CÁCH SỬ DỤNG:{Colors.RESET}
  python file_converter.py -f <file1> <file2> ... -d <extension>

{Colors.BOLD}THAM SỐ:{Colors.RESET}
  -f, --files     Danh sách file nguồn cần chuyển đổi
  -d, --dest      Extension đích: pdf, docx, pptx, md
  -h, --help      Hiển thị hướng dẫn này

{Colors.BOLD}VÍ DỤ:{Colors.RESET}
  # Chuyển file.txt sang PDF
  python file_converter.py -f document.txt -d pdf
  
  # Chuyển nhiều file sang PDF
  python file_converter.py -f file1.txt file2.md -d pdf
  
  # Chuyển file PDF sang DOCX
  python file_converter.py -f document.pdf -d docx
  
  # Chuyển file PPT sang PDF
  python file_converter.py -f presentation.ppt -d pdf
  
  # Chuyển file DOC sang PDF
  python file_converter.py -f report.doc -d pdf
  
  # Chuyển file TXT sang MD
  python file_converter.py -f note.txt -d md

{Colors.YELLOW}YÊU CẦU:{Colors.RESET}
  - LibreOffice (cho doc, ppt/pptx, pdf -> ppt)
  - pdf2docx (cho pdf -> docx)
  - reportlab (cho txt/md -> pdf)

{Colors.YELLOW}CÀI ĐẶT:{Colors.RESET}
  pip install pdf2docx reportlab
    """
    print(help_text)


# =========================
# Main
# =========================
def main():
    """Hàm chính xử lý tham số dòng lệnh"""
    # Xử lý tham số dòng lệnh thủ công (không dùng argparse)
    args = sys.argv[1:]
    
    # Kiểm tra help
    if "-h" in args or "--help" in args or not args:
        show_help()
        return
    
    # Parse arguments manually
    files = []
    dest = None
    
    i = 0
    while i < len(args):
        arg = args[i]
        
        if arg in ["-f", "--files"]:
            i += 1
            while i < len(args) and not args[i].startswith("-"):
                files.append(args[i])
                i += 1
        elif arg in ["-d", "--dest"]:
            if i + 1 < len(args):
                dest = args[i + 1]
                i += 2
            else:
                print(Colors.red("❌ Missing destination extension"))
                show_help()
                return
        else:
            print(Colors.red(f"❌ Unknown option: {arg}"))
            show_help()
            return
    
    # Validate
    if not files:
        print(Colors.red("❌ No input files specified. Use -f to specify files."))
        show_help()
        return
    
    if not dest:
        print(Colors.red("❌ No destination extension specified. Use -d to specify extension."))
        show_help()
        return
    
    # Process files
    print(Colors.cyan(f"📁 Chuyển đổi {len(files)} file sang .{dest}..."))
    print(Colors.cyan("=" * 50))
    
    for file in files:
        path = Path(file)
        if not path.exists():
            print(Colors.red(f"❌ Không tìm thấy: {path}"))
            continue
        convert(path, dest)
    
    print(Colors.cyan("=" * 50))
    print(Colors.green("✅ Hoàn tất!"))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}⏹️  Đã hủy bỏ.{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        print(Colors.red(f"❌ Lỗi: {e}"))
        sys.exit(1)