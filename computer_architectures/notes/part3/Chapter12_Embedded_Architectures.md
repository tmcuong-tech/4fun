# **Chapter 12: Embedded Architectures** *(Kiến trúc hệ thống nhúng)*

### 1. Các nguyên lý thiết kế hệ thống nhúng (Design Principles)

Hệ thống nhúng khác biệt hoàn toàn với máy tính cá nhân (PC) nhờ các nguyên tắc cốt lõi:

* **Mục đích đơn nhất (Single Purpose)**: Khác với PC chạy đa nhiệm, hệ thống nhúng được chế tạo chỉ để chạy duy nhất một chương trình cố định (*Firmware*). Người dùng hầu như không cần hoặc rất hiếm khi nâng cấp phần mềm.
* **Độ tin cậy cao (Reliability)**: Phải hoạt động liên tục, chính xác và không được phép gián đoạn hay hỏng hóc trong môi trường thực tế (ví dụ: máy điều hòa nhịp tim hay hệ thống phanh xe).
* **Tối ưu năng lượng & Tính di động (Mobility & Power)**: Phần lớn thiết bị nhúng chạy bằng pin nên các vi xử lý nhúng được thiết kế để tiêu thụ cực kỳ ít điện năng.
* **Tính đóng gói (Encapsulation)**: Toàn bộ lớp máy tính và mã lệnh được ẩn kín bên trong thiết bị. Người dùng chỉ tương tác qua vài nút bấm/đèn LED hoặc hệ thống tự vận hành mà không cần sự can thiệp của con người.

---

### 2. Cấu trúc Vi điều khiển (Microcontrollers - MCUs)

Một **Vi điều khiển (MCU)** tích hợp toàn bộ các thành phần của một máy tính lên duy nhất một chip bán dẫn (*System on Chip - SoC*):

* **CPU nhúng**: Thường là vi xử lý 8-bit hoặc 32-bit công suất thấp, không có khối tính toán số thực FPU (phải dùng số nguyên hoặc số điểm cố định).
* **Bộ nhớ & Kiến trúc Harvard**: Sử dụng **Kiến trúc Harvard** với bus chương trình và bus dữ liệu tách biệt. Chương trình cố định lưu trong bộ nhớ **ROM/Flash** (không bị mất khi mất điện), còn **RAM** dung lượng nhỏ dùng lưu dữ liệu làm việc tạm thời.
* **Bộ đếm (Counters) & Bộ thời gian (Timers)**: Là các mạch cứng phụ trợ dùng để đếm sự kiện thực tế hoặc đo khoảng thời gian trôi qua dựa trên xung nhịp đồng hồ.
* **Watchdog Timer**: Bộ đếm thời gian đặc biệt ở mức mạch logic, tự động reset vi điều khiển nếu chương trình bị treo hoặc gặp lỗi để đảm bảo tính an toàn hệ thống.

---

### 3. Giao tiếp I/O & Bus nối tiếp trong Hệ thống nhúng (Embedded I/O)

Do vi điều khiển không đưa các đường bus ra chân cắm ngoài, các chân vật lý (*Pins*) được dùng trực tiếp cho các giao tiếp I/O:

* **Biến đổi Tương tự - Số (ADC & DAC / PWM)**:
  * **ADC (Analog-to-Digital Converter)**: Lấy mẫu và số hóa các tín hiệu tương tự từ thế giới thực (âm thanh, nhiệt độ, áp suất) thành các con số nhị phân.
  * **DAC & PWM**: Chuyển đổi con số nhị phân ngược lại thành điện áp tương tự. Các MCU giá rẻ thường dùng kỹ thuật **Phát xung điều chế độ rộng (PWM - Pulse-Width Modulation)** để giả lập mức điện áp trung bình.
* **Các chuẩn Bus nối tiếp nhúng**:
  * **Cổng nối tiếp nhúng (UART/RS232 & Zigbee)**: Truyền dữ liệu nối tiếp đơn giản qua hai dây RX/TX hoặc qua sóng vô tuyến Zigbee.
  * **Bus I²C (Inter-Integrated Circuit)**: Chuẩn bus 2 dây gồm đường dữ liệu (**SDA**) và đường xung nhịp (**SCL**) do NXP sở hữu, cho phép kết nối nhiều chip/cảm biến theo mô hình Manager-Worker.
  * **CAN Bus (Controller Area Network)**: Chuẩn bus chuyên dụng trong mạng ô tô và phương tiện giao thông, kết nối tất cả các hộp điều khiển ECU trên một đường truyền chung.

---

### 4. Nền tảng Arduino & Vi điều khiển ATmega328P

Arduino là bo mạch chuẩn hóa dành cho giới sáng tạo, rô-bốt và nghiên cứu:

* **Phần cứng chuẩn hóa**: Đóng gói vi điều khiển Atmel AVR (**ATmega328P**) cùng mạch nguồn, cổng nạp USB và các hàng chân cắm tiện lợi mà không cần hàn mạch thủ công.
* **Vi điều khiển ATmega328P**:
  * Kiến trúc 8-bit RISC chạy ở xung nhịp 20 MHz, tích hợp 32 thanh ghi 8-bit.
  * Bộ nhớ trên chip gồm **32 KiB Flash** (lưu chương trình), **2 KiB SRAM** (dữ liệu) và **1 KiB EEPROM** (lưu cấu hình khi mất điện).
* **Lập trình mức phần cứng**: Điều khiển trạng thái bật/tắt điện áp trên các chân I/O bằng cách ghi trực tiếp vào các thanh ghi hướng dữ liệu (ví dụ: `DDRB` và `PORTB`) thông qua ngôn ngữ Hợp ngữ (Assembly) hoặc C/C++.

---

### 5. Các hệ thống nhúng khác & Hệ thống không dùng CPU

* **Vi điều khiển PIC & Chip DSP**:
  * **PIC Microcontrollers**: Dòng chip của Microchip được dùng cực kỳ phổ biến trong sản xuất công nghiệp nhờ sự đa dạng về chủng loại và giá thành.
  * **DSP (Digital Signal Processors)**: Bộ xử lý tín hiệu số chuyên dụng xử lý chuỗi dữ liệu liên tục thời gian thực (như âm thanh/video) với các lệnh tối ưu phép nhân-cộng và biến đổi Fourier.
* **Hệ thống nhúng KHÔNG sử dụng CPU**:
  * **PLC (Programmable Logic Controller)**: Thiết bị điều khiển siêu bền trong nhà máy công nghiệp. Thay vì chạy chương trình mã máy, PLC lập trình bằng ngôn ngữ trực quan **Ladder Logic** (sơ đồ rơ-le) dựa trên các quy tắc Nếu - Thì.
  * **Embedded FPGAs**: Tải trực tiếp sơ đồ mạch logic số lên chip FPGA để thực thi thuật toán tính toán song song cực nhanh mà không cần thông qua chu trình Fetch-Decode-Execute của CPU.
