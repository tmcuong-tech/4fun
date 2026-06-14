# Universal Document Converter

Công cụ chuyển đổi định dạng tài liệu viết bằng Python, sử dụng LibreOffice và Pandoc.

---

## Định dạng hỗ trợ

| Nguồn        | Đích           |
|--------------|----------------|
| PDF          | DOCX, TXT, MD  |
| DOCX         | PDF            |
| PPT / PPTX   | PDF            |
| PDF          | PPT / PPTX     |
| XLSX         | PDF            |
| PDF          | XLSX           |
| TXT          | PDF, MD        |
| MD           | PDF, TXT       |

---

## Yêu cầu hệ thống

- Windows 10/11
- Python 3.10+
- LibreOffice (dùng cho DOCX, PPT, PPTX, XLSX)
- Pandoc (dùng cho MD ↔ PDF)

---

## Cài đặt

### 1. Kiểm tra Python

```powershell
python --version
```

Yêu cầu tối thiểu: Python 3.10. Ví dụ kết quả: `Python 3.13.7`

---

### 2. Tạo môi trường ảo (khuyến nghị)

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Xác nhận môi trường đã kích hoạt:

```powershell
where python
# Kết quả phải là: ...\project\.venv\Scripts\python.exe
```

---

### 3. Cài thư viện tự động

Dùng script `install_librarys.py` để cài toàn bộ thư viện Python cần thiết trong một lệnh:

```powershell
python install_librarys.py --install
```

Hoặc dùng cờ ngắn:

```powershell
python install_librarys.py -i
```

Script sẽ tự động thực hiện các bước sau:

1. Kiểm tra phiên bản Python (yêu cầu ≥ 3.10)
2. Nâng cấp pip lên phiên bản mới nhất
3. Cài `pypdf` và `reportlab`
4. Kiểm tra LibreOffice và Pandoc có trong PATH chưa
5. Xác minh import các thư viện vừa cài

> **Ghi chú:** Script chỉ cài thư viện Python tự động. LibreOffice và Pandoc vẫn cần cài thủ công theo hướng dẫn bên dưới.

---

### 4. Cài LibreOffice

```powershell
winget install TheDocumentFoundation.LibreOffice
```

Sau khi cài, thêm LibreOffice vào PATH:

```
System Properties → Advanced → Environment Variables → Path
```

Thêm đường dẫn:

```
C:\Program Files\LibreOffice\program
```

Mở terminal mới và kiểm tra:

```powershell
soffice --version
```

---

### 5. Cài Pandoc

```powershell
winget install JohnMacFarlane.Pandoc
```

Kiểm tra:

```powershell
pandoc --version
```

---

### 6. Kiểm tra toàn bộ môi trường

```powershell
python --version
pip --version
soffice --version
pandoc --version
```

---

## Cấu trúc thư mục

```
project/
├── convert.py
├── install_librarys.py
├── README.md
└── documents/
    ├── report.docx
    ├── slide.pptx
    ├── data.xlsx
    └── note.md
```

---

## Cách sử dụng

### Cú pháp chung

```powershell
python convert.py -f <file_đầu_vào> -d <định_dạng_đích>
```

### Ví dụ chuyển đổi

| Lệnh | Mô tả |
|------|-------|
| `python convert.py -f report.docx -d pdf` | DOCX → PDF |
| `python convert.py -f report.pdf -d docx` | PDF → DOCX |
| `python convert.py -f slide.ppt -d pdf` | PPT → PDF |
| `python convert.py -f slide.pptx -d pdf` | PPTX → PDF |
| `python convert.py -f data.xlsx -d pdf` | XLSX → PDF |
| `python convert.py -f report.pdf -d txt` | PDF → TXT |
| `python convert.py -f note.txt -d pdf` | TXT → PDF |
| `python convert.py -f note.txt -d md` | TXT → MD |
| `python convert.py -f README.md -d txt` | MD → TXT |
| `python convert.py -f README.md -d pdf` | MD → PDF |
| `python convert.py -f report.pdf -d md` | PDF → MD |

### Chuyển nhiều file cùng lúc

```powershell
python convert.py -f a.docx b.docx c.docx -d pdf
python convert.py -f a.pdf b.pdf c.pdf -d txt
```

---

## Xử lý lỗi thường gặp

| Lỗi | Nguyên nhân | Cách khắc phục |
|-----|-------------|----------------|
| `pandoc is not recognized` | Pandoc chưa cài hoặc chưa có trong PATH | Chạy `winget install JohnMacFarlane.Pandoc`, mở terminal mới |
| `soffice is not recognized` | LibreOffice chưa được thêm vào PATH | Thêm `C:\Program Files\LibreOffice\program` vào PATH, mở terminal mới |
| `ModuleNotFoundError` | Thư viện Python chưa cài | Chạy `python install_librarys.py -i` |

---

## Quản lý thư viện

```powershell
# Cập nhật
pip install --upgrade pypdf reportlab

# Gỡ cài đặt
pip uninstall pypdf reportlab
```

---

## Tác giả

Project học tập Python — tự động chuyển đổi định dạng tài liệu bằng Python + LibreOffice + Pandoc.
