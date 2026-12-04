# **Chapter 9: Input/Output** *(Hệ thống Vào/Ra - I/O)*

### 1. Khái niệm cơ bản về Hệ thống I/O

* **I/O Modules (Khối I/O)**: Là các mạch vi xử lý đóng vai trò trung gian nằm trong không gian địa chỉ của máy tính. CPU truy xuất các I/O Module tương tự như truy xuất bộ nhớ RAM.
* **Devices (Thiết bị)**: Là các hệ thống điện tử (kỹ thuật số hoặc tương tự) không kết nối trực tiếp vào không gian địa chỉ của CPU mà trao đổi thông tin thông qua I/O Module kết nối với nó. Thiết bị có thể nằm bên trong máy tính (như mạch điều khiển CRT) hoặc nằm bên ngoài (như mạch điện tử trong máy in).
* **Peripherals (Thiết bị ngoại vi)**: Là các thiết bị vật lý bên ngoài được đóng vỏ bảo vệ mà người dùng có thể dễ dàng cắm/rút như chuột, bàn phím, tay cầm chơi game, màn hình và máy in.
* **Sự tiến hóa**: Trong thời kỳ 8-bit, hệ thống I/O chiếm diện tích rất lớn trên bo mạch chủ (ví dụ như các chip CIA trên Commodore 64). Ngày nay, toàn bộ các thành phần này đã được tích hợp thu nhỏ vào bên trong một chip duy nhất (SoC) trên điện thoại di động.

---

### 2. Kiến trúc Bus & Giao diện CPU-Bus

I/O Module và RAM cùng kết nối chung với CPU thông qua hệ thống đường dây chia sẻ gọi là **Bus**.

* **Các đường dây Bus (Bus Lines)**:
  * **Address lines (Đường địa chỉ)**: Xác định địa chỉ nguồn hoặc đích của dữ liệu. Độ rộng của Bus địa chỉ quyết định dung lượng bộ nhớ tối đa mà hệ thống có thể quản lý (ví dụ: Bus 32-bit quản lý tối đa 4 GiB bộ nhớ).
  * **Data lines (Đường dữ liệu)**: Đường truyền tải dữ liệu thực tế giữa các nút. Độ rộng Bus dữ liệu (32-bit, 64-bit, 128-bit) ảnh hưởng trực tiếp đến hiệu năng hệ thống.
  * **Control lines (Đường điều khiển)**: Điều phối quyền truy xuất Bus, ngăn không cho nhiều thiết bị cùng phát tín hiệu gây xung đột.
* **Giao diện CPU-Bus (Front Side Bus & Thanh ghi đệm)**:
  * Điểm kết nối vật lý giữa các chân CPU và Bus bo mạch chủ gọi là **Front Side Bus (FSB)**.
  * Vì Bus có tốc độ chậm hơn CPU, CPU sử dụng hai thanh ghi trung gian để lưu đệm dữ liệu: **MAR (Memory Address Register)** lưu địa chỉ cần truy xuất và **MBR (Memory Buffer Register)** lưu bản sao dữ liệu truyền/nhận qua Bus.

---

### 3. Chức năng của I/O Module & Bộ đệm

I/O Module tiếp nhận lệnh từ CPU và chuyển đổi thành các tín hiệu điện phù hợp với từng thiết bị.

* **Điều khiển & Thời gian (Control and Timing)**: Do các thiết bị thực tế có tốc độ phản hồi rất chậm, I/O Module tự điều khiển thiết bị độc lập để giải phóng CPU tiếp tục làm các công việc khác.
* **Bộ đệm vòng (Ring Buffer)**: Thường dùng cho xử lý tín hiệu âm thanh và tín hiệu thời gian thực. Vùng nhớ được xếp theo hình tròn với hai con trỏ Đọc (*Read*) và Ghi (*Write*) di chuyển theo chiều kim đồng hồ. Dữ liệu mới nạp vào vị trí con trỏ Ghi, trong khi chương trình lấy dữ liệu từ con trỏ Đọc mà không làm ngắt nhịp xử lý.
* **Xử lý lỗi (Error Detection)**: Khi thiết bị gặp sự cố vật lý (như kẹt giấy máy in hay đĩa hỏng), thiết bị báo lỗi cho I/O Module để Module này tổng hợp và báo lại cho CPU.

---

### 4. Ba kỹ thuật giao tiếp I/O cốt lõi

Để truyền dữ liệu giữa thiết bị thực tế và bộ nhớ mà không làm lãng phí thời gian xử lý của CPU, người ta sử dụng 3 phương pháp:

1. **Polling (Thăm dò)**: CPU phát yêu cầu tới I/O Module, sau đó định kỳ quay lại đọc thanh ghi trạng thái của Module để kiểm tra xem công việc đã xong chưa. Phương pháp này đơn giản nhưng khiến CPU phải chờ đợi vô ích và bị kéo chậm theo tốc độ thiết bị.
2. **Interrupts (Ngắt - IRQ)**: Khi thiết bị hoàn thành công việc, I/O Module sẽ phát một tín hiệu điện áp cao lên chân ngắt **IRQ (Interrupt Request)** của CPU. Tín hiệu này buộc CPU tạm dừng chương trình đang chạy để tự động gọi **Trình xử lý ngắt (Interrupt Handler Subroutine)**, xử lý dữ liệu mới rồi quay lại chạy tiếp chương trình chính. Tuy nhiên, số lượng chân IRQ trên CPU có giới hạn, dễ dẫn đến xung đột ngắt khi cắm quá nhiều thiết bị.
3. **Direct Memory Access (DMA - Truy xuất bộ nhớ trực tiếp)**: Đối với các vụ chuyển dữ liệu dung lượng lớn (như đọc đĩa cứng), bộ điều khiển DMA cho phép I/O Module tự ghi/đọc dữ liệu trực tiếp với RAM qua Bus mà không cần thông qua các thanh ghi của CPU. CPU chỉ cần khởi động tiến trình và sẽ nhận một ngắt báo hiệu khi toàn bộ khối dữ liệu đã nạp xong.

---

### 5. Các mô hình I/O mở rộng & Phân cấp Bus

* **Memory Mapping (Ánh xạ bộ nhớ)**: Sử dụng trực tiếp các vùng nhớ RAM thông thường làm vùng giao tiếp giữa CPU và thiết bị ngoại vi.
* **Phân cấp Bus (Bus Hierarchies)**: Các máy tính hiện đại sử dụng nhiều tầng Bus. Một I/O Module cấp cao (như USB Controller) cắm vào Bus hệ thống chính và quản lý một Bus cấp thấp hơn. Mô hình này giải quyết triệt để vấn đề thiếu chân IRQ và hỗ trợ tính năng cắm-là-chạy (*Plug-and-play*) linh hoạt.
