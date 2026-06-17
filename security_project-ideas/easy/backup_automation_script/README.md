# 📦 Backup Automation Script

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![Version](https://img.shields.io/badge/version-2.0.0-orange.svg)

**Một công cụ backup tự động mạnh mẽ và linh hoạt được viết bằng Python**

[Giới thiệu](#-giới-thiệu) • [Cài đặt](#-cài-đặt) • [Cách sử dụng](#-cách-sử-dụng) • [Ví dụ](#-ví-dụ) • [Tính năng](#-tính-năng) • [Đóng góp](#-đóng-góp)

</div>

---

## 📖 Giới thiệu

**Backup Automation Script** là một công cụ dòng lệnh mạnh mẽ được viết bằng Python, giúp bạn tự động hóa quá trình sao lưu file và thư mục. Script hỗ trợ nhiều tính năng nâng cao như backup theo pattern, backup đệ quy, giữ nguyên cấu trúc thư mục, và nhiều tính năng khác.

### ✨ Tính năng nổi bật

- 📁 **Backup linh hoạt**: Backup cả file, thư mục, hoặc nhiều file cùng lúc
- 🎯 **Hỗ trợ pattern**: Sử dụng wildcard để backup các file theo mẫu (`*.txt`, `*.py`, ...)
- 🔄 **Backup đệ quy**: Backup tất cả file trong thư mục con
- 🏗️ **Giữ cấu trúc**: Bảo toàn cấu trúc thư mục gốc khi backup
- 📅 **Tự động đặt tên**: Đặt tên backup theo ngày tháng
- 🗜️ **Nén dữ liệu**: Hỗ trợ nén thư mục thành file ZIP
- 📊 **Lịch sử backup**: Lưu và quản lý lịch sử backup
- 🔍 **Chi tiết**: Chế độ verbose để theo dõi chi tiết
- 🌐 **Đa nền tảng**: Hoạt động trên Windows, Linux, macOS

---

## 🚀 Cài đặt

### Yêu cầu hệ thống
- Python 3.7 trở lên
- Không cần thư viện bên ngoài

### Cách 1: Tải trực tiếp
```bash
# Clone repository
git clone https://github.com/TranMinhCuong-Tech/backup-automation.git
cd backup-automation

# Hoặc tải file backup.py
curl -O https://raw.githubusercontent.com/TranMinhCuong-Tech/backup-automation/main/backup.py
```

### Cách 2: Tạo file mới
Tạo file `backup.py` và copy toàn bộ code vào.

### Cấp quyền thực thi (Linux/macOS)
```bash
chmod +x backup.py
```

---

## 📚 Cách sử dụng

### Cú pháp cơ bản

```bash
python backup.py -f <đường_dẫn> [options]
```

### Các tham số

| Tham số | Mô tả | Bắt buộc |
|---------|-------|----------|
| `-f, --file` | Đường dẫn đến file, thư mục hoặc pattern cần backup | ✅ Có |
| `-d, --date` | Ngày backup (định dạng: DD-MM-YYYY) | ❌ Không |
| `-o, --output` | Thư mục lưu backup | ❌ Không |
| `-c, --compress` | Nén backup thành file ZIP | ❌ Không |
| `-p, --pattern` | Pattern để lọc file (ví dụ: `*.txt`) | ❌ Không |
| `-r, --recursive` | Backup đệ quy vào thư mục con | ❌ Không |
| `-k, --keep` | Giữ nguyên cấu trúc thư mục trong backup | ❌ Không |
| `-v, --verbose` | Hiển thị chi tiết quá trình backup | ❌ Không |
| `-l, --list` | Hiển thị lịch sử backup | ❌ Không |
| `-h, --help` | Hiển thị hướng dẫn sử dụng | ❌ Không |

---

## 💡 Ví dụ

### 1️⃣ Backup cơ bản

**Backup một file:**
```bash
python backup.py -f document.txt
```
📁 Output: `backups/document_15-12-2024_backup.txt`

**Backup một thư mục:**
```bash
python backup.py -f ./project
```
📁 Output: `backups/project_15-12-2024_backup/`

### 2️⃣ Backup với pattern

**Backup tất cả file .txt:**
```bash
python backup.py -f ./documents -p "*.txt"
```
📁 Output: `backups/documents_15-12-2024_backup/`

**Backup tất cả file .py trong thư mục src:**
```bash
python backup.py -f ./src -p "*.py"
```
📁 Output: `backups/src_15-12-2024_backup/`

**Backup với pattern phức tạp:**
```bash
python backup.py -f ./data -p "*.{csv,json,xml}"
```

### 3️⃣ Backup đệ quy

**Backup đệ quy tất cả file .log:**
```bash
python backup.py -f ./logs -p "*.log" -r
```

**Backup đệ quy tất cả file:**
```bash
python backup.py -f ./project -r
```

### 4️⃣ Backup giữ cấu trúc

**Backup giữ nguyên cấu trúc thư mục:**
```bash
python backup.py -f ./project -k
```
📁 Output: `backups/project_15-12-2024_backup/src/file1.py`

**Kết hợp pattern và giữ cấu trúc:**
```bash
python backup.py -f ./src -p "*.py" -r -k
```

### 5️⃣ Backup với ngày chỉ định

```bash
python backup.py -f data.csv -d 20-12-2024
```
📁 Output: `data_20-12-2024_backup.csv`

### 6️⃣ Backup và nén (Compress)

**Nén thư mục thành file ZIP:**
```bash
python backup.py -f ./project -c
```
📁 Output: `project_15-12-2024_backup.zip`

**Nén và hiển thị chi tiết:**
```bash
python backup.py -f ./project -c -v
```

### 7️⃣ Backup vào thư mục tùy chỉnh

```bash
python backup.py -f photo.jpg -o ./my_backups
```
📁 Output: `./my_backups/photo_15-12-2024_backup.jpg`

### 8️⃣ Kết hợp nhiều tùy chọn

```bash
# Backup đệ quy file .py, giữ cấu trúc, nén và verbose
python backup.py -f ./src -p "*.py" -r -k -c -v -d 20-12-2024 -o ./backups
```

### 9️⃣ Xem lịch sử backup

**Xem 10 backup gần nhất:**
```bash
python backup.py -l
```

**Xem 20 backup gần nhất:**
```bash
python backup.py -l 20
```

### 🔟 Xem hướng dẫn

```bash
python backup.py -h
```

---

## 📊 Cấu trúc thư mục backup

### Backup thư mục
```
backups/
└── project_15-12-2024_backup/
    ├── file1.txt
    ├── file2.py
    └── subdir/
        └── file3.log
```

### Backup với pattern
```
backups/
└── documents_15-12-2024_backup/
    ├── doc1.txt
    ├── doc2.txt
    └── doc3.txt
```

### Backup giữ cấu trúc
```
backups/
└── project_15-12-2024_backup/
    ├── src/
    │   ├── main.py
    │   └── utils.py
    ├── tests/
    │   └── test_main.py
    └── README.md
```

---

## 🎯 Tính năng chi tiết

### ✨ Tự động đặt tên
Script tự động tạo tên backup theo format:

**Cho file:**
```
tên_gốc_ngày_tháng_năm_backup.extension
```
Ví dụ: `document_15-12-2024_backup.txt`

**Cho thư mục:**
```
tên_thư_mục_ngày_tháng_năm_backup/
```
Ví dụ: `project_20-12-2024_backup/`

### 🎯 Hỗ trợ Pattern
Sử dụng wildcard để backup các file theo mẫu:
- `*.txt` - Tất cả file .txt
- `*.{py,js}` - Tất cả file .py và .js
- `test_*.py` - Tất cả file bắt đầu bằng "test_" và kết thúc .py
- `*config*` - Tất cả file có chứa "config"

### 🔄 Backup đệ quy
- Tự động tìm và backup file trong tất cả thư mục con
- Hỗ trợ kết hợp với pattern

### 🏗️ Giữ cấu trúc thư mục
- Bảo toàn cấu trúc thư mục gốc khi backup
- Hữu ích cho việc restore sau này

### 📊 Lịch sử backup
- Lưu trong file `backup_history.json`
- Bao gồm: thời gian, kích thước, số lượng file
- Dễ dàng theo dõi và quản lý

### 🔍 Chế độ Verbose
Hiển thị chi tiết quá trình backup:
```
[14:30:15] [INFO] Đang sao chép file: document.txt
[14:30:15] [INFO]   ✅ document.txt (2.45 MB)
[14:30:16] [INFO]   ✅ image.png (5.12 MB)

[14:30:16] [INFO] ✅ Backup thành công!
[14:30:16] [INFO]    Số file: 2
[14:30:16] [INFO]    Tổng dung lượng: 7.57 MB
[14:30:16] [INFO]    Thư mục backup: ./backups/project_15-12-2024_backup
```

### 🗜️ Nén dữ liệu
- Hỗ trợ nén thư mục thành file ZIP
- Giảm dung lượng lưu trữ
- Dễ dàng chia sẻ và di chuyển

---

## 🛠️ Cấu trúc dự án

```
backup-automation/
├── backup.py                 # Script chính
├── backup_history.json       # Lịch sử backup (tự tạo)
├── backups/                  # Thư mục backup mặc định (tự tạo)
│   ├── file_15-12-2024_backup.txt
│   ├── project_20-12-2024_backup.zip
│   └── project_20-12-2024_backup/
│       ├── file1.txt
│       └── file2.py
├── README.md                 # File hướng dẫn
└── LICENSE                   # Giấy phép
```

---

## 🔧 Tùy chỉnh nâng cao

### 1️⃣ Thay đổi thư mục backup mặc định
Sửa dòng code trong `backup()` function:
```python
if output_dir is None:
    output_dir = os.path.join(os.getcwd(), "my_backups")
```

### 2️⃣ Thêm email notification
```python
import smtplib
from email.mime.text import MIMEText

def send_email_notification(backup_info):
    msg = MIMEText(f"Backup completed: {backup_info}")
    msg['Subject'] = 'Backup Notification'
    # ... code gửi email
```

### 3️⃣ Tự động backup với Cron (Linux/macOS)
```bash
# Backup mỗi ngày lúc 2h sáng
0 2 * * * cd /path/to/script && python backup.py -f /path/to/data -p "*.txt" -r -c

# Backup mỗi tuần vào Chủ nhật
0 0 * * 0 python3 /path/to/backup.py -f /home/user/project -c -v
```

### 4️⃣ Tự động backup với Task Scheduler (Windows)
```powershell
# Tạo task
schtasks /create /tn "DailyBackup" /tr "python C:\path\to\backup.py -f C:\data -c" /sc daily /st 02:00
```

### 5️⃣ Backup lên Google Drive
```python
from pydrive.auth import GoogleAuth
from pydrive.drive import GoogleDrive

def upload_to_drive(file_path):
    gauth = GoogleAuth()
    gauth.LocalWebserverAuth()
    drive = GoogleDrive(gauth)
    
    file = drive.CreateFile({'title': os.path.basename(file_path)})
    file.SetContentFile(file_path)
    file.Upload()
```

---

## 📝 Ví dụ nâng cao

### Backup code dự án
```bash
# Backup tất cả file .py, .js, .html trong dự án
python backup.py -f ./project -p "*.{py,js,html}" -r -k -c -v
```

### Backup log files
```bash
# Backup tất cả file .log trong thư mục logs và subdirs
python backup.py -f ./logs -p "*.log" -r -v -d 15-12-2024
```

### Backup documents
```bash
# Backup tất cả file .docx, .pdf, .xlsx
python backup.py -f ./documents -p "*.{docx,pdf,xlsx}" -v
```

### Backup cấu hình
```bash
# Backup các file cấu hình trong project
python backup.py -f ./project -p "*config*.{json,yaml,yml,ini}" -r -k
```

### Backup hàng ngày với rotation
```bash
# backup_daily.sh
#!/bin/bash
DATE=$(date +%d-%m-%Y)
BACKUP_DIR="/backups/daily"

python backup.py -f /home/user/data -p "*.{txt,csv,json}" -r -d $DATE -o $BACKUP_DIR -v

# Xóa backup cũ hơn 30 ngày
find $BACKUP_DIR -type d -name "*_backup" -mtime +30 -exec rm -rf {} \;
```

---

## 🐛 Xử lý lỗi

### Lỗi: "Permission denied"
```bash
# Linux/macOS
sudo python backup.py -f /protected/file

# Windows: Chạy với quyền Administrator
```

### Lỗi: "File not found"
```bash
# Sử dụng đường dẫn tuyệt đối
python backup.py -f "/home/user/documents/file.txt"

# Hoặc đường dẫn tương đối
python backup.py -f ./documents/file.txt
```

### Lỗi: "Invalid date format"
```bash
# Sử dụng đúng định dạng DD-MM-YYYY
python backup.py -f file.txt -d 15-12-2024  # ✅
python backup.py -f file.txt -d 15/12/2024  # ❌
```

### Lỗi: "No files found with pattern"
```bash
# Kiểm tra pattern có đúng không
python backup.py -f ./documents -p "*.txt"  # ✅
python backup.py -f ./documents -p "*.text" # ❌
```

---

## 🤝 Đóng góp

Chúng tôi luôn chào đón sự đóng góp từ cộng đồng!

### Cách đóng góp:

1. **Fork** repository
2. Tạo **branch** mới: `git checkout -b feature/AmazingFeature`
3. **Commit** thay đổi: `git commit -m 'Add some AmazingFeature'`
4. **Push** lên branch: `git push origin feature/AmazingFeature`
5. Tạo **Pull Request**

### Các tính năng đang phát triển

- [ ] Restore từ backup
- [ ] Upload lên cloud (Google Drive, Dropbox, AWS S3)
- [ ] Mã hóa backup
- [ ] Backup incremental (chỉ backup file thay đổi)
- [ ] Giao diện đồ họa (GUI)
- [ ] Email notification
- [ ] Bảo vệ backup bằng password
- [ ] Backup database
- [ ] Compression với nhiều định dạng (tar, gz, 7z)
- [ ] Backup scheduling built-in

---

## 📄 License

Dự án được phân phối dưới giấy phép MIT. Xem file `LICENSE` để biết thêm chi tiết.

---

## 📧 Liên hệ

- **Tác giả**: Tran Minh Cuong
- **Email**: cuong20022006@gmail.com
- **GitHub**: [github.com/TranMinhCuong-Tech](https://github.com/TranMinhCuong-Tech)

---

<div align="center">
  <sub>Built with ❤️ by Tran Minh Cuong</sub>
</div>

---

## 📌 Cheat Sheet nhanh

```bash
# 📁 Backup file
python backup.py -f file.txt

# 📁 Backup thư mục
python backup.py -f ./project

# 🎯 Backup với pattern
python backup.py -f ./documents -p "*.txt"

# 🔄 Backup đệ quy
python backup.py -f ./src -p "*.py" -r

# 🏗️ Backup giữ cấu trúc
python backup.py -f ./project -k

# 🗜️ Backup nén
python backup.py -f ./project -c

# 📅 Backup với ngày chỉ định
python backup.py -f data.csv -d 20-12-2024

# 📂 Backup vào thư mục tùy chỉnh
python backup.py -f photo.jpg -o ./my_backups

# 🔍 Backup với chi tiết
python backup.py -f ./project -c -v

# 📊 Xem lịch sử
python backup.py -l

# 🆘 Xem hướng dẫn
python backup.py -h

# 🚀 Kết hợp nhiều tùy chọn
python backup.py -f ./src -p "*.py" -r -k -c -v -d 20-12-2024 -o ./backups
```