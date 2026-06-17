# 👥 User Management Tool

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-2.0.0-orange.svg)

**Một công cụ quản lý người dùng toàn diện, dễ sử dụng với giao diện dòng lệnh**

[Giới thiệu](#-giới-thiệu) • [Cài đặt](#-cài-đặt) • [Sử dụng](#-sử-dụng) • [Ví dụ](#-ví-dụ) • [Tính năng](#-tính-năng) • [API](#-api)

</div>

---

## 📖 Giới thiệu

**User Management Tool** là một công cụ dòng lệnh mạnh mẽ được viết bằng Python, giúp quản lý người dùng, nhóm và phân quyền một cách hiệu quả. Công cụ này cung cấp cả chế độ tương tác và chế độ dòng lệnh, phù hợp cho cả quản trị viên và nhà phát triển.

### ✨ Tính năng nổi bật

- 👤 **Quản lý User**: Thêm, sửa, xóa, tìm kiếm, hiển thị chi tiết
- 🔑 **Quản lý Password**: Đặt lại mật khẩu, mã hóa an toàn
- 👥 **Quản lý Group**: Tạo, xóa nhóm, thêm/xóa thành viên
- 🛡️ **Phân quyền**: Kiểm soát quyền truy cập chi tiết
- 📊 **Import/Export**: Hỗ trợ CSV và JSON
- 📝 **Logging**: Ghi lại mọi hoạt động
- 🎮 **Chế độ tương tác**: Giao diện CLI thân thiện
- 📈 **Thống kê**: Tổng quan hệ thống
- 🔒 **Bảo mật**: Mã hóa mật khẩu, khóa tài khoản

---

## 🚀 Cài đặt

### Yêu cầu hệ thống

- Python 3.7 trở lên
- Không cần thư viện bên ngoài

### Cách 1: Tải trực tiếp

```bash
# Tải script
curl -O https://raw.githubusercontent.com/yourusername/user-manager/main/user_manager.py

# Hoặc tạo file mới và copy code vào
```

### Cách 2: Clone repository

```bash
git clone https://github.com/yourusername/user-manager.git
cd user-manager
```

### Cách 3: Cài đặt qua pip (nếu có)

```bash
pip install user-manager
```

### Cấp quyền thực thi (Linux/macOS)

```bash
chmod +x user_manager.py
```

---

## 📚 Sử dụng

### Chế độ tương tác (Khuyến nghị)

```bash
python user_manager.py
```

Sau khi chạy, bạn sẽ thấy giao diện tương tác:

```
============================================================
 USER MANAGEMENT TOOL v2.0.0
============================================================
💡 Nhập 'help' để xem danh sách lệnh
💡 Nhập 'exit' hoặc 'quit' để thoát
============================================================

usermanager>
```

### Chế độ dòng lệnh

```bash
python user_manager.py [options]
```

### Các tùy chọn dòng lệnh

#### Quản lý User

| Tùy chọn | Mô tả |
|----------|-------|
| `--add USER [FULL_NAME] [EMAIL]` | Thêm user mới |
| `--delete USER` | Xóa user |
| `--modify USER [FULL_NAME] [EMAIL]` | Sửa thông tin user |
| `--list` | Liệt kê tất cả user |
| `--search PATTERN` | Tìm kiếm user |
| `--show USER` | Hiển thị chi tiết user |
| `--reset-password USER` | Đặt lại mật khẩu |
| `--lock USER` | Khóa tài khoản |
| `--unlock USER` | Mở khóa tài khoản |
| `--expire USER DAYS` | Đặt hạn sử dụng |

#### Quản lý Nhóm

| Tùy chọn | Mô tả |
|----------|-------|
| `--group-add GROUP [DESCRIPTION]` | Thêm nhóm mới |
| `--group-delete GROUP` | Xóa nhóm |
| `--group-list` | Liệt kê tất cả nhóm |
| `--group-show GROUP` | Hiển thị chi tiết nhóm |
| `--add-user-to-group USER GROUP` | Thêm user vào nhóm |
| `--remove-user-from-group USER GROUP` | Xóa user khỏi nhóm |

#### Phân quyền

| Tùy chọn | Mô tả |
|----------|-------|
| `--perm-add USER PERM` | Thêm quyền cho user |
| `--perm-remove USER PERM` | Xóa quyền của user |
| `--perm-list USER` | Liệt kê quyền của user |

#### Import/Export

| Tùy chọn | Mô tả |
|----------|-------|
| `--import FILE` | Import user từ file |
| `--export [FILE]` | Export user ra file |

#### Khác

| Tùy chọn | Mô tả |
|----------|-------|
| `--logs [LIMIT]` | Xem log hoạt động |
| `--logs-clear` | Xóa log |
| `--stats` | Hiển thị thống kê |
| `-h, --help` | Hiển thị hướng dẫn |
| `-v, --version` | Hiển thị phiên bản |

---

## 💡 Ví dụ

### 1️⃣ Chế độ tương tác

```bash
python user_manager.py
```

**Các lệnh trong chế độ tương tác:**

```bash
# Thêm user mới
usermanager> add john "John Doe" john@example.com
✅ Đã thêm user thành công!
📝 Username: john
📝 Password: xK9#mP2$nL5@
📝 Groups: user

# Liệt kê user
usermanager> list

================================================================================
 DANH SÁCH NGƯỜI DÙNG (3)
================================================================================
Username        Full Name           Email                     Groups          Status
--------------------------------------------------------------------------------
admin           Administrator       admin@localhost           admin           Active
john            John Doe            john@example.com          user            Active
jane            Jane Smith          jane@example.com          user            Active
================================================================================

# Tìm kiếm user
usermanager> search john

# Hiển thị chi tiết user
usermanager> show john

================================================================================
 THÔNG TIN CHI TIẾT USER
================================================================================
Username: john
Full Name: John Doe
Email: john@example.com
Groups: user
Permissions: user.view
Created: 2024-01-15T10:30:45
Last Login: 2024-01-16T08:20:15
Status: Active
Locked: No
Expire Date: Never
Failed Attempts: 0
================================================================================

# Thêm nhóm mới
usermanager> group-add developers "Development Team"
✅ Đã thêm nhóm 'developers'

# Thêm user vào nhóm
usermanager> group-add-user john developers
✅ Đã thêm user 'john' vào nhóm 'developers'

# Phân quyền cho user
usermanager> perm-add john user.delete
✅ Đã thêm quyền 'user.delete' cho 'john'

# Xem log
usermanager> logs 10

# Xem thống kê
usermanager> stats

================================================================================
 THỐNG KÊ HỆ THỐNG
================================================================================
Total Users: 3
Active Users: 3
Locked Users: 0
Total Groups: 4
Total Logs: 156
================================================================================

# Thoát
usermanager> exit
```

### 2️⃣ Chế độ dòng lệnh

```bash
# Thêm user
python user_manager.py --add john "John Doe" john@example.com

# Liệt kê user
python user_manager.py --list

# Tìm kiếm user
python user_manager.py --search john

# Hiển thị chi tiết user
python user_manager.py --show john

# Đặt lại mật khẩu
python user_manager.py --reset-password john

# Khóa tài khoản
python user_manager.py --lock john

# Mở khóa tài khoản
python user_manager.py --unlock john

# Đặt hạn sử dụng 30 ngày
python user_manager.py --expire john 30

# Thêm nhóm
python user_manager.py --group-add developers "Development Team"

# Thêm user vào nhóm
python user_manager.py --add-user-to-group john developers

# Xóa user khỏi nhóm
python user_manager.py --remove-user-from-group john developers

# Phân quyền
python user_manager.py --perm-add john user.delete
python user_manager.py --perm-remove john user.delete
python user_manager.py --perm-list john

# Export users
python user_manager.py --export users_backup.json

# Import users
python user_manager.py --import users.csv

# Xem log
python user_manager.py --logs 50

# Xem thống kê
python user_manager.py --stats
```

### 3️⃣ Import/Export dữ liệu

**Export CSV:**

```bash
python user_manager.py --export users.csv
```

File CSV mẫu:
```csv
username,full_name,email,groups,permissions
john,"John Doe",john@example.com,"user,developers","user.view,user.delete"
jane,"Jane Smith",jane@example.com,"user,managers","user.view,user.edit"
```

**Import CSV:**

```bash
python user_manager.py --import users.csv
```

**Export JSON:**

```bash
python user_manager.py --export users.json
```

---

## 📂 Cấu trúc dữ liệu

### Thư mục cấu hình

```
~/.usermanager/
├── config.json          # Cấu hình
├── users.json          # Dữ liệu user
├── groups.json         # Dữ liệu nhóm
├── permissions.json    # Dữ liệu phân quyền
└── logs.json           # Log hoạt động
```

### Định dạng dữ liệu User

```json
{
  "username": "john",
  "password_hash": "abc123...:s4lt",
  "full_name": "John Doe",
  "email": "john@example.com",
  "groups": ["user", "developers"],
  "created_at": "2024-01-15T10:30:45",
  "last_login": "2024-01-16T08:20:15",
  "is_active": true,
  "is_locked": false,
  "expire_date": null,
  "failed_attempts": 0,
  "permissions": ["user.view", "user.delete"]
}
```

### Định dạng dữ liệu Group

```json
{
  "name": "developers",
  "description": "Development Team",
  "members": ["john", "jane"],
  "permissions": ["project.view", "project.edit"],
  "created_at": "2024-01-15T10:35:20"
}
```

---

## 🛡️ Bảo mật

### Mã hóa mật khẩu

- Sử dụng SHA-256 với salt
- Mỗi mật khẩu có salt riêng
- Không lưu mật khẩu dạng plain text

### Các biện pháp bảo mật

- 🔐 **Mã hóa mật khẩu**: SHA-256 + Salt
- 🔒 **Khóa tài khoản**: Tạm thời khóa khi nhập sai nhiều lần
- ⏰ **Hạn sử dụng**: Đặt thời gian hết hạn cho tài khoản
- 📝 **Logging**: Ghi lại mọi hoạt động
- 🛡️ **Phân quyền**: Kiểm soát truy cập chi tiết

---

## 🔧 Phát triển và đóng góp

### Cấu trúc dự án

```
user-manager/
├── user_manager.py      # Script chính
├── README.md           # Hướng dẫn
├── LICENSE             # Giấy phép
└── examples/           # Thư mục ví dụ
    ├── users.csv       # File CSV mẫu
    └── users.json      # File JSON mẫu
```

### Đóng góp

Chúng tôi luôn chào đón sự đóng góp từ cộng đồng!

1. **Fork** repository
2. Tạo **branch** mới: `git checkout -b feature/AmazingFeature`
3. **Commit** thay đổi: `git commit -m 'Add some AmazingFeature'`
4. **Push** lên branch: `git push origin feature/AmazingFeature`
5. Tạo **Pull Request**

### Các tính năng đang phát triển

- [ ] Giao diện web
- [ ] Xác thực 2FA
- [ ] Tích hợp LDAP/Active Directory
- [ ] API REST
- [ ] Gửi email thông báo
- [ ] Dashboard đồ họa
- [ ] Backup tự động

---

## 📝 Tips và Tricks

### 1️⃣ Tạo alias để sử dụng nhanh

**Linux/macOS** (~/.bashrc hoặc ~/.zshrc):
```bash
alias um='python3 /path/to/user_manager.py'
alias umi='um -i'  # Chế độ tương tác
```

**Windows** (PowerShell profile):
```powershell
function um { python C:\path\to\user_manager.py $args }
function umi { um -i }
```

### 2️⃣ Backup dữ liệu tự động

```bash
#!/bin/bash
# backup_users.sh - Backup dữ liệu user hàng ngày

DATE=$(date +%Y-%m-%d)
python3 /path/to/user_manager.py --export backups/users_$DATE.json
```

### 3️⃣ Tạo user hàng loạt

Tạo file `users.csv`:
```csv
username,full_name,email,groups
user1,"User One",user1@example.com,"user"
user2,"User Two",user2@example.com,"user,developers"
user3,"User Three",user3@example.com,"managers"
```

Import:
```bash
python user_manager.py --import users.csv
```

### 4️⃣ Kiểm tra user hết hạn

```bash
#!/bin/bash
# check_expired.sh - Kiểm tra user hết hạn

python3 /path/to/user_manager.py --list | grep "Expired"
```

---

## 🐛 Xử lý lỗi thường gặp

### ❌ Lỗi: Permission denied

**Linux/macOS:**
```bash
chmod +x user_manager.py
```

**Windows:** Chạy với quyền Administrator

### ❌ Lỗi: Module not found

Script chỉ sử dụng thư viện chuẩn của Python, không cần cài đặt thêm.

### ❌ Lỗi: File not found

```bash
# Kiểm tra thư mục cấu hình
ls ~/.usermanager/

# Nếu không có, tự động tạo khi chạy lần đầu
```

### ❌ Lỗi: Can't connect to database

Script sử dụng file JSON, không cần database.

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

### Chế độ tương tác

```bash
# Mở chế độ tương tác
python user_manager.py

# Các lệnh thường dùng
add user "Full Name" email    # Thêm user
list                          # Liệt kê user
search pattern               # Tìm kiếm
show user                    # Chi tiết user
delete user                  # Xóa user
resetpw user                 # Đặt lại mật khẩu
lock user                    # Khóa tài khoản
unlock user                  # Mở khóa
group-add name desc          # Thêm nhóm
group-list                   # Liệt kê nhóm
perm-add user perm           # Thêm quyền
perm-list user              # Liệt kê quyền
logs 20                     # Xem log
stats                       # Thống kê
exit                        # Thoát
```

### Chế độ dòng lệnh

```bash
# Thêm user
python user_manager.py --add john "John Doe" john@example.com

# Liệt kê user
python user_manager.py --list

# Tìm kiếm
python user_manager.py --search john

# Hiển thị chi tiết
python user_manager.py --show john

# Thêm nhóm
python user_manager.py --group-add developers "Dev Team"

# Thêm user vào nhóm
python user_manager.py --add-user-to-group john developers

# Export
python user_manager.py --export users.json

# Xem log
python user_manager.py --logs 50

# Thống kê
python user_manager.py --stats
```