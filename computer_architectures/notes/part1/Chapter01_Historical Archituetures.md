# **Chapter 1: Historical Architectures** *(Kiến trúc lịch sử)*

### 1\. Máy tính là gì? (What Is a Computer?)

* **Định nghĩa &amp; Quy tắc ngón tay cái**: Định nghĩa máy tính là một câu hỏi gây nhiều tranh cãi. Một quy tắc ngón tay cái thực tế được tác giả đưa ra là: *Bạn có thể lập trình trò chơi Space Invaders trên cỗ máy đó hay không?*.
* **Không bắt buộc phải là thiết bị điện tử hay kỹ thuật số**: Máy tính không nhất thiết phải chạy bằng điện tử. Ví dụ như cỗ máy **MONIAC** (1949) là một máy tính tương tự (Analog) hoạt động bằng dòng nước để mô phỏng dòng lưu chuyển tiền tệ trong nền kinh tế.

---

### 2\. Kỷ nguyên Tiền công nghiệp (Before the Industrial Revolution)

* **Xương Lebombo &amp; Xương Ishango (35.000–20.000 TCN)**: Dùng các vết khắc trên xương động vật để ghi chép dữ liệu và thực hiện các phép đếm sơ khai.
* **Bàn tính Abacus**: Hoạt động theo **Kiến trúc tích lũy (Accumulator Architecture)**, trong đó số ban đầu được nạp vào thiết bị, số tiếp theo được cộng dồn vào và trạng thái hiện tại biểu diễn kết quả tích lũy.
* **Cơ chế Antikythera (\~100 TCN)**: Cỗ máy tính tương tự bằng 37 bánh răng đồng của Hy Lạp cổ đại dùng để dự đoán vị trí các hành tinh, pha mặt trăng và hiện tượng nhật nguyệt thực.
* **Ống sáo tự động Baghdad (Thế kỷ IX)**: Sử dụng một trục quay có các chốt di động để điều khiển van khí, đóng vai trò như cờ hiệu nhị phân (`1` \= phát nốt, `0` \= ngắt nốt) để lập trình các bản nhạc khác nhau.
* **Máy tính Pascaline (1642)**: Do Blaise Pascal chế tạo, sử dụng cơ chế bánh răng số (Digital) để thực hiện phép cộng với cơ chế truyền nhớ (Carry) tự động.

---

### 3\. Kỷ nguyên Hơi nước (The Steam Age)

* **Khung dệt Jacquard (1804)**: Sử dụng các thẻ đục lỗ liên kết thành chuỗi để tự động điều khiển hoa văn dệt. Khái niệm chuỗi thẻ này là nguồn gốc của lệnh `CHAIN` dùng để nạp chương trình từ băng từ sau này.
* **Máy vi phân (Difference Engine) của Charles Babbage**: Thiết kế dùng bánh răng thập phân để tự động tính toán các bảng hàm đa thức.
* **Máy phân tích (Analytical Engine)**: Cỗ máy tính cơ khí vạn năng do Babbage thiết kế và **Ada Lovelace** lập trình. Máy sở hữu đầy đủ cấu trúc của CPU hiện đại gồm bộ xử lý (*Mill*), bộ nhớ (*Store*), Bus, các thanh ghi, cùng khả năng nhảy (`GOTO`) và rẽ nhánh điều kiện (`IF`).
* **Kiến trúc Harvard sơ khai**: Chương trình của Máy phân tích được cố định trên chuỗi thẻ đục lỗ tách biệt hoàn toàn với bộ nhớ dữ liệu.

---

### 4\. Kỷ nguyên Động cơ Diesel &amp; Điện cơ (The Diesel Age)

* **Rơ-le (Relays)**: Công tắc điện-cơ cho phép dòng điện này điều khiển đóng/mở một mạch điện khác.
* **Máy thống kê Hollerith (1890)**: Do Herman Hollerith thiết kế để tự động hóa xử lý dữ liệu điều tra dân số Mỹ bằng thẻ đục lỗ, tiền thân của tập đoàn **IBM**.
* **Zuse Z3 (1941) &amp; Máy Colossus (1943)**: Các cỗ máy điện-cơ và đèn chân không phục vụ tính toán quân sự và giải mã mật mã trong Thế chiến II.

---

### 5\. Kỷ nguyên Điện tử &amp; Máy tính thương mại (The Electrical Age)

* **ENIAC (1945)**: Máy tính đèn chân không thuần điện tử đa năng do Mauchly và Eckert chế tạo. Ban đầu ENIAC được lập trình bằng cách cắm dây cáp thủ công, sau đó nhóm nữ lập trình viên (Betty Jean Jennings và đồng nghiệp) đã phát minh ra chương trình Máy ảo (Virtual Machine) để đọc lệnh từ công tắc.
* **Manchester Baby (1948)**: Máy tính điện tử chạy chương trình lưu trữ (Stored-program) đầu tiên trên thế giới, đánh dấu sự ra đời chính thức của **Kiến trúc Von Neumann** (chương trình và dữ liệu lưu chung trong bộ nhớ RAM).
* **UNIVAC (1951)**: Máy tính điện tử thương mại đầu tiên ra đời.

---

### 6\. Kỷ nguyên Transistor đến Hiện đại (The Transistor Age &amp; Beyond)

* **Transistor (1947)**: Thay thế hoàn toàn đèn chân không nhờ kích thước nhỏ, tốc độ nhanh, tiêu thụ ít điện năng và độ bền cao.
* **Mạch tích hợp (IC) &amp; Intel 4004 (1971)**: Thu nhỏ toàn bộ vi mạch xử lý lên một phiến silicon duy nhất.
* **Thời hoàng kim 8-bit / 16-bit (Thập niên 1980)**: Sự xuất hiện của các dòng máy tính cá nhân như Commodore 64, Apple II, IBM PC 5150 giúp người dùng tiếp xúc trực tiếp với Assembly và kiến trúc phần cứng.
* **Sự kết thúc của Định luật Moore về Tốc độ xung nhịp (Thập niên 2010 đến nay)**: Do giới hạn về nhiệt năng và tiêu thụ điện, CPU không thể tăng xung nhịp mãi mãi, buộc ngành kiến trúc máy tính chuyển hướng sang **Tính toán song song (Multicore, GPU, NPU)** và kiến trúc mã nguồn mở **RISC-V**
