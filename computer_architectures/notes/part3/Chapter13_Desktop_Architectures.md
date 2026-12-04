# **Chapter 13: Desktop Architectures** *(Kiến trúc máy tính để bàn x86)*

### 1. Triết lý thiết kế CISC & Vi chương trình (Microprogramming)

* **Triết lý CISC (Complex Instruction Set Computing)**: Các bộ vi xử lý máy tính để bàn ưa chuộng việc sử dụng diện tích silicon lớn để tích hợp nhiều mạch chức năng chuyên dụng, hỗ trợ tập lệnh phong phú với các lệnh phức tạp. Một lệnh CISC có thể thực hiện *compound operation* (như vừa nạp hai ô nhớ RAM, tính toán ALU, vừa lưu kết quả ra RAM). Triết lý này giúp mã assembly ngắn hơn nhưng tiêu thụ nhiều điện năng và tỏa nhiệt lớn, đòi hỏi hệ thống quạt tản nhiệt và nguồn điện công suất cao.
* **Vi chương trình (Microcode / Microprogramming)**: Để giải mã và thực thi hàng ngàn lệnh phức tạp, CPU x86 chứa một vùng bộ nhớ vi chương trình (firmware nội bộ bên trong chip). Khi đọc mã máy phức tạp, CPU sẽ chia nhỏ lệnh đó thành một chuỗi các vi lệnh (*micro-ops*) đơn giản hơn. Điểm lợi hại của Microcode là nhà sản xuất có thể cập nhật firmware để khắc phục các lỗi phần cứng phần mềm mà không cần thu hồi và làm lại chip.

---

### 2. Lịch sử phát triển họ vi xử lý x86

Họ kiến trúc x86 có lịch sử kéo dài hơn 45 năm với sự cạnh tranh khốc liệt và giữ tính tương thích ngược (*backward compatibility*) cực kỳ nghiêm ngặt giữa Intel và AMD:

* **Kỷ nguyên 16-bit cổ điển (1978–1980s)**: Bắt đầu từ vi xử lý **Intel 8086** (1978). Năm 1982, hợp đồng ba bên giữa Intel, AMD và IBM ra đời, cho phép AMD sản xuất các bản sao chip x86 để cung cấp cho dòng máy tính doanh nghiệp của IBM.
* **Kỷ nguyên 32-bit & Cuộc chiến chip nhái (1985–1990s)**: Mở màn với **Intel 386** (1985) giới thiệu tập lệnh 32-bit **IA-32**. Sau dòng chip 486, Intel đổi tên thương hiệu thành **Pentium** để bảo hộ bản quyền. Kỷ nguyên này chứng kiến sự bùng nổ của các vi xử lý có xung nhịp tăng liên tục theo Định luật Moore (Pentium, AMD K5/K6/Athlon, Cyrix).
* **Kỷ nguyên 64-bit (2000s–Nay)**: Đánh dấu bước ngoặt khi **AMD** vượt mặt Intel để định nghĩa tập lệnh 64-bit chuẩn mang tên **amd64** (hay x86_64) năm 2000. Ở kỷ nguyên này, các nhà sản xuất áp dụng mô hình thiết kế đa lõi (*Multicore*), chu kỳ "Tick-Tock", và tích hợp các khối tăng tốc dự đoán rẽ nhánh bằng mạng nơ-ron. Tập lệnh amd64 hiện tại đã mở rộng lên hơn 3.000 lệnh.

---

### 3. Cấu trúc Thanh ghi & Các chế độ khởi động x86

* **Thanh ghi đa năng (General-Purpose Registers)**: Hệ thống thanh ghi của x86 được mở rộng qua 3 thế hệ nhưng vẫn giữ cấu trúc lồng ghép để tương thích ngược:
  * *16-bit*: `AX`, `BX`, `CX`, `DX` (mỗi thanh ghi có thể tách làm 2 byte riêng biệt như `AH`/`AL`) cùng các thanh ghi chỉ số `SP`, `BP`, `SI`, `DI`.
  * *32-bit*: Thêm tiền tố **E** (`EAX`, `EBX`, `ECX`, `EDX`...).
  * *64-bit*: Thêm tiền tố **R** (`RAX`, `RBX`, `RCX`, `RDX`...) và bổ sung thêm 8 thanh ghi mới từ `R8` đến `R15`.
