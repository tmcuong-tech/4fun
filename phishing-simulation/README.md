# 🎯 Phishing Simulation Tool

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![Version](https://img.shields.io/badge/version-2.0.0-orange.svg)
![Flask](https://img.shields.io/badge/Flask-2.3+-red.svg)

**Một công cụ mô phỏng tấn công Phishing dành cho mục đích GIÁO DỤC và ĐÀO TẠO AN NINH MẠNG**

[Giới thiệu](#-giới-thiệu) • [Cài đặt](#-cài-đặt) • [Sử dụng](#-sử-dụng) • [Tính năng](#-tính-năng) • [Cấu trúc](#-cấu-trúc-dự-án) • [Disclaimer](#-disclaimer)

</div>

---

## 📖 Giới thiệu

**Phishing Simulation Tool** là một công cụ mô phỏng tấn công Phishing được xây dựng cho mục đích **giáo dục và đào tạo an ninh mạng**. Công cụ giúp sinh viên, chuyên gia bảo mật và nhà nghiên cứu hiểu rõ về:

- 🔍 **Cơ chế hoạt động** của các cuộc tấn công Phishing
- 🛡️ **Cách phát hiện và phòng chống** Phishing
- 📊 **Phân tích hành vi** của nạn nhân
- 🎯 **Đánh giá rủi ro** bảo mật trong tổ chức

### ⚠️ TUYÊN BỐ QUAN TRỌNG

> **Công cụ này CHỈ DÀNH CHO MỤC ĐÍCH GIÁO DỤC VÀ NGHIÊN CỨU**
>
> - ✅ Được phép sử dụng trong môi trường LAB được kiểm soát
> - ✅ Được phép sử dụng khi có GIẤY PHÉP BẰNG VĂN BẢN
> - ❌ **KHÔNG** được phép sử dụng để tấn công trái phép
> - ❌ **KHÔNG** được phép sử dụng với mục đích đánh cắp thông tin thực tế
>
> **Sử dụng công cụ này để tấn công mà không có sự cho phép là BẤT HỢP PHÁP và có thể dẫn đến HẬU QUẢ PHÁP LÝ NGHIÊM TRỌNG!**

---

## ✨ Tính năng nổi bật

- 🎨 **Giao diện đẹp mắt**: Form đăng nhập giả mạo được thiết kế chuyên nghiệp
- 🌙 **Dark Mode**: Hỗ trợ chế độ tối/sáng
- 📊 **Dashboard Quản Lý**: Theo dõi và phân tích dữ liệu real-time
- 🔍 **Lọc và Tìm Kiếm**: Dễ dàng tìm kiếm và lọc dữ liệu
- 📥 **Export Dữ Liệu**: Xuất dữ liệu ra CSV
- 📱 **Responsive**: Hoạt động trên mọi thiết bị
- 🔐 **Bảo mật**: Mã hóa và xác thực
- 📝 **Logging**: Ghi lại mọi hoạt động

---

## 🚀 Cài đặt

### Yêu cầu hệ thống

- Python 3.7 trở lên
- Pip (Python package manager)
- 256MB RAM trở lên
- 50MB dung lượng trống

### Cài đặt nhanh

```bash
# Clone repository
git clone https://github.com/TranMinhCuong-Tech/phishing-simulation.git
cd phishing-simulation

# Tạo virtual environment (khuyến nghị)
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate  # Windows

# Cài đặt dependencies
pip install -r requirements.txt

# Chạy server
python app.py
# hoặc
python server.py --start
```

### Cài đặt từng phần

```bash
# Core dependencies
pip install Flask==2.3.3
pip install requests==2.31.0

# Optional: WebSocket cho real-time
pip install flask-socketio eventlet

# Optional: Dashboard nâng cao
pip install pandas openpyxl
```

---

## 📚 Sử dụng

### Khởi động Server

```bash
# Cách 1: Chạy trực tiếp
python app.py

# Cách 2: Sử dụng server manager
python server.py --start

# Cách 3: Với custom host/port
python server.py --start --host 192.168.1.100 --port 8080

# Cách 4: Debug mode
python server.py --start --debug
```

### Truy cập ứng dụng

| URL | Mô tả |
|-----|-------|
| `http://localhost:5000/` | Trang đăng nhập giả mạo |
| `http://localhost:5000/dashboard` | Dashboard quản lý |
| `http://localhost:5000/api/logs` | API lấy logs |
| `http://localhost:5000/api/stats` | API lấy thống kê |

### Thông tin đăng nhập mặc định

| Username | Password | Vai trò |
|----------|----------|---------|
| `admin` | `admin123` | Quản trị viên |

---

## 💡 Ví dụ

### 1️⃣ Chạy server cơ bản

```bash
python app.py

# Output:
#  * Running on http://0.0.0.0:5000
#  * Debug mode: on
```

### 2️⃣ Xem dashboard

1. Mở trình duyệt: `http://localhost:5000/dashboard`
2. Đăng nhập với tài khoản admin
3. Xem thống kê và logs

### 3️⃣ Gửi form đăng nhập

1. Mở trang chủ: `http://localhost:5000/`
2. Nhập thông tin test: `test@example.com` / `password123`
3. Click "Đăng nhập"
4. Kiểm tra dashboard để xem dữ liệu

### 4️⃣ Xuất dữ liệu

1. Truy cập dashboard
2. Click nút "Xuất dữ liệu"
3. File CSV sẽ được tải xuống

---

## 📊 Dashboard

### Thống kê

| Chỉ số | Mô tả |
|--------|-------|
| 📋 Tổng số logs | Tổng số lượt đăng nhập |
| 📅 Hôm nay | Số lượt trong ngày |
| 🌐 IP duy nhất | Số lượng IP khác nhau |
| 📧 Email duy nhất | Số lượng email khác nhau |

### Bảng logs

| Cột | Mô tả |
|-----|-------|
| #ID | ID của log |
| Thời gian | Thời điểm đăng nhập |
| Email | Email nạn nhân |
| Mật khẩu | Mật khẩu nạn nhân |
| IP | Địa chỉ IP |
| User-Agent | Trình duyệt / thiết bị |

---

## 📁 Cấu trúc dự án

```
phishing-simulation/
├── app.py                      # Flask application chính
├── server.py                   # Server manager
├── requirements.txt            # Dependencies
├── README.md                   # Hướng dẫn
├── .gitignore                  # Git ignore
├── LICENSE                     # Giấy phép
├── modules/                    # Modules riêng biệt
│   ├── __init__.py
│   ├── config.py              # Cấu hình
│   ├── logger.py              # Quản lý log
│   └── notifier.py            # Gửi thông báo
├── templates/                  # HTML templates
│   ├── index.html             # Trang đăng nhập
│   ├── dashboard.html         # Dashboard
│   ├── 404.html               # Trang lỗi 404
│   └── 500.html               # Trang lỗi 500
├── static/                     # File tĩnh
│   ├── css/
│   │   └── style.css          # CSS
│   └── js/
│       └── script.js          # JavaScript
└── logs/                       # Thư mục logs (tự tạo)
    └── credentials.txt        # File lưu credentials
```

---

## 🔧 Cấu hình

### File: modules/config.py

```python
class Config:
    # Server
    HOST = "0.0.0.0"
    PORT = 5000
    DEBUG = True
    
    # Security
    ADMIN_TOKEN = "your_token_here"
    SECRET_KEY = "your_secret_key"
    
    # Logging
    LOG_DIR = "logs"
    CREDENTIALS_FILE = "logs/credentials.txt"
    MAX_LOG_ENTRIES = 10000
    
    # URLs
    REDIRECT_URL = "https://www.facebook.com"
    AUTO_OPEN_BROWSER = True
    
    # Notifications
    ENABLE_NOTIFICATIONS = False
    NOTIFICATION_WEBHOOK = ""
    NOTIFICATION_EMAIL = ""
```

---

## 🛠️ API Endpoints

| Endpoint | Method | Mô tả |
|----------|--------|-------|
| `/api/logs` | GET | Lấy danh sách logs |
| `/api/stats` | GET | Lấy thống kê |
| `/api/clear` | POST | Xóa tất cả logs |
| `/login` | POST | Xử lý đăng nhập |

### Ví dụ API

```bash
# Lấy logs
curl http://localhost:5000/api/logs?limit=10

# Lấy stats
curl http://localhost:5000/api/stats

# Xóa logs
curl -X POST http://localhost:5000/api/clear
```

---

## 🐛 Xử lý lỗi

### ❌ ModuleNotFoundError

```bash
# Cài đặt module bị thiếu
pip install -r requirements.txt

# Hoặc cài riêng
pip install Flask requests
```

### ❌ Port đã được sử dụng

```bash
# Đổi port
python server.py --start --port 8080

# Hoặc kill process đang dùng port
# Windows: netstat -ano | findstr :5000
# Linux: sudo lsof -i :5000
```

### ❌ Permission denied

```bash
# Windows: Chạy với quyền Administrator
# Linux/macOS: sudo python app.py
```

### ❌ TemplateNotFound

```bash
# Kiểm tra file templates tồn tại
ls templates/
# Cần có: index.html, dashboard.html, 404.html, 500.html
```

---

## 📊 Ví dụ Output

### Dashboard Stats

```
📋 Tổng số logs: 156
📅 Hôm nay: 23
🌐 IP duy nhất: 45
📧 Email duy nhất: 89
```

### Log Entry

```
#ID: a1b2c3d4
Time: 2024-01-15 10:30:45
Email: user@example.com
Password: 123456
IP: 192.168.1.100
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36
```

---

## 📚 Tài liệu tham khảo

### Học thuật
- [OWASP Phishing](https://owasp.org/www-community/attacks/Phishing)
- [NIST Phishing Guide](https://www.nist.gov/publications/phishing)
- [CISA Phishing Awareness](https://www.cisa.gov/phishing)

### Pháp lý
- [Luật An ninh mạng Việt Nam](https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Luat-an-ninh-mang-2018-351759.aspx)
- [Computer Fraud and Abuse Act](https://www.law.cornell.edu/uscode/text/18/1030)

---

## 🤝 Đóng góp

Chúng tôi luôn chào đón sự đóng góp từ cộng đồng!

1. **Fork** repository
2. Tạo **branch** mới: `git checkout -b feature/AmazingFeature`
3. **Commit** thay đổi: `git commit -m 'Add some AmazingFeature'`
4. **Push** lên branch: `git push origin feature/AmazingFeature`
5. Tạo **Pull Request**

### Các tính năng đang phát triển

- [ ] Email notification
- [ ] Real-time WebSocket
- [ ] Geo-location tracking
- [ ] Advanced analytics
- [ ] Multi-language support
- [ ] Mobile-responsive design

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
  <sub>Built with ❤️ for Educational Purposes</sub>
  <br>
  <sub>⚠️ Knowledge comes with responsibility ⚠️</sub>
</div>

---

## 📌 Cheat Sheet nhanh

### Các lệnh thường dùng

```bash
# 🚀 Khởi động server
python app.py

# 🚀 Khởi động với custom port
python server.py --start --port 8080

# 🚀 Debug mode
python server.py --start --debug

# 📊 Xem thông tin server
python server.py --info

# 🔧 Kiểm tra dependencies
python server.py --check

# 🆘 Xem hướng dẫn
python server.py -h
```

### Truy cập

```bash
# 🌐 Trang chủ
http://localhost:5000/

# 📊 Dashboard
http://localhost:5000/dashboard

# 📡 API logs
http://localhost:5000/api/logs

# 📡 API stats
http://localhost:5000/api/stats
```

### Lưu ý bảo mật

```bash
# ⚠️ Đổi token admin mặc định
ADMIN_TOKEN = "your_strong_token_here"

# ⚠️ Đổi secret key
SECRET_KEY = "your_secret_key_here"

# ⚠️ Tắt debug khi production
DEBUG = False

# ⚠️ Sử dụng HTTPS
# Cấu hình SSL trong server.py
```

**🎓 Học tập có trách nhiệm - Bảo mật thông tin là trách nhiệm của mỗi chúng ta!**