# **Chapter 14: Smart Architectures** *(Kiến trúc thiết bị thông minh RISC-V)*

### 1. Khái niệm Thiết bị thông minh (Smart Devices)

* **Từ Nhúng đến Thông minh**: Các điện thoại hay thiết bị gia dụng thời kỳ đầu là hệ thống nhúng chạy một chương trình cố định (*firmware*). Ngược lại, **thiết bị thông minh (Smart Devices)** là các máy tính đa năng di động công suất thấp, chạy trên các hệ điều hành (như Android, LineageOS) và cho phép người dùng dễ dàng cài đặt hay cập nhật hàng loạt ứng dụng (**Apps**).
* **Hệ sinh thái Smart Home & Routers**: Tiền tố "Smart" mở rộng sang Smart TV, tủ lạnh thông minh hay các bộ định tuyến thông minh (*Smart Routers*), mở ra khả năng tự động hóa và tối ưu hóa năng lượng toàn diện cho ngôi nhà.
* **Yêu cầu phần cứng**: Thiết bị thông minh đòi hỏi năng lực tính toán cao hơn vi điều khiển nhúng thông thường nhưng phải cực kỳ tiết kiệm điện năng do chạy bằng pin. Đây là môi trường ứng dụng hoàn hảo cho **Kiến trúc RISC**.

---

### 2. Triết lý thiết kế RISC (Reduced Instruction Set Computing)

* **Phát minh & Giải thưởng Turing**: Triết lý RISC được David Patterson nghiên cứu phát triển qua phân tích thống kê thực tế. Ông phát hiện khoảng **90% công việc tính toán chỉ do 10% tập lệnh đảm nhận**. RISC loại bỏ các lệnh phức tạp hiếm dùng để dành diện tích silicon làm cho 10% lệnh phổ biến chạy thật nhanh (thường hoàn tất trong **1 chu kỳ xung nhịp**). Sự đóng góp này đã mang về Giải thưởng Turing 2017 cho David Patterson và John Hennessy.
* **Tập lệnh tinh giản & Nhiều thanh ghi**: Lệnh trong RISC ngắn gọn và đồng nhất. RISC tích hợp nhiều thanh ghi hơn CISC để phân tách triệt để giữa các lệnh truy xuất bộ nhớ (`LOAD`/`STORE`) và các lệnh tính toán ALU. Dữ liệu được nạp vào thanh ghi, tính toán nhiều bước rồi mới ghi về RAM.
* **Tối ưu Pipelining**: Vì mọi lệnh RISC có thời lượng thực thi chuẩn hóa như nhau, việc triển khai đường ống xử lý (*Pipelining*), dự đoán nhánh và thực thi không theo thứ tự (*Out-of-Order Execution*) diễn ra mượt mà và dễ điều khiển hơn nhiều so với CISC.

---

### 3. Tập lệnh mã nguồn mở RISC-V

* **Sự ra đời của RISC-V**: Khác với ARM (kiến trúc RISC thương mại đóng gói bản quyền), **RISC-V** là họ kiến trúc tập lệnh (ISA) mở hoàn toàn, tự do và miễn phí do nhóm nghiên cứu tại UC Berkeley sáng lập. Bất kỳ ai cũng có thể tải về, chỉnh sửa và chế tạo vi xử lý RISC-V mà không tốn tiền bản quyền.
* **Cấu trúc & Họ tập lệnh linh hoạt**:
  * RISC-V định nghĩa một tập lệnh số nguyên cốt lõi (như RV32I hoặc RV64I) và cho phép bổ sung các phần mở rộng tiêu chuẩn qua các chữ cái: **M** (Nhân/Chia), **F** (Dấu phẩy động đơn), **D** (Dấu phẩy động kép), **B** (Boole).
  * **Hệ thống thanh ghi**: Gồm 32 thanh ghi số nguyên từ `x0` đến `x31` (trong đó thanh ghi `x0` luôn có giá trị cố định bằng `0`). Từng thanh ghi có các biệt danh tương ứng với chức năng chuẩn như `ra` (địa chỉ trả về), `sp` (con trỏ ngăn xếp), `a0-a7` (tham số hàm).
  * **Lệnh giả (Pseudo-instructions)**: Để giữ mã máy thực sự tinh gọn, trình hợp dịch RISC-V cung cấp các lệnh giả dễ đọc (như `mv` hay `li`) rồi tự động quy đổi thành các phép tính toán số nguyên cơ bản với thanh ghi `x0`.
* **Các bản triển khai mở nổi tiếng**:
  * **Berkeley Educational Cores**: Các mô hình vi xử lý đơn giản phục vụ giảng dạy.
  * **Rocket**: Bản thiết kế vi xử lý có Pipelining chất lượng thương mại.
  * **BOOM (Berkeley Out-of-Order Machine)**: Bản thiết kế CPU hiệu năng cao hỗ trợ thực thi không theo thứ tự tiên tiến.

---

### 4. Thiết kế Máy tính thông minh (Smart Computer Design) & Mạch ngoại vi

* **System-on-Chip (SoC)**: Tích hợp CPU RISC, RAM, các bộ điều khiển I/O, GPU và chip kết nối vô tuyến lên trên cùng một đế silicon duy nhất.
* **Bộ nhớ LP-DRAM (Low-Power DRAM)**: Tiết kiệm pin bằng cách chủ động ngắt nguồn điện cấp cho các vùng RAM không sử dụng (khi đóng bớt app), giúp kéo dài thời lượng pin cho thiết bị.
* **Cảm biến ảnh & Màn hình cảm ứng**:
  * Cảm biến camera CMOS gồm mảng 2D các cảm biến ánh sáng màu RGB.
  * Màn hình cảm ứng điện dung là một lớp kính trong suốt riêng biệt được khắc lưới tụ điện làm từ hợp chất **Indium Tin Oxide (ITO)** để phát hiện vị trí chạm của ngón tay.
