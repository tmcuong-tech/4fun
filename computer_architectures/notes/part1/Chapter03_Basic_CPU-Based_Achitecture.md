# **Chapter 3: Basic CPU-Based Architecture** *(Kiến trúc cơ bản dựa trên CPU)*

### 1. Ý tưởng cốt lõi: Từ máy phát nhạc đến tính toán vạn năng

* **Mô hình máy phát nhạc cơ khí**: Một trống quay chứa các chốt gờ (pin) kích hoạt các nốt nhạc theo tuần tự chính là hình ảnh sơ khai của bộ điều khiển chương trình.
* **3 loại lệnh tối thiểu để tạo nên một máy tính vạn năng (Church computer)**:
  1. Các lệnh thực hiện phép toán số học thực sự.
  2. Các lệnh rẽ nhánh và đưa ra quyết định (nhảy lệnh).
  3. Các lệnh nạp (load) và lưu (store) dữ liệu với bộ nhớ RAM.

---

### 2. Kiến trúc tổng thể của Máy phân tích Babbage (Babbage's CPU)

Máy phân tích của Babbage tuy chạy bằng cơ khí nhưng mang đầy đủ cấu trúc của một máy tính hiện đại:

* **Bộ xử lý trung tâm (CPU / "Mill")**: Thành phần chủ động, yêu cầu và xử lý dữ liệu.
* **Bộ nhớ (RAM / "Store axes")**: Gồm 100 trục bánh răng thập phân, mỗi trục lưu một số nguyên 50 chữ số. Mỗi ô nhớ có địa chỉ từ `0` đến `99`.
* **Hệ thống Bus ("Rack")**: Là các thanh răng cơ khí trượt trái/phải để truyền các con số giữa RAM và các thanh ghi của CPU.

---

### 3. Giao diện lập trình viên & Tập lệnh (Assembly/Machine Code)

Tập lệnh sơ khai của máy tính Babbage hỗ trợ các thao tác cơ bản:

* **N (Number)**: Đặt trực tiếp hằng số vào ô nhớ RAM (ví dụ: `N27 534` nạp số 534 vào ô nhớ 27).
* **L (Load)**: Nạp giá trị từ RAM vào CPU (ví dụ: `L27`).
* **S (Store)**: Lưu kết quả từ thanh ghi Tích lũy (Accumulator) của CPU ra ô nhớ RAM (ví dụ: `S35`).
* **Toán thuật (`+`, `-`, `*`, `/`)**: Đặt chế độ tính toán cho CPU trước khi nạp các tham số.
* **Nhảy không điều kiện (`CF+4`, `CB+4`)**: Nhảy tiến/lùi một số thẻ lệnh.
* **Rẽ nhánh có điều kiện (`CF?4`, `CB?4`)**: Nhảy lệnh dựa trên **Cờ trạng thái (Status flag)** do ALU trả về (ví dụ: kiểm tra kết quả là số âm hay dương).

---

### 4. Các thành phần bên trong CPU (Internal Subcomponents)

CPU được cấu thành từ nhiều cỗ máy đơn giản xếp vòng quanh một bánh răng trung tâm (Central wheel):

* **Thanh ghi (Registers / "axes")**: Các trục bánh răng lưu trữ dữ liệu tốc độ cao ngay bên trong CPU, gồm thanh ghi đầu vào (*Ingress axle*) và thanh ghi đầu ra (*Egress axle*).
* **Bộ luận lý số học (ALU)**: Tập hợp các cỗ máy tính toán đơn giản (như máy cộng kiểu Pascal hay máy dịch chuyển chữ số). Khi ALU thực hiện phép tính có kết quả đặc biệt (như đổi dấu hay chia cho 0), nó sẽ nâng hoặc hạ một cần cơ khí gọi là **Status Flag (Cờ trạng thái)**.
* **Bộ điều khiển (CU - Control Unit)**: Là một trống quay có các chốt bấm điều khiển đòn bẩy cơ khí. Cấu hình chốt trên trống quay chính là một **Vi chương trình (Microprogram)** giúp điều phối toàn bộ chu trình **Fetch - Decode - Execute**.

---

### 5. Chu trình hoạt động nội bộ: Fetch – Decode – Execute

1. **Fetch (Lấy lệnh)**: Đọc cờ hiệu nhị phân trên thẻ đục lỗ bằng các kim dò. Trạng thái thẻ hiện tại nằm trong đầu đọc đóng vai trò như thanh ghi **Program Counter (PC)**.
2. **Decode (Giải mã)**: Vị trí đẩy của các đòn bẩy đọc thẻ sẽ kích hoạt mạch cơ khí tương ứng để xác định mã lệnh (Opcode) và địa chỉ tham số.
3. **Execute (Thực thi)**:
   * *Với lệnh Load/Store*: Kích hoạt đòn bẩy nối RAM với Bus và Bus với thanh ghi của CPU.
   * *Với lệnh Số học*: Kích hoạt máy cộng/trừ trong ALU và cập nhật Cờ trạng thái.
   * *Với điều khiển luồng*: Tự động rút thẻ tiếp theo (lệnh thường) hoặc dịch chuyển chuỗi thẻ đục lỗ tiến/lùi (với lệnh Jumps/Branches) dựa vào Cờ trạng thái.

---