* **Thanh ghi nội bộ**: Con trỏ lệnh `RIP` (*Instruction Pointer*) và thanh ghi cờ trạng thái `RFLAGS`. Khối xử lý số thực **x87 FPU** bổ sung thêm mảng thanh ghi ngăn xếp `ST0–ST7`.
* **Khởi động lặp lại lịch sử (Backward-Compatible Modes)**: Khi vừa bật nguồn, mọi CPU 64-bit hiện đại đều khởi chạy ở chế độ **16-bit Real Mode** giống hệt chip 8086 năm 1978. Sau đó, đoạn mã bootloader sẽ phát lệnh chuyển CPU sang **32-bit Protected Mode** và cuối cùng là **64-bit Long Mode** để hệ điều hành hiện đại vận hành.

---

### 4. Thiết kế Máy tính cá nhân (PC Design) & Phân cấp Bus

Không giống như các máy game cố định cấu hình, PC là một chuẩn mở tổng hợp linh kiện từ nhiều hãng sản xuất khác nhau.

* **Bộ chip điều khiển (Chipset) & Phân cấp Bus**:
  * **Northbridge (Cầu Bắc)**: Kết nối trực tiếp với CPU qua Bus phía trước (*Front Side Bus - FSB*), đảm nhận giao tiếp tốc độ cao với RAM và card đồ họa (PCIe). Ở các dòng CPU hiện đại, Cầu Bắc đã được tích hợp thẳng vào bên trong đế silicon của CPU.
  * **Southbridge (Cầu Nam)**: Quản lý các kết nối I/O chậm hơn như USB, ổ cứng SATA, card âm thanh, mạng Ethernet và chip BIOS.
* **Sự chuyển dịch sang Bus Nối tiếp Tốc độ cao (Fast Serial Buses)**: Các cáp bus song song nhiều dây (*Ribbon cables*) ngày xưa bị thay thế hoàn toàn bằng các chuẩn bus nối tiếp tốc độ cao như **PCI Express (PCIe)**, **SATA**, **NVMe** và **USB** do các đường dây nối tiếp không bị hiện tượng lệch pha tín hiệu (*desynchronization*) ở tần số cao.

---

### 5. Card đồ họa (GPU), Ngoại vi & Quy trình Khởi động PC

* **Sự tiến hóa của Card đồ họa (GPU)**: Từ vai trò hiển thị khung hình đơn thuần (VDU), GPU đã phát triển thành cỗ máy tính toán song song hàng ngàn lõi. GPU kết nối qua bus PCIe và sử dụng kỹ thuật **Direct Memory Access (DMA)** để truyền dữ liệu hình ảnh trực tiếp với RAM mà không cần CPU can thiệp.
* **Thiết bị ngoại vi thông minh**: Chuột quang và bàn phím hiện đại thực chất là các hệ thống nhúng vi điều khiển riêng biệt; chúng xử lý tín hiệu cảm biến quét bề mặt (*Optic flow*) hoặc ma trận phím rồi truyền dữ liệu qua giao thức USB.
* **Quy trình Khởi động (PC Boot Process)**:
  1. Khi cấp điện, CPU nhảy tới địa chỉ ROM cố định ở `0xFFFFFFF0`.
  2. CPU chạy phần mềm firmware hệ thống: **PCBIOS** truyền thống hoặc **UEFI** hiện đại.
  3. Firmware kiểm tra phần cứng, khởi tạo thiết bị và trao quyền cho trình quản lý khởi động (**Bootloader** như GRUB2) ở ô nhớ `0x7C00` để nạp Kernel của hệ điều hành.
