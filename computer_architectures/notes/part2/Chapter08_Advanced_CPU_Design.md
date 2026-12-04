# **Chapter 8: Advanced CPU Design** *(Thiết kế CPU nâng cao)*

### 1. Số lượng thanh ghi & Triết lý tập lệnh (Registers & ISA Philosophy)

* **Chuyển từ Accumulator sang Đa thanh ghi**:
  * Mô hình **Accumulator** (chỉ có 1 thanh ghi người dùng) buộc CPU phải liên tục nạp/lưu dữ liệu ra bộ nhớ RAM. Vì tốc độ RAM chậm hơn rất nhiều so với CPU, việc này tạo ra nút thắt cổ chai hiệu năng.
  * Các CPU hiện đại tích hợp hàng chục đến hàng trăm **thanh ghi người dùng (User Registers)** bên trong CPU. Nhờ đó, dữ liệu có thể lưu trữ tạm thời và tính toán nhiều bước liên tiếp mà không cần truy xuất RAM.
* **Thiết kế CISC vs. RISC**:
  * **CISC (Complex Instruction Set Computing)**: Bổ sung nhiều lệnh phức tạp làm được nhiều việc trong 1 lệnh (ví dụ: lệnh `ADDM` vừa nạp 2 ô nhớ RAM, tính tổng, vừa lưu kết quả ra RAM). Kỹ thuật này giúp mã assembly ngắn hơn nhưng làm bộ giải mã (Decoder) và Bộ điều khiển (CU) cực kỳ phức tạp.
  * **RISC (Reduced Instruction Set Computing)**: Phân tách rõ ràng giữa các lệnh truy xuất bộ nhớ (`LOAD`/`STORE`) và các lệnh tính toán ALU (`ADD`), giữ cho tập lệnh tinh giản và đồng nhất.
* **Thời lượng thực thi lệnh (Open-loop vs. Closed-loop)**:
  * **Open-loop (Mạch mở)**: CU chạy theo bộ đếm chu kỳ cố định (như cỗ máy Baby), không quan tâm lệnh ngắn hay dài.
  * **Closed-loop (Mạch đóng)**: Mỗi công đoạn sau khi hoàn thành sẽ tự gửi tín hiệu kích hoạt công đoạn tiếp theo. Lệnh đơn giản hoàn thành sớm sẽ lập tức nhường đường cho lệnh sau mà không cần chờ hết chu kỳ đếm.

---

### 2. Kiến trúc Ngăn xếp & Bộ xử lý số thực (Stack & FPU)

* **Hardware Stack (Kiến trúc Ngăn xếp Phần cứng)**:
  * Để hỗ trợ gọi hàm con (*subroutines*) lồng nhau hoặc đệ quy, CPU bổ sung một thanh ghi chuyên dụng gọi là **Stack Pointer (Con trỏ ngăn xếp)**.
  * Mỗi khi gọi hàm, địa chỉ trả về được đẩy vào ngăn xếp (`PUSH`); khi hàm hoàn tất, địa chỉ được rút ra (`POP`) để nạp lại vào Program Counter. Phần cứng CPU còn tích hợp mạch kiểm tra để bảo vệ vùng nhớ Stack khỏi các chương trình độc hại.
* **Khối xử lý số dấu phẩy động (FPU - Floating-Point Unit)**:
  * Việc tính toán số thực (IEEE 754) bằng ALU số nguyên rất chậm. CPU nâng cao tích hợp một khối phần cứng FPU riêng biệt. Trong thập niên 1980, FPU tồn tại dưới dạng chip phụ gắn ngoài (như Intel 8087), sau đó được đưa trực tiếp vào bên trong đế silicon của CPU.

---

### 3. Kỹ thuật Đường ống xử lý (Pipelining) & Các rủi ro (Hazards)

