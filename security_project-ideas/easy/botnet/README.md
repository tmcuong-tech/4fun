# 🤖 BotNet Framework

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![Version](https://img.shields.io/badge/version-3.0.0-orange.svg)
![Build](https://img.shields.io/badge/build-passing-brightgreen.svg)

**Một Command & Control (C&C) Framework cho mục đích GIÁO DỤC và NGHIÊN CỨU BẢO MẬT**

[Giới thiệu](#-giới-thiệu) • [Tính năng](#-tính-năng) • [Cài đặt](#-cài-đặt) • [Sử dụng](#-sử-dụng) • [Cấu trúc](#-cấu-trúc-dự-án) • [API](#-api) • [Disclaimer](#-disclaimer)

</div>

---

## 📖 Giới thiệu

**BotNet Framework** là một công cụ nghiên cứu bảo mật mạng tiên tiến, được xây dựng để giúp các chuyên gia bảo mật, sinh viên và nhà nghiên cứu hiểu rõ về:

- 🔍 **Cơ chế hoạt động** của BotNet và Command & Control (C&C)
- 🛡️ **Cách phát hiện và phòng chống** tấn công BotNet
- 📡 **Kỹ thuật giao tiếp** và điều khiển từ xa
- 🔐 **Phương pháp mã hóa** và ẩn danh trong mạng
- 📊 **Phân tích hành vi** và phát hiện bất thường

### ⚠️ TUYÊN BỐ QUAN TRỌNG

> **Công cụ này CHỈ dành cho mục đích GIÁO DỤC và NGHIÊN CỨU**
>
> - ✅ Được phép sử dụng trong môi trường LAB được kiểm soát
> - ✅ Được phép sử dụng khi có GIẤY PHÉP BẰNG VĂN BẢN
> - ❌ **KHÔNG** được phép sử dụng để tấn công trái phép
> - ❌ **KHÔNG** được phép sử dụng với mục đích gây hại
>
> **Sử dụng công cụ này để tấn công mà không có sự cho phép là BẤT HỢP PHÁP!**

---

## ✨ Tính năng

### 🎯 **Command & Control Server**
- 💻 **Web Dashboard**: Giao diện quản lý trực quan
- 🔌 **WebSocket**: Real-time updates
- 📊 **Thống kê**: Theo dõi bot hoạt động
- 📝 **Logging**: Ghi lại mọi hoạt động
- 🔐 **Mã hóa**: AES-256 cho giao tiếp

### 🤖 **Bot Client**
- 🔗 **Đa giao thức**: HTTP, WebSocket
- 🕵️ **Stealth Mode**: Ẩn danh và tránh phát hiện
- 🔄 **Auto-Update**: Cập nhật tự động
- 🎮 **Đa module**: DDoS, Scanner, Keylogger

### 📡 **Modules**
| Module | Mô tả |
|--------|-------|
| **DDoS** | Tấn công từ chối dịch vụ |
| **Scanner** | Quét port và dịch vụ |
| **Keylogger** | Ghi lại phím bấm (Giáo dục) |
| **Stealth** | Ẩn danh và trốn tránh |

---

## 🚀 Cài đặt

### Yêu cầu hệ thống

- Python 3.7 trở lên
- Pip (Python package manager)
- 256MB RAM trở lên
- 100MB dung lượng trống

### Cài đặt nhanh

```bash
# Clone repository
git clone https://github.com/TranMinhCuong-Tech/botnet-framework.git
cd botnet-framework

# Tạo virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate  # Windows

# Cài đặt dependencies
pip install -r requirements.txt

# Chạy server
python server/cnc_server.py
```

### Cài đặt từng phần

```bash
# Core dependencies
pip install Flask Flask-SocketIO eventlet requests pycryptodome

# System utilities
pip install psutil colorama tqdm

# Network
pip install scapy

# Data processing (optional)
pip install pandas openpyxl
```

---

## 📚 Sử dụng

### 1️⃣ **Khởi động C&C Server**

```bash
# Chạy server
python server/cnc_server.py

# Output:
# [*] C&C Server started on 0.0.0.0:4444
# [*] Database initialized
# [*] WebSocket server running
# * Running on http://0.0.0.0:4444
```

### 2️⃣ **Truy cập Dashboard**

Mở trình duyệt và truy cập:
```
http://localhost:4444/dashboard
```

**Thông tin đăng nhập mặc định:**
- Username: `admin`
- Password: `admin123`

### 3️⃣ **Chạy Bot Client**

Mở terminal mới:
```bash
# Kích hoạt môi trường ảo
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate  # Windows

# Chạy bot
python bot/bot_client.py

# Output:
# [+] Bot initialized: a1b2c3d4e5f6
# [+] Hostname: YOUR-PC
# [+] IP: 192.168.1.100
# [+] Connected to C&C server
# [+] Bot is running
```

### 4️⃣ **Gửi lệnh từ Dashboard**

| Hành động | Mô tả |
|-----------|-------|
| **Ping** | Kiểm tra bot còn hoạt động |
| **Info** | Lấy thông tin chi tiết bot |
| **Kill** | Dừng bot |

### 5️⃣ **Gửi lệnh từ API**

```bash
# Gửi lệnh ping
curl -X POST http://localhost:4444/api/commands/send \
  -H "Content-Type: application/json" \
  -d '{"bot_id":"a1b2c3d4e5f6","command":"ping"}'

# Gửi lệnh lấy thông tin
curl -X POST http://localhost:4444/api/commands/send \
  -H "Content-Type: application/json" \
  -d '{"bot_id":"a1b2c3d4e5f6","command":"info"}'

# Gửi lệnh đến tất cả bot
curl -X POST http://localhost:4444/api/commands/send \
  -H "Content-Type: application/json" \
  -d '{"bot_id":"all","command":"ping"}'
```

---

## 📁 Cấu trúc dự án

```
botnet-framework/
├── server/
│   ├── __init__.py
│   ├── cnc_server.py          # C&C Server chính
│   ├── database.py            # Quản lý database
│   ├── handlers.py            # Xử lý lệnh
│   └── config.py              # Cấu hình server
├── bot/
│   ├── __init__.py
│   ├── bot_client.py          # Bot client chính
│   ├── config.py              # Cấu hình bot
│   └── modules/
│       ├── __init__.py
│       ├── ddos.py            # Module DDoS
│       ├── scanner.py         # Module quét port
│       ├── stealth.py         # Module ẩn danh
│       └── keylogger.py       # Module keylogger
├── utils/
│   ├── __init__.py
│   ├── crypto.py              # Mã hóa
│   ├── logger.py              # Logging
│   └── network.py             # Network utilities
├── web/
│   ├── templates/
│   │   ├── index.html         # Trang chủ
│   │   ├── dashboard.html     # Dashboard
│   │   └── login.html         # Login
│   └── static/
│       ├── css/
│       │   └── style.css      # CSS
│       └── js/
│           └── script.js      # JavaScript
├── data/
│   └── botnet.db              # Database (tự tạo)
├── logs/
│   └── server.log             # Log file (tự tạo)
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

## 📡 API Endpoints

### Bot API

| Endpoint | Method | Mô tả |
|----------|--------|-------|
| `/api/register` | POST | Đăng ký bot |
| `/api/heartbeat` | POST | Gửi heartbeat |
| `/api/commands` | GET | Lấy lệnh cho bot |
| `/api/result` | POST | Gửi kết quả lệnh |

### Admin API

| Endpoint | Method | Mô tả |
|----------|--------|-------|
| `/api/bots` | GET | Lấy danh sách bot |
| `/api/bots/<id>` | DELETE | Xóa bot |
| `/api/commands/send` | POST | Gửi lệnh |
| `/api/stats` | GET | Lấy thống kê |
| `/api/logs` | GET | Lấy logs |
| `/api/clear` | POST | Xóa dữ liệu |

---

## 🎯 Các lệnh hỗ trợ

| Lệnh | Mô tả | Params |
|------|-------|--------|
| `ping` | Kiểm tra bot | `{}` |
| `info` | Lấy thông tin bot | `{}` |
| `exec` | Thực thi lệnh shell | `{"cmd": "dir"}` |
| `download` | Tải file | `{"url": "...", "path": "..."}` |
| `ddos` | Tấn công DDoS | `{"target": "...", "port": 80, "duration": 30}` |
| `stop` | Dừng tấn công | `{}` |
| `scan` | Quét port | `{"target": "...", "ports": [80, 443]}` |
| `keylog` | Keylogger | `{"action": "start"}` |
| `update` | Cập nhật bot | `{"url": "..."}` |
| `kill` | Dừng bot | `{}` |
| `sleep` | Cho bot ngủ | `{"duration": 60}` |

---

## 🛠️ Cấu hình

### Server Config (`server/config.py`)

```python
class ServerConfig:
    HOST = "0.0.0.0"
    PORT = 4444
    WEB_PORT = 8080
    
    ADMIN_USERNAME = "admin"
    ADMIN_PASSWORD = "changeme123"
    
    ENCRYPTION_KEY = b"your_32_byte_key_here"
    
    HEARTBEAT_INTERVAL = 60
    MAX_BOTS = 10000
    BOT_TIMEOUT = 300
```

### Bot Config (`bot/config.py`)

```python
class BotConfig:
    SERVER_HOST = "127.0.0.1"
    SERVER_PORT = 4444
    
    STEALTH_MODE = True
    RANDOM_DELAY = True
    
    DDOS_MAX_THREADS = 100
    DDOS_DEFAULT_DURATION = 30
```

---

## 🔧 Xử lý lỗi thường gặp

### ❌ ModuleNotFoundError

```bash
# Cài đặt module bị thiếu
pip install -r requirements.txt

# Hoặc cài riêng
pip install Flask Flask-SocketIO eventlet
```

### ❌ Port already in use

```bash
# Tìm process đang dùng port
# Windows
netstat -ano | findstr :4444
taskkill /PID <PID> /F

# Linux/macOS
sudo lsof -i :4444
kill -9 <PID>
```

### ❌ Connection refused

```bash
# Kiểm tra server đang chạy
curl http://localhost:4444/api/stats

# Kiểm tra firewall
# Windows: Tắt firewall tạm thời
# Linux: sudo ufw allow 4444
```

### ❌ TemplateNotFound

```bash
# Tạo thư mục templates
mkdir -p web/templates
mkdir -p web/static

# Kiểm tra cấu trúc
ls -la web/templates/
```

---

## 📊 Ví dụ Output

### Dashboard Stats

```
📊 BotNet Statistics
Total Bots: 156
Active Bots: 45
Commands Sent: 342
Pending Commands: 12
Uptime: 2h 34m
```

### Bot List

```
ID          Hostname    IP              Status  Last Seen
a1b2c3d4    DESKTOP-1  192.168.1.100   Active  Just now
e5f6g7h8    LAPTOP-2   192.168.1.101   Active  5s ago
i9j0k1l2    SERVER-3   10.0.0.5        Inactive 2m ago
```

---

## 🤝 Đóng góp

Chúng tôi luôn chào đón sự đóng góp từ cộng đồng!

1. **Fork** repository
2. Tạo **branch** mới: `git checkout -b feature/AmazingFeature`
3. **Commit** thay đổi: `git commit -m 'Add some AmazingFeature'`
4. **Push** lên branch: `git push origin feature/AmazingFeature`
5. Tạo **Pull Request**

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
python server/cnc_server.py

# 🤖 Khởi động bot
python bot/bot_client.py

# 📊 Mở dashboard
# http://localhost:4444/dashboard

# 📡 Gửi lệnh ping
curl -X POST http://localhost:4444/api/commands/send \
  -H "Content-Type: application/json" \
  -d '{"bot_id":"all","command":"ping"}'

# 📋 Lấy danh sách bot
curl http://localhost:4444/api/bots

# 📊 Lấy thống kê
curl http://localhost:4444/api/stats

# 🗑️ Xóa dữ liệu
curl -X POST http://localhost:4444/api/clear
```

**🎓 Học tập có trách nhiệm - Bảo mật thông tin là trách nhiệm của mỗi chúng ta!**