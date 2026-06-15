# File Converter

Công cụ chuyển đổi định dạng tài liệu viết bằng Python, sử dụng LibreOffice và ReportLab.

---

## Định dạng hỗ trợ

| Nguồn       | Đích   | Công cụ         |
|-------------|--------|-----------------|
| PPT / PPTX  | PDF    | LibreOffice     |
| DOC         | PDF    | LibreOffice     |
| PDF         | PPTX   | LibreOffice     |
| PDF         | DOCX   | pdf2docx        |
| MD          | PDF    | ReportLab       |
| TXT         | PDF    | ReportLab       |
| TXT         | MD     | built-in        |

---

## Yêu cầu hệ thống

- Windows 10/11 (hoặc Linux / macOS)
- Python 3.10+
- LibreOffice — dùng cho PPT/DOC → PDF và PDF → PPTX
- Font **Fira Code** — dùng để render PDF từ MD và TXT

---

## Cài đặt

### 1. Kiểm tra Python

```powershell
python --version
```

Yêu cầu tối thiểu Python 3.10. Ví dụ kết quả: `Python 3.13.7`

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

```powershell
python install_librarys.py --install
```

Hoặc dùng cờ ngắn:

```powershell
python install_librarys.py -i
```

Script tự động thực hiện:

1. Kiểm tra phiên bản Python (yêu cầu ≥ 3.10)
2. Nâng cấp pip lên phiên bản mới nhất
3. Cài `pdf2docx` và `reportlab`
4. Kiểm tra LibreOffice có trong PATH chưa
5. Kiểm tra font Fira Code có trên máy chưa
6. Xác minh import các thư viện vừa cài

> **Ghi chú:** Script chỉ cài thư viện Python tự động. LibreOffice và Fira Code vẫn cần cài thủ công theo hướng dẫn bên dưới.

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

### 5. Cài font Fira Code

```powershell
winget install tonsky.FiraCode
```

Hoặc tải thủ công tại https://github.com/tonsky/FiraCode/releases,
giải nén rồi double-click từng file `.ttf` → **Install**.

Font được dùng để render PDF từ file MD và TXT.

---

### 6. Kiểm tra toàn bộ môi trường

```powershell
python --version
pip --version
soffice --version
python install_librarys.py -i
```

---

## Cấu trúc thư mục

```
project/
├── converter.py
├── install_librarys.py
├── README.md
└── documents/
    ├── report.doc
    ├── slide.pptx
    ├── note.txt
    └── readme.md
```

---

## Cách sử dụng

### Cú pháp chung

```powershell
python converter.py -f <file_đầu_vào> -d <định_dạng_đích>
```

### Ví dụ chuyển đổi

| Lệnh | Mô tả |
|------|-------|
| `python converter.py -f slide.ppt  -d pdf`  | PPT → PDF   |
| `python converter.py -f slide.pptx -d pdf`  | PPTX → PDF  |
| `python converter.py -f report.doc -d pdf`  | DOC → PDF   |
| `python converter.py -f deck.pdf   -d pptx` | PDF → PPTX  |
| `python converter.py -f doc.pdf    -d docx` | PDF → DOCX  |
| `python converter.py -f readme.md  -d pdf`  | MD → PDF    |
| `python converter.py -f note.txt   -d pdf`  | TXT → PDF   |
| `python converter.py -f note.txt   -d md`   | TXT → MD    |

### Chuyển nhiều file cùng lúc

```powershell
python converter.py -f a.pptx b.pptx c.pptx -d pdf
python converter.py -f a.txt  b.txt         -d md
```

---

## Xử lý lỗi thường gặp

| Lỗi | Nguyên nhân | Cách khắc phục |
|-----|-------------|----------------|
| `soffice is not recognized` | LibreOffice chưa có trong PATH | Thêm `C:\Program Files\LibreOffice\program` vào PATH, mở terminal mới |
| `ModuleNotFoundError` | Thư viện Python chưa cài | Chạy `python install_librarys.py -i` |
| `[-] Không hỗ trợ: X -> Y` | Cặp định dạng không được hỗ trợ | Xem bảng định dạng hỗ trợ ở trên |
| Ký tự bị hiển thị thành ô vuông trong PDF | Font Fira Code chưa cài | Chạy `winget install tonsky.FiraCode` |

---

## Quản lý thư viện

```powershell
# Cập nhật
pip install --upgrade pdf2docx reportlab

# Gỡ cài đặt
pip uninstall pdf2docx reportlab
```

---

## Tác giả

Project học tập Python — tự động chuyển đổi định dạng tài liệu bằng Python + LibreOffice + ReportLab.