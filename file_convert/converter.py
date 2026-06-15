import argparse
import re
import shutil
import subprocess
from pathlib import Path

from pdf2docx import Converter
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted
from reportlab.pdfgen import canvas


# =========================
# LibreOffice detect
# =========================
SOFFICE = shutil.which("soffice") or shutil.which("libreoffice")

if not SOFFICE:
    windows_path = r"C:\Program Files\LibreOffice\program\soffice.exe"
    if Path(windows_path).exists():
        SOFFICE = windows_path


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
    """
    Chuẩn hoá extension từ nhiều dạng đầu vào:
      'docx', '.docx', 'hehe.docx'  →  'docx'
    """
    return Path(value).suffix.lstrip(".").lower() or value.lstrip(".").lower()


# =========================
# TXT -> MD
# =========================
def txt_to_md(src: Path) -> None:
    dst = unique_output(src.with_suffix(".md"))
    dst.write_text(src.read_text(encoding="utf-8", errors="ignore"), encoding="utf-8")
    print(f"[+] Created: {dst}")


# =========================
# TXT -> PDF
# =========================
def txt_to_pdf(src: Path) -> None:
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
    print(f"[+] Created: {dst}")


# =========================
# PDF -> DOCX
# =========================
def pdf_to_docx(src: Path) -> None:
    dst = unique_output(src.with_suffix(".docx"))
    cv = Converter(str(src))
    cv.convert(str(dst))
    cv.close()
    print(f"[+] Created: {dst}")


# =========================
# LibreOffice helper
# =========================
def _libreoffice_convert(src: Path, to_fmt: str) -> Path:
    """Chạy LibreOffice headless để convert."""
    if not SOFFICE:
        raise FileNotFoundError("LibreOffice not found. Hãy cài LibreOffice và thử lại.")

    subprocess.run(
        [SOFFICE, "--headless", "--convert-to", to_fmt, str(src), "--outdir", str(src.parent)],
        check=True,
        capture_output=True,
        text=True,
    )

    expected = src.with_suffix(f".{to_fmt}")
    return expected


# =========================
# DOC -> PDF
# =========================
def doc_to_pdf(src: Path) -> None:
    out = _libreoffice_convert(src, "pdf")
    print(f"[+] DOC->PDF: {out}")


# =========================
# PPT / PPTX -> PDF
# =========================
def ppt_to_pdf(src: Path) -> None:
    out = _libreoffice_convert(src, "pdf")
    print(f"[+] PPT->PDF: {out}")


# =========================
# PDF -> PPTX
# =========================
def pdf_to_ppt(src: Path) -> None:
    out = _libreoffice_convert(src, "pptx")
    print(f"[+] PDF->PPT: {out}")


# =========================
# MD -> PDF  (dùng reportlab, không cần pandoc/xelatex)
# =========================
def md_to_pdf(src: Path) -> None:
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
        # --- code block fence ---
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

        # --- headings ---
        m = re.match(r"^(#{1,3})\s+(.*)", line)
        if m:
            level = len(m.group(1))
            content = escape(m.group(2))
            key = f"h{level}"
            story.append(Paragraph(content, styles[key]))
            story.append(Spacer(1, 2 * mm))
            continue

        # --- bullet / list ---
        m = re.match(r"^[\*\-\+]\s+(.*)", line)
        if m:
            content = escape(m.group(1))
            story.append(Paragraph(f"• {content}", styles["bullet"]))
            continue

        # --- numbered list ---
        m = re.match(r"^\d+\.\s+(.*)", line)
        if m:
            content = escape(m.group(1))
            story.append(Paragraph(f"• {content}", styles["bullet"]))
            continue

        # --- blank line ---
        if not line.strip():
            story.append(Spacer(1, 3 * mm))
            continue

        # --- normal paragraph ---
        # inline bold / italic (đơn giản)
        content = escape(line)
        content = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", content)
        content = re.sub(r"\*(.+?)\*",     r"<i>\1</i>", content)
        content = re.sub(r"`(.+?)`",        r"<font name='Courier'>\1</font>", content)
        story.append(Paragraph(content, styles["body"]))

    flush_code()  # đóng code block nếu file kết thúc mà chưa đóng

    doc.build(story)
    print(f"[+] Created: {dst}")


# =========================
# Dispatcher
# =========================
# Chỉ hỗ trợ đúng 7 luồng sau, mọi cặp khác đều bị từ chối
_CONVERTERS = {
    ("ppt",  "pdf"):  ppt_to_pdf,   # ppt  -> pdf
    ("pptx", "pdf"):  ppt_to_pdf,   # pptx -> pdf
    ("doc",  "pdf"):  doc_to_pdf,   # doc  -> pdf
    ("txt",  "md"):   txt_to_md,    # txt  -> md
    ("pdf",  "ppt"):  pdf_to_ppt,   # pdf  -> ppt
    ("pdf",  "pptx"): pdf_to_ppt,   # pdf  -> pptx
    ("pdf",  "docx"): pdf_to_docx,  # pdf  -> docx
    ("md",   "pdf"):  md_to_pdf,    # md   -> pdf
    ("txt",  "pdf"):  txt_to_pdf,   # txt  -> pdf
}


def convert(src: Path, target_ext: str) -> None:
    s = src.suffix.lstrip(".").lower()
    t = normalize_ext(target_ext)

    fn = _CONVERTERS.get((s, t))
    if fn is None:
        print(f"[-] Không hỗ trợ: {s} -> {t}")
        return

    try:
        fn(src)
    except subprocess.CalledProcessError as e:
        print(f"[-] Lỗi khi chạy lệnh ngoài:\n{e.stderr}")
    except Exception as e:
        print(f"[-] Lỗi: {src.name} → {e}")


# =========================
# Main
# =========================
def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Chuyển đổi định dạng file. Các luồng được hỗ trợ:\n"
            "  ppt/pptx -> pdf | doc -> pdf | txt -> md | txt -> pdf\n"
            "  pdf -> ppt/pptx | pdf -> docx | md -> pdf"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("-f", "--files", nargs="+", required=True, help="File nguồn")
    parser.add_argument(
        "-d", "--dest", required=True,
        help="Extension đích: pdf | docx | pptx | md"
    )
    args = parser.parse_args()

    for file in args.files:
        path = Path(file)
        if not path.exists():
            print(f"[-] Không tìm thấy: {path}")
            continue
        convert(path, args.dest)


if __name__ == "__main__":
    main()
