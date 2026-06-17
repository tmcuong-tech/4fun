# 📊 Simple Log Viewer

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-orange.svg)

**Một công cụ xem và phân tích log file đơn giản nhưng mạnh mẽ**

[Giới thiệu](#-giới-thiệu) • [Cài đặt](#-cài-đặt) • [Sử dụng](#-sử-dụng) • [Ví dụ](#-ví-dụ) • [Tính năng](#-tính-năng)

</div>

---

## 📖 Giới thiệu

**Simple Log Viewer** là một công cụ dòng lệnh mạnh mẽ được viết bằng Python, giúp bạn xem, lọc và phân tích log file một cách dễ dàng và trực quan. Công cụ này hỗ trợ nhiều định dạng log khác nhau và cung cấp các tính năng phân tích hữu ích.

### ✨ Tính năng nổi bật

- 📖 **Xem log**: Hiển thị log với màu sắc, định dạng đẹp mắt
- 🔍 **Lọc log**: Lọc theo level (ERROR, WARNING, INFO, DEBUG), pattern, ngày, giờ
- 🔄 **Real-time**: Theo dõi log tự động như `tail -f`
- 📊 **Thống kê**: Phân tích log theo level, thời gian, tần suất
- 🏆 **Top log**: Hiển thị các dòng log xuất hiện nhiều nhất
- 📤 **Export**: Xuất log ra nhiều định dạng (JSON, CSV, HTML, Text)
- 🎨 **Màu sắc**: Hiển thị log với màu sắc trực quan, dễ phân biệt
- 🚀 **Hiệu suất**: Xử lý nhanh với file log lớn

---

## 🚀 Cài đặt

### Yêu cầu hệ thống

- Python 3.7 trở lên
- Không cần thư viện bên ngoài

### Cách 1: Tải trực tiếp

```bash
# Tải script
curl -O https://raw.githubusercontent.com/yourusername/log-viewer/main/log_viewer.py

# Hoặc tạo file mới và copy code vào
```

### Cách 2: Clone repository

```bash
git clone https://github.com/yourusername/log-viewer.git
cd log-viewer
```

### Cách 3: Cài đặt qua pip (nếu có)

```bash
pip install simple-log-viewer
```

### Cấp quyền thực thi (Linux/macOS)

```bash
chmod +x log_viewer.py
```

---

## 📚 Sử dụng

### Cú pháp cơ bản

```bash
python log_viewer.py [options] [log_file]
```

### Các tùy chọn

#### Hiển thị

| Tùy chọn | Mô tả |
|----------|-------|
| `-n, --lines N` | Số dòng hiển thị (mặc định: 50) |
| `-f, --follow` | Theo dõi log real-time (tail -f) |
| `-t, --tail` | Hiển thị từ cuối file |
| `--no-color` | Tắt màu sắc |

#### Lọc

| Tùy chọn | Mô tả |
|----------|-------|
| `--filter PATTERN` | Lọc log theo pattern |
| `--exclude PATTERN` | Loại bỏ log theo pattern |
| `--level LEVEL` | Lọc theo level (INFO, WARNING, ERROR, DEBUG) |
| `--date DATE` | Lọc theo ngày (YYYY-MM-DD) |
| `--time START-END` | Lọc theo khoảng thời gian (HH:MM-HH:MM) |
| `--regex` | Sử dụng regex để lọc |
| `--errors` | Chỉ hiển thị lỗi |
| `--warnings` | Chỉ hiển thị cảnh báo |

#### Phân tích

| Tùy chọn | Mô tả |
|----------|-------|
| `--stats` | Hiển thị thống kê log |
| `--top N` | Hiển thị N dòng log phổ biến nhất |

#### Xuất

| Tùy chọn | Mô tả |
|----------|-------|
| `-o, --output FILE` | Xuất kết quả ra file |
| `--json` | Xuất ra JSON |
| `--csv` | Xuất ra CSV |
| `--html` | Xuất ra HTML |

#### Theo dõi

| Tùy chọn | Mô tả |
|----------|-------|
| `--watch` | Theo dõi và cập nhật liên tục |
| `--interval SECONDS` | Thời gian cập nhật (mặc định: 2) |

---

## 💡 Ví dụ

### 1️⃣ Xem log cơ bản

```bash
# Xem toàn bộ log
python log_viewer.py app.log

# Xem 100 dòng cuối
python log_viewer.py app.log -n 100

# Xem từ cuối file
python log_viewer.py app.log -t -n 50

# Xem log không màu
python log_viewer.py app.log --no-color
```

### 2️⃣ Lọc log

```bash
# Lọc theo level ERROR
python log_viewer.py app.log --level ERROR

# Lọc theo pattern
python log_viewer.py app.log --filter "database connection"

# Lọc theo pattern và loại bỏ pattern khác
python log_viewer.py app.log --filter "error" --exclude "timeout"

# Lọc theo ngày
python log_viewer.py app.log --date 2024-01-15

# Lọc theo khoảng thời gian
python log_viewer.py app.log --time "10:00-14:00"

# Sử dụng regex để lọc
python log_viewer.py app.log --filter "error.*timeout" --regex

# Chỉ hiển thị lỗi
python log_viewer.py app.log --errors

# Chỉ hiển thị cảnh báo
python log_viewer.py app.log --warnings
```

### 3️⃣ Theo dõi real-time

```bash
# Theo dõi log (tail -f)
python log_viewer.py app.log -f

# Theo dõi và lọc theo level
python log_viewer.py app.log -f --level ERROR

# Theo dõi và lọc theo pattern
python log_viewer.py app.log -f --filter "error"

# Theo dõi với interval 5 giây
python log_viewer.py app.log --watch --interval 5
```

### 4️⃣ Phân tích log

```bash
# Hiển thị thống kê chi tiết
python log_viewer.py app.log --stats

# Hiển thị top 10 log phổ biến nhất
python log_viewer.py app.log --top 10

# Hiển thị top 20 log phổ biến nhất
python log_viewer.py app.log --top 20

# Kết hợp thống kê và top
python log_viewer.py app.log --stats --top 10
```

### 5️⃣ Xuất log

```bash
# Xuất JSON
python log_viewer.py app.log --json -o logs.json

# Xuất CSV
python log_viewer.py app.log --csv -o logs.csv

# Xuất HTML
python log_viewer.py app.log --html -o logs.html

# Xuất text
python log_viewer.py app.log -o logs.txt

# Xuất 100 dòng cuối ra JSON
python log_viewer.py app.log -t -n 100 --json -o last_100.json
```

### 6️⃣ Kết hợp nhiều tùy chọn

```bash
# Lọc lỗi trong khoảng thời gian và xuất JSON
python log_viewer.py app.log --level ERROR --time "10:00-14:00" --json -o errors.json

# Theo dõi real-time và lọc pattern
python log_viewer.py app.log -f --filter "database" --level ERROR

# Thống kê và top log của ngày hôm nay
python log_viewer.py app.log --date 2024-01-15 --stats --top 10

# Lọc pattern, loại bỏ pattern khác và xuất CSV
python log_viewer.py app.log --filter "error" --exclude "timeout" --csv -o filtered.csv
```

---

## 📊 Output mẫu

### Output hiển thị log

```
================================================================================
 LOG (45 dòng)
================================================================================

2024-01-15 10:30:45 [ERROR] Database connection failed: timeout
2024-01-15 10:30:46 [WARNING] Connection retry in 5 seconds
2024-01-15 10:30:47 [INFO] Retry attempt 1/3
2024-01-15 10:30:48 [DEBUG] Connection parameters: host=localhost, port=5432
2024-01-15 10:30:50 [ERROR] Database connection failed: authentication failed
2024-01-15 10:30:51 [ERROR] Service unavailable

================================================================================
```

### Output thống kê

```
================================================================================
 THỐNG KÊ LOG
================================================================================
Total Lines: 1523

Levels:
  ERROR      45   ██████████████████████████████
  WARNING   123   ████████████████████████████████████████
  INFO      890   ████████████████████████████████████████████████████████████████████████████████
  DEBUG     465   ████████████████████████████████████████████

By Date:
  2024-01-15    523   █████████████████████████████████████████████████████████████████████████
  2024-01-16    478   ███████████████████████████████████████████████████████████████████████
  2024-01-17    522   █████████████████████████████████████████████████████████████████████████

By Hour:
  08:00      45   ██████████████████████████████
  09:00     123   ████████████████████████████████████████
  10:00     234   ████████████████████████████████████████████████████████████████████████████
  11:00     189   ██████████████████████████████████████████████████████████████████
  14:00      67   ████████████████████████████████████████
  15:00      89   ██████████████████████████████████████████████████████

================================================================================
```

### Output top log

```
================================================================================
 TOP 10 LOG PHỔ BIẾN NHẤT
================================================================================
  1.    45 lần - Database connection failed: timeout
  2.    34 lần - Cache miss for key: user_123
  3.    28 lần - Request processed in 123ms
  4.    23 lần - User authentication successful
  5.    18 lần - API rate limit exceeded
  6.    15 lần - Memory usage at 85%
  7.    12 lần - Background job completed
  8.    10 lần - Database query slow > 1s
  9.     8 lần - Session expired for user
 10.     7 lần - File not found: config.yaml

================================================================================
```

---

## 📂 Cấu trúc dự án

```
log-viewer/
├── log_viewer.py          # Script chính
├── README.md             # Hướng dẫn
├── LICENSE               # Giấy phép
└── examples/             # Thư mục ví dụ
    ├── app.log           # File log mẫu
    └── output/           # Output mẫu
        ├── logs.json
        ├── logs.csv
        └── logs.html
```

---

## 🔧 Phát triển và đóng góp

### Đóng góp

Chúng tôi luôn chào đón sự đóng góp từ cộng đồng!

1. **Fork** repository
2. Tạo **branch** mới: `git checkout -b feature/AmazingFeature`
3. **Commit** thay đổi: `git commit -m 'Add some AmazingFeature'`
4. **Push** lên branch: `git push origin feature/AmazingFeature`
5. Tạo **Pull Request**

### Các tính năng đang phát triển

- [ ] Hỗ trợ nhiều định dạng log hơn (Apache, Nginx, JSON)
- [ ] Giao diện web
- [ ] Tìm kiếm nâng cao
- [ ] Auto-detect log format
- [ ] Gửi thông báo cho log quan trọng
- [ ] Dashboard thống kê real-time

---

## 📝 Tips và Tricks

### 1️⃣ Tạo alias để sử dụng nhanh

**Linux/macOS** (~/.bashrc hoặc ~/.zshrc):
```bash
alias lv='python3 /path/to/log_viewer.py'
alias lvf='lv -f'  # Follow mode
alias lve='lv --level ERROR'  # Chỉ xem lỗi
```

**Windows** (PowerShell profile):
```powershell
function lv { python C:\path\to\log_viewer.py $args }
function lvf { lv -f }
function lve { lv --level ERROR }
```

### 2️⃣ Kết hợp với các công cụ khác

```bash
# Tìm kiếm pattern trong log
python log_viewer.py app.log --filter "error" | grep -v "timeout"

# Lưu log lỗi vào file
python log_viewer.py app.log --level ERROR -o errors.txt

# Theo dõi nhiều file log
tail -f /var/log/*.log | python log_viewer.py -f
```

### 3️⃣ Script tự động phân tích log

```bash
#!/bin/bash
# analyze_logs.sh - Tự động phân tích log hàng ngày

DATE=$(date +%Y-%m-%d)
LOG_DIR="/var/log/myapp"

echo "=== Log Analysis for $DATE ==="
python3 /path/to/log_viewer.py $LOG_DIR/app.log --date $DATE --stats
python3 /path/to/log_viewer.py $LOG_DIR/app.log --date $DATE --errors
python3 /path/to/log_viewer.py $LOG_DIR/app.log --date $DATE --top 10
```

### 4️⃣ Theo dõi log của ứng dụng cụ thể

```bash
# Theo dõi log của ứng dụng Python
python log_viewer.py /var/log/myapp/error.log -f --filter "ERROR"

# Theo dõi log của web server
python log_viewer.py /var/log/nginx/access.log -f --filter "404"
```

---

## 🐛 Xử lý lỗi thường gặp

### ❌ Lỗi: Permission denied

**Linux/macOS:**
```bash
chmod +x log_viewer.py
# Hoặc chạy với sudo
sudo python3 log_viewer.py /var/log/syslog
```

**Windows:** Chạy với quyền Administrator

### ❌ Lỗi: File không tồn tại

```bash
# Kiểm tra đường dẫn file
ls -la /path/to/log/file
```

### ❌ Lỗi: File log quá lớn

```bash
# Sử dụng tail để giới hạn
python log_viewer.py app.log -t -n 100

# Hoặc sử dụng filter
python log_viewer.py app.log --level ERROR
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
  <sub>Built with Tran Minh Cuong</sub>
</div>

---

## 📌 Cheat Sheet nhanh

### Lệnh cơ bản

```bash
# 📖 Xem log
python log_viewer.py app.log

# 📋 Xem 100 dòng cuối
python log_viewer.py app.log -n 100

# 🔄 Theo dõi real-time
python log_viewer.py app.log -f

# 🎨 Tắt màu
python log_viewer.py app.log --no-color
```

### Lọc log

```bash
# 🔍 Lọc theo level
python log_viewer.py app.log --level ERROR

# 🔍 Lọc theo pattern
python log_viewer.py app.log --filter "error"

# 🔍 Loại bỏ pattern
python log_viewer.py app.log --exclude "timeout"

# 🔍 Lọc theo ngày
python log_viewer.py app.log --date 2024-01-15

# 🔍 Lọc theo thời gian
python log_viewer.py app.log --time "10:00-14:00"

# 🔍 Sử dụng regex
python log_viewer.py app.log --filter "error.*timeout" --regex

# 🔍 Chỉ hiển thị lỗi
python log_viewer.py app.log --errors
```

### Phân tích

```bash
# 📊 Thống kê
python log_viewer.py app.log --stats

# 🏆 Top 10 log
python log_viewer.py app.log --top 10
```

### Xuất

```bash
# 📤 Xuất JSON
python log_viewer.py app.log --json -o logs.json

# 📤 Xuất CSV
python log_viewer.py app.log --csv -o logs.csv

# 📤 Xuất HTML
python log_viewer.py app.log --html -o logs.html
```