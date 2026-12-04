# **Chapter 11: Retro Architectures** *(Kiến trúc máy tính cổ điển / Retro)*

### 1. Kỷ nguyên 8-bit & Vi xử lý MOS 6502

- **Kỷ nguyên 8-bit (Đầu thập niên 1980):**
  - Thời kỳ bùng nổ của các dòng máy tính gia đình và máy game như Commodore 64, Apple II, BBC Micro, Atari 2600 và máy NES (Nintendo).
- **Vi xử lý MOS 6502:**
  - Do Chuck Peddle thiết kế năm 1975 với vỏn vẹn 3.000 transistor vẽ thủ công trên các tấm nhựa trong suốt.
  - Sử dụng bus dữ liệu 8-bit và bus địa chỉ 16-bit (quản lý tối đa 64 KiB bộ nhớ).
  - **Thanh ghi người dùng:** Gồm thanh ghi Tích lũy A (*Accumulator*) cùng hai thanh ghi chỉ số X và Y. Thanh ghi trạng thái lưu các cờ hiệu (Zero - Z, Negative - N, Carry - C, Overflow - V).
  - **Zero-paging:** Kỹ thuật coi trang 0 của RAM (256 byte đầu tiên) như 256 thanh ghi bổ sung để tăng tốc truy xuất chỉ với địa chỉ 1-byte.
- **Thiết kế máy tính Commodore 64 (C64):**
  - Chiếc máy tính bán chạy nhất mọi thời đại, tận dụng trọn vẹn 64 KiB không gian địa chỉ RAM.
  - **Bản đồ bộ nhớ (Memory Map):** Ánh xạ địa chỉ linh hoạt giữa RAM, KERNAL ROM (chứa thư viện hàm BIOS) và các chip I/O.
  - **Chip âm thanh SID 6581 (Sound Interface Device):** Là một bộ tổng hợp âm thanh (*synthesizer*) thực sự bằng phần cứng, đặt nền móng cho dòng nhạc Chiptune huyền thoại.

---

### 2. Kỷ nguyên 16-bit & Vi xử lý Motorola 68000

- **Kỷ nguyên 16-bit (Cuối thập niên 1980):**
  - Đánh dấu bước tiến sang các hệ máy có đồ họa sprite đẹp mắt và âm thanh mẫu (*sampling*) như Commodore Amiga, Atari ST, Sega Megadrive và SNES.
- **Vi xử lý Motorola 68000 (68k):**
  - **Dòng chip lai 16/32-bit:** Bus dữ liệu bên ngoài là 16-bit, nhưng toàn bộ các thanh ghi và ALU bên trong CPU đều là 32-bit. Bus địa chỉ 24-bit cho phép quản lý tối đa 16 MiB RAM.
  - Tích hợp 16 thanh ghi 32-bit (8 thanh ghi dữ liệu `D0–D7` và 8 thanh ghi địa chỉ `A0–A7`).
  - Hỗ trợ phép nhân/chia bằng phần cứng và tích hợp đường ống xử lý (*Pipeline*) 2 giai đoạn.
- **Thiết kế máy tính Commodore Amiga:**
  - Được thiết kế xung quanh 4 chip đồng xử lý chuyên dụng mang tên người:
    1. **Agnus:** Chứa coprocessor "Copper" và mạch "Blitter" chuyên copy sprite và đồ họa trực tiếp trên RAM mà không cần CPU can thiệp.
    2. **Denise:** Chip hiển thị VDU, xử lý các lớp bitplane và sprite màn hình.
    3. **Paula:** Điều khiển âm thanh mẫu (*audio sampling*) qua DMA và quản lý đĩa/cổng I/O.
    4. **Gary:** Điều khiển và định tuyến bus bộ nhớ.

---

### 3. Các thiết bị ngoại vi cổ điển (Retro Peripherals)

- **Màn hình CRT (Cathode Ray Tube):** Hiển thị quét tia điện tử với hiệu ứng làm mờ/nhòe pixel tự nhiên. Tông màu xanh lá cây trên nền đen của màn hình đơn sắc thời đó là nguồn gốc của các giao diện lập trình như Vim hay phong cách phim *The Matrix* ngày nay.
- **Chuột bi (Ball Mouse):** Sử dụng bi cao su lăn qua lại để xoay 2 trục cảm biến ngang/dọc, chuyển đổi chuyển động cơ học thành tín hiệu điện.
- **Cổng nối tiếp (Serial Port - RS232):** Giao tiếp qua 2 dây chính là RX (nhận) và TX (phát), vẫn được sử dụng phổ biến trong các hệ thống nhúng ngày nay.
- **Giao diện MIDI (Musical Instrument Digital Interface):** Chuẩn bus truyền dữ liệu âm nhạc ký hiệu thời gian thực (tốc độ 31.25 Kbps) ra đời năm 1983 và vẫn được sử dụng cho đến ngày nay.
