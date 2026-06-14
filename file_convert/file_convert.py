import argparse
import shutil
import subprocess
from pathlib import Path

from pypdf import PdfReader
from reportlab.pdfgen import canvas


# =====================================
# LibreOffice executable
# =====================================
SOFFICE = (
    shutil.which("soffice")
    or shutil.which("libreoffice")
    or r"C:\Program Files\LibreOffice\program\soffice.exe"
)


# =====================================
# Generate unique output filename
# =====================================
def unique_output(path: Path):
    if not path.exists():
        return path

    i = 1

    while True:
        candidate = path.with_name(
            f"{path.stem}_{i}{path.suffix}"
        )

        if not candidate.exists():
            return candidate

        i += 1


# =====================================
# PDF -> TXT
# =====================================
def pdf_to_txt(src: Path):
    dst = unique_output(src.with_suffix(".txt"))

    reader = PdfReader(str(src))

    with open(dst, "w", encoding="utf-8") as f:
        for page in reader.pages:
            text = page.extract_text()

            if text:
                f.write(text)
                f.write("\n")

    print(f"[+] Created: {dst}")


# =====================================
# TXT -> PDF
# =====================================
def txt_to_pdf(src: Path):
    dst = unique_output(src.with_suffix(".pdf"))

    c = canvas.Canvas(str(dst))

    x = 40
    y = 800
    line_height = 18

    with open(
        src,
        "r",
        encoding="utf-8",
        errors="ignore"
    ) as f:

        for line in f:
            line = line.rstrip()

            c.drawString(x, y, line[:120])

            y -= line_height

            if y < 40:
                c.showPage()
                y = 800

    c.save()

    print(f"[+] Created: {dst}")


# =====================================
# TXT -> MD
# =====================================
def txt_to_md(src: Path):
    dst = unique_output(src.with_suffix(".md"))

    with open(src, "r", encoding="utf-8") as f:
        content = f.read()

    with open(dst, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"[+] Created: {dst}")


# =====================================
# MD -> TXT
# =====================================
def md_to_txt(src: Path):
    dst = unique_output(src.with_suffix(".txt"))

    with open(src, "r", encoding="utf-8") as f:
        content = f.read()

    with open(dst, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"[+] Created: {dst}")


# =====================================
# LibreOffice Conversion
# =====================================
def libreoffice_convert(src: Path, target_ext: str):
    if not Path(SOFFICE).exists() and shutil.which("soffice") is None:
        raise FileNotFoundError(
            "LibreOffice (soffice) not found."
        )

    output_dir = src.parent

    subprocess.run(
        [
            SOFFICE,
            "--headless",
            "--convert-to",
            target_ext,
            str(src),
            "--outdir",
            str(output_dir),
        ],
        check=True,
    )

    generated = src.with_suffix(
        "." + target_ext
    )

    if generated.exists():
        final_name = unique_output(generated)

        if generated != final_name:
            generated.rename(final_name)

        print(f"[+] Created: {final_name}")
    else:
        print("[+] Conversion completed")


# =====================================
# Pandoc Conversion
# =====================================
def pandoc_convert(src: Path, target_ext: str):
    if shutil.which("pandoc") is None:
        raise FileNotFoundError(
            "Pandoc not found."
        )

    dst = unique_output(
        src.with_suffix("." + target_ext)
    )

    subprocess.run(
        [
            "pandoc",
            str(src),
            "-o",
            str(dst),
        ],
        check=True,
    )

    print(f"[+] Created: {dst}")


# =====================================
# Convert Dispatcher
# =====================================
def convert_file(src: Path, target_ext: str):
    source_ext = src.suffix.lower().replace(".", "")
    target_ext = target_ext.lower().replace(".", "")

    # PDF <-> TXT
    if source_ext == "pdf" and target_ext == "txt":
        pdf_to_txt(src)

    elif source_ext == "txt" and target_ext == "pdf":
        txt_to_pdf(src)

    # TXT <-> MD
    elif source_ext == "txt" and target_ext == "md":
        txt_to_md(src)

    elif source_ext == "md" and target_ext == "txt":
        md_to_txt(src)

    # MD <-> PDF
    elif source_ext == "md" and target_ext == "pdf":
        pandoc_convert(src, "pdf")

    elif source_ext == "pdf" and target_ext == "md":
        pandoc_convert(src, "md")

    # DOCX <-> PDF
    elif source_ext == "docx" and target_ext == "pdf":
        libreoffice_convert(src, "pdf")

    elif source_ext == "pdf" and target_ext == "docx":
        libreoffice_convert(src, "docx")

    # PPT <-> PDF
    elif source_ext == "ppt" and target_ext == "pdf":
        libreoffice_convert(src, "pdf")

    elif source_ext == "pdf" and target_ext == "ppt":
        libreoffice_convert(src, "ppt")

    # PPTX <-> PDF
    elif source_ext == "pptx" and target_ext == "pdf":
        libreoffice_convert(src, "pdf")

    elif source_ext == "pdf" and target_ext == "pptx":
        libreoffice_convert(src, "pptx")

    # PPT <-> PPTX
    elif source_ext == "ppt" and target_ext == "pptx":
        libreoffice_convert(src, "pptx")

    elif source_ext == "pptx" and target_ext == "ppt":
        libreoffice_convert(src, "ppt")

    # XLSX <-> PDF
    elif source_ext == "xlsx" and target_ext == "pdf":
        libreoffice_convert(src, "pdf")

    elif source_ext == "pdf" and target_ext == "xlsx":
        libreoffice_convert(src, "xlsx")

    else:
        print(
            f"[-] Unsupported conversion: "
            f"{source_ext} -> {target_ext}"
        )


# =====================================
# Main
# =====================================
def main():
    parser = argparse.ArgumentParser(
        description="Universal Document Converter"
    )

    parser.add_argument(
        "-f",
        "--files",
        nargs="+",
        required=True,
        help="Input files"
    )

    parser.add_argument(
        "-d",
        "--destination",
        required=True,
        help="Target extension"
    )

    args = parser.parse_args()

    for file in args.files:
        src = Path(file)

        if not src.exists():
            print(f"[-] File not found: {src}")
            continue

        try:
            convert_file(
                src,
                args.destination
            )

        except Exception as e:
            print(
                f"[-] Error converting "
                f"{src.name}: {e}"
            )


if __name__ == "__main__":
    main()