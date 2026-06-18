# 📁 File Converter

**Công cụ chuyển đổi định dạng tài liệu đa năng viết bằng Python, sử dụng LibreOffice, ReportLab và pdf2docx**

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.10+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![Version](https://img.shields.io/badge/version-1.0.0-orange.svg)

**Chuyển đổi file nhanh chóng, dễ dàng và hiệu quả**

</div>

---

## 📖 Giới thiệu

**File Converter** là công cụ dòng lệnh mạnh mẽ giúp chuyển đổi giữa các định dạng tài liệu phổ biến. Công cụ hỗ trợ nhiều luồng chuyển đổi khác nhau, từ văn bản, bảng tính, đến tài liệu PDF.

### ✨ Tính năng nổi bật

- 🔄 **Chuyển đổi đa định dạng**: PPT, PPTX, DOC, PDF, TXT, MD
- 🚀 **Xử lý nhanh**: Sử dụng LibreOffice headless mode
- 📝 **Hỗ trợ Markdown**: Chuyển MD sang PDF với định dạng đẹp
- 🎯 **Tự động đặt tên**: Tránh ghi đè file
- 📂 **Xử lý hàng loạt**: Chuyển đổi nhiều file cùng lúc
- 🛡️ **Xử lý lỗi tốt**: Thông báo lỗi chi tiết

---

## 📋 Định dạng hỗ trợ

| Nguồn | Đích | Công cụ | Trạng thái |
|-------|------|---------|------------|
| PPT / PPTX | PDF | LibreOffice | ✅ Hoạt động |
| DOC | PDF | LibreOffice | ✅ Hoạt động |
| PDF | PPTX | LibreOffice | ✅ Hoạt động |
| PDF | DOCX | pdf2docx | ✅ Hoạt động |
| MD | PDF | ReportLab | ✅ Hoạt động |
| TXT | PDF | ReportLab | ✅ Hoạt động |
| TXT | MD | Built-in | ✅ Hoạt động |

---

## 🖥️ Yêu cầu hệ thống

### Hệ điều hành
- Windows 10/11 (khuyến nghị)
- Linux (Ubuntu, Debian, Fedora)
- macOS

### Phần mềm cần thiết
- **Python 3.10+**
- **LibreOffice** - Cho chuyển đổi DOC/PPT ↔ PDF
- **Font Fira Code** - Cho render PDF từ MD và TXT

---

## 🚀 Cài đặt nhanh

### 1️⃣ Kiểm tra Python

```bash
python --version
# Yêu cầu: Python 3.10.0+
```

### 2️⃣ Clone repository

```bash
git clone https://github.com/yourusername/file-converter.git
cd file-converter
```

### 3️⃣ Tạo môi trường ảo (khuyến nghị)

**Windows:**
```powershell
python -m venv .venv
.venv\Scripts\activate
```

**Linux/macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4️⃣ Cài đặt dependencies

```bash
# Cài đặt tất cả dependencies
pip install -r requirements.txt

# Hoặc cài thủ công
pip install pdf2docx reportlab
```

### 5️⃣ Cài đặt LibreOffice

**Windows:**
```powershell
winget install TheDocumentFoundation.LibreOffice
```

**Linux:**
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install libreoffice

# Fedora
sudo dnf install libreoffice
```

**macOS:**
```bash
brew install libreoffice
```

### 6️⃣ Cài đặt font Fira Code

**Windows:**
```powershell
winget install tonsky.FiraCode
```

**Linux:**
```bash
# Ubuntu/Debian
sudo apt install fonts-firacode

# Manual
wget https://github.com/tonsky/FiraCode/releases/download/6.2/Fira_Code_v6.2.zip
unzip Fira_Code_v6.2.zip -d ~/.fonts
fc-cache -fv
```

**macOS:**
```bash
brew install font-firacode-nerd-font
```

### 7️⃣ Kiểm tra cài đặt

```bash
# Kiểm tra Python
python --version

# Kiểm tra LibreOffice
soffice --version

# Kiểm tra font
fc-list | grep -i "Fira Code"  # Linux/macOS
# Trên Windows: kiểm tra trong Control Panel → Fonts
```

---

## 📚 Cách sử dụng

### Cú pháp cơ bản

```bash
python converter.py -f <file> -d <định_dạng_đích>
```

### Các tham số

| Tham số | Mô tả | Bắt buộc |
|---------|-------|----------|
| `-f, --files` | Danh sách file cần chuyển đổi | ✅ Có |
| `-d, --dest` | Định dạng đích (pdf, docx, pptx, md) | ✅ Có |
| `-h, --help` | Hiển thị hướng dẫn | ❌ Không |

---

## 💡 Ví dụ

### 1️⃣ Chuyển đổi cơ bản

```bash
# TXT → PDF
python converter.py -f document.txt -d pdf

# MD → PDF
python converter.py -f readme.md -d pdf

# PDF → DOCX
python converter.py -f document.pdf -d docx

# PPT → PDF
python converter.py -f presentation.ppt -d pdf

# DOC → PDF
python converter.py -f report.doc -d pdf

# TXT → MD
python converter.py -f note.txt -d md
```

### 2️⃣ Chuyển đổi hàng loạt

```bash
# Chuyển nhiều file sang PDF
python converter.py -f file1.txt file2.md file3.doc -d pdf

# Chuyển nhiều PDF sang DOCX
python converter.py -f doc1.pdf doc2.pdf doc3.pdf -d docx

# Chuyển nhiều PPT sang PDF
python converter.py -f slide1.ppt slide2.pptx slide3.ppt -d pdf
```

### 3️⃣ Xem hướng dẫn

```bash
python converter.py -h
python converter.py --help
```

---

## 📂 Cấu trúc thư mục

```
file-converter/
├── converter.py              # Script chính
├── install_librarys.py       # Script cài đặt dependencies
├── requirements.txt          # Danh sách dependencies
├── README.md                # Hướng dẫn
├── .gitignore               # Git ignore
├── documents/               # Thư mục chứa file mẫu
│   ├── report.doc
│   ├── slide.pptx
│   ├── note.txt
│   └── readme.md
└── output/                  # Thư mục output (tự tạo)
    ├── report.pdf
    ├── slide.pdf
    └── ...
```

---

## 🔧 Xử lý lỗi thường gặp

### ❌ ModuleNotFoundError

```bash
# Cài đặt thư viện bị thiếu
pip install pdf2docx reportlab

# Hoặc cài tất cả
pip install -r requirements.txt
```

### ❌ LibreOffice not found

**Windows:**
```powershell
# Thêm vào PATH
# Control Panel → System → Advanced System Settings → Environment Variables
# Thêm: C:\Program Files\LibreOffice\program
# Mở terminal mới
```

**Linux:**
```bash
# Kiểm tra PATH
which soffice

# Cài đặt nếu chưa có
sudo apt install libreoffice
```

**macOS:**
```bash
# Kiểm tra
which soffice

# Cài đặt
brew install libreoffice
```

### ❌ Font Fira Code not found

```bash
# Windows
winget install tonsky.FiraCode

# Linux
sudo apt install fonts-firacode

# macOS
brew install font-firacode-nerd-font
```

### ❌ Không hỗ trợ định dạng

```bash
# Kiểm tra bảng hỗ trợ ở trên
# Các luồng hỗ trợ:
# ppt/pptx -> pdf
# doc -> pdf
# txt -> md
# pdf -> ppt/pptx
# pdf -> docx
# md -> pdf
# txt -> pdf
```

---

## 🛠️ Script cài đặt tự động

Chạy script cài đặt tự động:

```bash
# Cài đặt tất cả dependencies
python install_librarys.py --install

# Hoặc
python install_librarys.py -i
```

Script sẽ:
1. Kiểm tra phiên bản Python
2. Nâng cấp pip
3. Cài đặt pdf2docx và reportlab
4. Kiểm tra LibreOffice
5. Kiểm tra font Fira Code
6. Xác minh cài đặt

---

## 📊 Output mẫu

### Chuyển đổi thành công

```bash
$ python converter.py -f document.txt -d pdf

📁 Chuyển đổi 1 file sang .pdf...
==================================================
✅ Created: document.pdf
   Original: 1.2 KB
   Output: 45.3 KB
==================================================
✅ Hoàn tất!
```

### Xử lý nhiều file

```bash
$ python converter.py -f file1.txt file2.md file3.doc -d pdf

📁 Chuyển đổi 3 file sang .pdf...
==================================================
✅ Created: file1.pdf
✅ Created: file2.pdf
✅ DOC->PDF: file3.pdf
==================================================
✅ Hoàn tất!
```

### Lỗi không hỗ trợ

```bash
$ python converter.py -f image.png -d pdf

📁 Chuyển đổi 1 file sang .pdf...
==================================================
⚠️  Không hỗ trợ: png -> pdf
   Các luồng hỗ trợ: ppt->pdf, doc->pdf, txt->md, pdf->ppt, pdf->docx, md->pdf, txt->pdf
==================================================
✅ Hoàn tất!
```

---

## 📝 Quản lý thư viện

### Cập nhật

```bash
# Cập nhật tất cả
pip install --upgrade pdf2docx reportlab

# Cập nhật từ requirements
pip install --upgrade -r requirements.txt
```

### Gỡ cài đặt

```bash
# Gỡ từng thư viện
pip uninstall pdf2docx reportlab

# Gỡ tất cả
pip uninstall -r requirements.txt -y
```

### Kiểm tra phiên bản

```bash
# Kiểm tra version
pip show pdf2docx
pip show reportlab

# Kiểm tra tất cả
pip list
```

---

## 🎯 Tips và Tricks

### 1️⃣ Tạo alias (Windows PowerShell)

```powershell
# Thêm vào profile
function convert-doc {
    python C:\path\to\converter.py $args
}
```

### 2️⃣ Tạo alias (Linux/macOS)

```bash
# Thêm vào ~/.bashrc hoặc ~/.zshrc
alias convert='python3 /path/to/converter.py'

# Sử dụng
convert -f document.txt -d pdf
```

### 3️⃣ Xử lý file trong thư mục con

```bash
# Chuyển đổi tất cả file .txt trong thư mục
for file in *.txt; do
    python converter.py -f "$file" -d pdf
done
```

### 4️⃣ Tạo script batch (Windows)

```batch
@echo off
REM convert_all.bat
for %%f in (*.txt *.md) do (
    python converter.py -f "%%f" -d pdf
)
echo Done!
```

---

## 📄 Giấy phép

Dự án được phân phối dưới giấy phép MIT. Xem file `LICENSE` để biết thêm chi tiết.

---

## 📞 Liên hệ

- **Tác giả**: Tran Minh Cuong
- **Email**: cuong20022006@gmail.com
- **GitHub**: [github.com/TranMinhCuong-Tech](https://github.com/TranMinhCuong-Tech)

---

<div align="center">
  <sub>Built with ❤️ by Tran Minh Cuong</sub>
</div>

---

## 📌 Cheat Sheet nhanh

### Các lệnh thường dùng

```bash
# 📄 TXT → PDF
python converter.py -f document.txt -d pdf

# 📝 MD → PDF
python converter.py -f readme.md -d pdf

# 📄 PDF → DOCX
python converter.py -f document.pdf -d docx

# 📊 PPT → PDF
python converter.py -f slide.ppt -d pdf

# 📄 DOC → PDF
python converter.py -f report.doc -d pdf

# 📝 TXT → MD
python converter.py -f note.txt -d md

# 📚 Chuyển nhiều file
python converter.py -f file1.txt file2.md -d pdf

# 🆘 Xem hướng dẫn
python converter.py -h

# 🔧 Cài đặt dependencies
python install_librarys.py -i
```