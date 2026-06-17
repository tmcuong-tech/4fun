# 🖥️ System Info Script

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-orange.svg)

**Một công cụ dòng lệnh hiển thị thông tin hệ thống đẹp mắt như fastfetch/neofetch**

[Giới thiệu](#-giới-thiệu) • [Cài đặt](#-cài-đặt) • [Sử dụng](#-sử-dụng) • [Ví dụ](#-ví-dụ) • [Tính năng](#-tính-năng) • [Đóng góp](#-đóng-góp)

</div>

---

## 📖 Giới thiệu

**System Info Script** là một công cụ dòng lệnh mạnh mẽ được viết bằng Python, giúp hiển thị thông tin chi tiết về hệ thống của bạn một cách trực quan và đẹp mắt. Công cụ này được lấy cảm hứng từ `fastfetch` và `neofetch`, cung cấp giao diện tương tự nhưng được viết hoàn toàn bằng Python.

### ✨ Tính năng nổi bật

- 📊 **Hiển thị đầy đủ thông tin**: OS, Kernel, CPU, GPU, RAM, Disk, Network, Battery, v.v.
- 🎨 **Giao diện đẹp mắt**: Logo ASCII với màu sắc, căn chỉnh thông tin rõ ràng
- 🔄 **Real-time monitoring**: Theo dõi thông tin hệ thống cập nhật liên tục
- 📤 **Đa dạng định dạng xuất**: Hỗ trợ JSON, YAML, Text
- 🎯 **Lọc thông tin**: Chỉ hiển thị những thông tin bạn cần
- 🌐 **Đa nền tảng**: Hoạt động trên Windows, Linux, macOS
- 🚀 **Không cần nhiều thư viện**: Chỉ cần `psutil` là đủ

---

## 🚀 Cài đặt

### Yêu cầu hệ thống

- Python 3.7 trở lên
- pip (Python package manager)

### Cách 1: Cài đặt nhanh

```bash
# Clone repository
git clone https://github.com/yourusername/system-info.git
cd system-info

# Cài đặt thư viện
pip install psutil

# Chạy script
python system_info.py
```

### Cách 2: Tải trực tiếp

```bash
# Tải file script
curl -O https://raw.githubusercontent.com/yourusername/system-info/main/system_info.py

# Cài đặt thư viện
pip install psutil

# Chạy script
python system_info.py
```

### Cách 3: Cài đặt qua pip (nếu có)

```bash
pip install system-info
system-info
```

### Cài đặt thêm (Tùy chọn)

```bash
# Để xuất YAML
pip install pyyaml

# Để theo dõi real-time mượt mà hơn
pip install rich  # Sẽ hỗ trợ trong phiên bản tương lai
```

---

## 📚 Sử dụng

### Cú pháp cơ bản

```bash
python system_info.py [options]
```

### Các tùy chọn

| Tùy chọn | Mô tả |
|----------|-------|
| `-h, --help` | Hiển thị hướng dẫn sử dụng |
| `-v, --version` | Hiển thị phiên bản |
| `-c, --color` | Bật/tắt màu sắc (mặc định: bật) |
| `--no-color` | Tắt màu sắc |
| `-j, --json` | Xuất thông tin dạng JSON |
| `-y, --yaml` | Xuất thông tin dạng YAML |
| `-s, --short` | Hiển thị thông tin tóm tắt |
| `-a, --all` | Hiển thị tất cả thông tin chi tiết |
| `-o, --output FILE` | Xuất kết quả ra file |
| `--no-logo` | Không hiển thị logo ASCII |
| `--filter KEY1,KEY2,...` | Chỉ hiển thị các key được chỉ định |
| `--exclude KEY1,KEY2,...` | Ẩn các key được chỉ định |
| `--watch` | Theo dõi và cập nhật real-time |
| `--interval SECONDS` | Thời gian cập nhật khi --watch |

---

## 💡 Ví dụ

### 1️⃣ Hiển thị thông tin cơ bản

```bash
# Hiển thị đầy đủ với logo
python system_info.py

# Hiển thị tóm tắt
python system_info.py -s

# Không hiển thị logo
python system_info.py --no-logo
```

### 2️⃣ Xuất dữ liệu

```bash
# Xuất JSON
python system_info.py -j

# Xuất YAML
python system_info.py -y

# Lưu vào file
python system_info.py -o info.txt
python system_info.py -j -o info.json
python system_info.py -y -o info.yaml
```

### 3️⃣ Lọc thông tin

```bash
# Chỉ hiển thị OS và CPU
python system_info.py --filter OS,CPU

# Ẩn GPU và Disk
python system_info.py --exclude GPU,Disk

# Chỉ hiển thị thông tin cần thiết
python system_info.py --filter OS,CPU,Memory,LocalIP
```

### 4️⃣ Theo dõi real-time

```bash
# Theo dõi mỗi 2 giây
python system_info.py --watch

# Theo dõi mỗi 5 giây
python system_info.py --watch --interval 5

# Theo dõi và lọc thông tin
python system_info.py --watch --filter CPU,Memory,Battery
```

### 5️⃣ Tùy chỉnh hiển thị

```bash
# Tắt màu
python system_info.py --no-color

# Tắt màu và không logo
python system_info.py --no-color --no-logo

# Hiển thị tất cả chi tiết
python system_info.py -a
```

### 6️⃣ Kết hợp nhiều tùy chọn

```bash
# Xuất JSON, lọc và lưu file
python system_info.py -j --filter OS,CPU,Memory -o system.json

# Theo dõi real-time, tắt logo, chỉ hiển thị thông tin cần thiết
python system_info.py --watch --no-logo --filter CPU,Memory,Battery,LocalIP

# Hiển thị ngắn, không màu, xuất file
python system_info.py -s --no-color -o quick_info.txt
```

---

## 📊 Output mẫu

```
         _nnnn_                    cuong@MSI
        dGGGGMMb                   ---------
       @p~qp~~qMb                  OS: Windows 11 Home (Build 26100)
       M|@||@) M|                  Host: MSI
       @,----.JM|                  Kernel: NT 10.0.26100.8655
      JS^\__/  qKL                 Uptime: 3h 29m
     dZP        qKRb               Shell: PowerShell 5.1.22621.1
    dZP          qKKb              Display: 1920x1080 @ 125%
   fZP            SMMb             WM: Desktop Window Manager
   HZM            MMMM             Theme: Dark
   FqM            MMMM             Icons: Default
 __| ".        |\dS"qML            Font: Segoe UI 9
 |    `.       | `' \Zq            Cursor: Default
_)      \.___.,|     .'            Terminal: Windows Terminal
\____   )MMMMMP|   .'              Term Font: Cascadia Mono 11pt
     `-'       `--'                CPU: 13th Gen Intel(R) Core(TM) i7-13620H (10C/16T) @ 2.10/4.90 GHz [12%]
                                   GPU: NVIDIA GeForce RTX 4060 Laptop GPU (8.0 GB)
                                   Memory: 8.45 GiB / 31.78 GiB (27%)
                                   Swap: 0.12 GiB / 2.00 GiB (6%)
                                   Disk (C: [NTFS]): 268.2 / 449.6 GiB (60%)
                                   Disk (D: [NTFS]): 204.3 / 483.4 GiB (42%)
                                   Local IP: 192.168.1.75
                                   Battery: 96% [Charging] — 2h30m left
                                   Locale: vi-VN
```

---

## 🎯 Các key có thể sử dụng

Khi sử dụng `--filter` hoặc `--exclude`, bạn có thể sử dụng các key sau:

| Key | Mô tả |
|-----|-------|
| `OS` | Hệ điều hành |
| `Host` | Tên máy tính |
| `Kernel` | Phiên bản Kernel |
| `Uptime` | Thời gian hoạt động |
| `Shell` | Shell đang sử dụng |
| `Display` | Thông tin màn hình |
| `WM` | Window Manager |
| `Theme` | Theme đang dùng |
| `Icons` | Icon theme |
| `Font` | Font hệ thống |
| `Cursor` | Con trỏ chuột |
| `Terminal` | Terminal đang dùng |
| `Term Font` | Font của terminal |
| `CPU` | Thông tin CPU |
| `GPU` | Thông tin GPU |
| `Memory` | Thông tin RAM |
| `Swap` | Thông tin Swap |
| `Disk` | Thông tin ổ đĩa |
| `Local IP` | Địa chỉ IP local |
| `Battery` | Thông tin pin |
| `Locale` | Ngôn ngữ hệ thống |

---

## 🛠️ Phát triển và đóng góp

### Cấu trúc dự án

```
system-info/
├── system_info.py          # Script chính
├── requirements.txt        # Danh sách thư viện
├── README.md              # Hướng dẫn
├── LICENSE                # Giấy phép
└── examples/              # Thư mục ví dụ
    ├── config.yaml        # File cấu hình mẫu
    └── output_samples/    # Các mẫu output
```

### Đóng góp

Chúng tôi luôn chào đón sự đóng góp từ cộng đồng!

1. **Fork** repository
2. Tạo **branch** mới: `git checkout -b feature/AmazingFeature`
3. **Commit** thay đổi: `git commit -m 'Add some AmazingFeature'`
4. **Push** lên branch: `git push origin feature/AmazingFeature`
5. Tạo **Pull Request**

### Các tính năng đang phát triển

- [ ] Hỗ trợ thêm nhiều logo (Arch, Ubuntu, Fedora, v.v.)
- [ ] Tùy chỉnh màu sắc qua config
- [ ] Export HTML
- [ ] So sánh thông tin với lần chạy trước
- [ ] Giao diện GUI đơn giản
- [ ] Hỗ trợ thêm nhiều hệ điều hành

---

## 📝 Tips và Tricks

### 1️⃣ Tạo alias để sử dụng nhanh

**Linux/macOS** (~/.bashrc hoặc ~/.zshrc):
```bash
alias sysinfo='python3 /path/to/system_info.py'
alias sysinfos='sysinfo -s'
alias sysinfow='sysinfo --watch'
```

**Windows** (PowerShell profile):
```powershell
function sysinfo { python C:\path\to\system_info.py $args }
function sysinfos { sysinfo -s }
function sysinfow { sysinfo --watch }
```

### 2️⃣ Tạo script tự động backup thông tin

```bash
#!/bin/bash
# auto_sysinfo.sh - Tự động lưu thông tin hệ thống mỗi ngày

DATE=$(date +%Y-%m-%d)
python3 /path/to/system_info.py -j -o "logs/sysinfo_$DATE.json"
```

### 3️⃣ Kết hợp với các công cụ khác

```bash
# Lọc và tìm kiếm
python system_info.py --filter CPU,Memory | grep GiB

# Lưu vào database
python system_info.py -j | curl -X POST -H "Content-Type: application/json" -d @- https://api.example.com/sysinfo
```

### 4️⃣ Tạo file cấu hình riêng

Tạo `~/.sysinfo/config.yaml`:

```yaml
display:
  show_logo: true
  use_colors: true
  short_mode: false
  
filters:
  include: ['OS', 'CPU', 'Memory', 'Disk', 'Battery']
  exclude: ['GPU', 'Swap', 'Display']
  
export:
  format: 'json'
  output: '~/sysinfo_output.json'
```

---

## 🔧 Xử lý lỗi thường gặp

### ❌ ModuleNotFoundError: No module named 'psutil'

```bash
pip install psutil
```

### ❌ Permission denied (Linux/macOS)

```bash
chmod +x system_info.py
# Hoặc chạy với sudo
sudo python3 system_info.py
```

### ❌ Không hiển thị màu (Windows)

```bash
# Sử dụng Windows Terminal hoặc PowerShell
# Hoặc tắt màu
python system_info.py --no-color
```

### ❌ Không lấy được thông tin GPU

**Windows**: Chạy với quyền Administrator
**Linux**: Cài `pciutils`: `sudo apt install pciutils`
**macOS**: Cấp quyền cho system_profiler

### ❌ Lỗi encoding (Windows)

```bash
# Chạy với UTF-8
chcp 65001
python system_info.py
```

---

## 📄 Giấy phép

Dự án được phân phối dưới giấy phép MIT. Xem file `LICENSE` để biết thêm chi tiết.

---

## 🙏 Cảm ơn

Cảm ơn các dự án nguồn mở đã truyền cảm hứng:
- [fastfetch](https://github.com/fastfetch-cli/fastfetch)
- [neofetch](https://github.com/dylanaraps/neofetch)
- [psutil](https://github.com/giampaolo/psutil)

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

```bash
# 📊 Hiển thị cơ bản
python system_info.py

# 📋 Hiển thị tóm tắt
python system_info.py -s

# 🎨 Tắt màu
python system_info.py --no-color

# 🚫 Không hiển thị logo
python system_info.py --no-logo

# 📄 Xuất JSON
python system_info.py -j

# 📄 Xuất YAML
python system_info.py -y

# 💾 Lưu ra file
python system_info.py -o info.txt

# 🔍 Lọc thông tin
python system_info.py --filter OS,CPU,Memory

# 🚫 Ẩn thông tin
python system_info.py --exclude GPU,Swap,Disk

# 🔄 Theo dõi real-time
python system_info.py --watch

# ⏱️ Theo dõi mỗi 5 giây
python system_info.py --watch --interval 5

# 🎯 Kết hợp nhiều tùy chọn
python system_info.py -s --no-logo --filter OS,CPU,Memory -o quick.txt

# 🆘 Xem hướng dẫn
python system_info.py --help
```