* **Khái niệm Pipelining**:
  * Mô phỏng theo dây chuyền sản xuất ô tô của Henry Ford (1913), Pipelining cho phép CPU xử lý đồng thời nhiều lệnh ở các giai đoạn khác nhau (Fetch, Decode, Execute, Write-back) thay vì chờ một lệnh làm xong mới lấy lệnh tiếp theo.
* **Các rủi ro đường ống (Pipeline Hazards)**:
  1. **Branching Hazard (Rủi ro rẽ nhánh)**: Khi gặp lệnh điều kiện (`IF`), CPU chưa biết kết quả rẽ nhánh nào sẽ xảy ra nên không biết phải lấy lệnh tiếp theo ở địa chỉ nào.
  2. **Data Hazard (Rủi ro dữ liệu)**: Lệnh sau cần đọc/ghi dữ liệu ở ô nhớ mà lệnh trước đó trong đường ống chưa kịp cập nhật hoàn tất (*Read-after-write*, *Write-after-read*, *Write-after-write*).
  3. **Structural Hazard (Rủi ro cấu trúc)**: Nhiều công đoạn trong đường ống cùng tranh chấp một tài nguyên phần cứng (như cùng đòi dùng ALU hoặc truy xuất RAM).

#### **Các kỹ thuật khắc phục Hazard (Hazard Correction)**:

* **Sắp xếp lệnh & Lệnh NOP**: Trình dịch (Compiler) tự động đổi thứ tự các lệnh độc lập hoặc chèn lệnh rỗng `NOP` để dãn khoảng cách giữa các lệnh gây xung đột.
* **Stalling (Bubbling)**: Tạm dừng một số giai đoạn trong đường ống để chờ tài nguyên giải phóng.
* **Redoing work**: Giả định nhánh rẽ không xảy ra; nếu điều kiện thực tế trùng khớp thì tiếp tục, nếu sai thì hủy toàn bộ kết quả đang làm dở và nạp lại từ địa chỉ đúng.
* **Eager execution**: Nhân đôi phần cứng để thực thi song song cả 2 nhánh rẽ cùng lúc, sau đó giữ lại kết quả của nhánh đúng và xóa nhánh còn lại.
* **Branch prediction (Dự đoán rẽ nhánh)**: Dùng thuật toán đoán trước kết quả rẽ nhánh. Các CPU hiện đại tích hợp cả bộ phân loại thống kê và mạng nơ-ron nhân tạo bằng phần cứng để dự đoán hướng đi của lệnh với độ chính xác cao.
* **Operand forwarding**: Nối dây trực tiếp từ đầu ra của ALU tới đầu vào của lệnh kế tiếp trong đường ống để lấy ngay dữ liệu mà không cần chờ ghi về thanh ghi.

---

### 4. Thực thi không theo thứ tự (Out-of-Order Execution - OOOE)

* Dựa trên thuật toán Tomasulo (1966), CPU phân tích **đồ thị phụ thuộc dữ liệu (dependency graph)** của một cửa sổ lệnh (khoảng 10–20 lệnh).
* Nếu lệnh phía sau không phụ thuộc vào kết quả của lệnh phía trước, CPU sẽ tự động đảo thứ tự thực thi các lệnh này để lấp đầy các đơn vị ALU rảnh rỗi, giúp tăng tối đa tốc độ xử lý mà vẫn đảm bảo kết quả cuối cùng hoàn toàn chính xác.

---

### 5. Siêu phân luồng (Hyperthreading)

* Trong một CPU thông thường, từng khối chức năng (Fetch, Decode, ALU) thường xuyên rơi vào trạng thái nhàn rỗi ở các chu kỳ xung nhịp khác nhau.
* **Hyperthreading** tạo ra một lõi CPU ảo chạy lệch pha trên cùng một đế phần cứng vật lý. Lõi ảo này tận dụng chính các tài nguyên rảnh rỗi của lõi thật để xử lý một luồng chương trình hoàn toàn độc lập mà không gây ra xung đột đường ống (Hazard).
