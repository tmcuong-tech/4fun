# **Chapter 6: Simple Machines** *(Các mạch/cỗ máy đơn giản)*

### 1. Mạch tổ hợp (Combinatorial Logic)

Mạch tổ hợp là các mạch số hoạt động không phụ thuộc vào yếu tố thời gian hay trạng thái bộ nhớ quá khứ; giá trị đầu ra hoàn toàn phụ thuộc vào kết hợp các đầu vào ở thời điểm hiện tại và có thể biểu diễn bằng biểu thức đại số Boole.

- **Phép toán Logic theo bit (Bitwise Logical Operations):** Ghép nhiều cổng logic cùng loại song song với nhau để tạo thành "toán tử mảng" (*array operator*), cho phép thực hiện đồng thời một phép toán logic (NOT, AND, OR, XOR) trên toàn bộ các bit của mảng dữ liệu (đây chính là cơ sở cho các phép toán bitwise trong ngôn ngữ C).
- **Cổng Logic nhiều đầu vào (Multi-input Logic Gates):** Xây dựng các cổng logic có nhiều đầu vào (ví dụ: cổng AND 8 đầu vào) bằng cách xếp phân cấp cây từ các cổng 2 đầu vào.
- **Bộ dịch bit (Shifters):**
  - Trong hệ nhị phân, việc dịch các bit sang trái $n$ vị trí tương đương với phép nhân cho $2^n$, dịch sang phải tương đương với phép chia cho $2^n$.
  - Mạch dịch bit được cấu tạo từ các cụm cổng AND, NOT, OR cho phép tín hiệu truyền thẳng hoặc dịch sang cột lân cận dựa trên cờ điều khiển $S$ (*Shift*).
  - Việc sử dụng bộ dịch bit chuyên dụng giúp CPU thực hiện nhân/chia lũy thừa của 2 nhanh hơn rất nhiều so với dùng thuật toán nhân số học.
- **Bộ giải mã & Bộ mã hóa (Decoders & Encoders):**
  - **Bộ giải mã (Decoder):** Chuyển đổi mã nhị phân $M$-bit (ví dụ: 101₂ = 5₁₀) thành dạng biểu diễn 1-of-$N$ (với $N = 2^M$ bit, trong đó chỉ duy nhất bit ở vị trí tương ứng mang giá trị 1, các bit còn lại là 0).
  - **Bộ mã hóa (Encoder):** Thực hiện thao tác đảo ngược, biến đổi tín hiệu 1-of-$N$ trở lại thành mã nhị phân.
- **Bộ dồn kênh & Bộ phân kênh (Multiplexers & Demultiplexers):**
  - **Bộ dồn kênh (Multiplexer - MUX):** Kết hợp một bộ giải mã với các cổng AND/OR để cho phép chọn 1 trong nhiều nguồn dữ liệu đầu vào truyền tới 1 đường ra duy nhất dựa trên mã tín hiệu điều khiển.
  - **Bộ phân kênh (Demultiplexer - DEMUX):** Thực hiện thao tác ngược lại, định tuyến 1 đường tín hiệu vào tới 1 trong nhiều đường ra.
  - Khi MUX và DEMUX cùng nối qua một đường dây chia sẻ chung, đường dây đó được gọi là **Bus**.
- **Bộ cộng (Adders):**
  - **Bộ cộng bán phần (Half Adder):** Ghép 1 cổng XOR (tính bit tổng *Sum*) và 1 cổng AND (tính bit nhớ *Carry*) để cộng 2 bit đầu vào khi chưa có bit nhớ chuyển đến.
  - **Bộ cộng toàn phần (Full Adder):** Ghép 2 bộ cộng bán phần và 1 cổng OR để cộng 2 bit dữ liệu ($X, Y$) cùng 1 bit nhớ từ cột trước ($C_{in}$), trả về bit tổng $S$ và bit nhớ đầu ra $C_{out}$.
  - **Ripple-Carry Adder:** Nối chuỗi $n$ bộ cộng toàn phần để tính tổng số nguyên $n$-bit (bit nhớ $C_{out}$ của cột này nối vào $C_{in}$ của cột kế tiếp), hoạt động với độ phức tạp thời gian $O(n)$.
  - **Carry-Save Adder:** Kỹ thuật tính tổng song song giúp giảm thời gian xuống $O(\log n)$, tốn nhiều diện tích silicon hơn nhưng mang lại hiệu năng cao hơn.
- **Bộ đảo dấu & Bộ trừ (Negators & Subtractors):**
  - Với chuẩn số nguyên bù hai (*Two's complement*), **Bộ đảo dấu (Negator)** tạo số âm bằng cách dùng các cổng NOT đảo toàn bộ bit của số dương rồi cộng thêm 1 qua bộ cộng.
  - **Bộ trừ (Subtractor)** được tạo ra bằng cách kết hợp bộ đảo dấu với bộ cộng ($a - b = a + (-b)$).

---

### 2. Từ Mạch tổ hợp đến Mạch tuần tự (From Combinatorial to Sequential Logic)

Mạch tổ hợp không thể lưu giữ thông tin. Để tạo ra bộ nhớ (*Memory*), kiến trúc máy tính cần đến đường dây phản hồi (*Feedback*) đưa tín hiệu đầu ra quay ngược trở lại làm đầu vào.

- **Thêm yếu tố thời gian ($t$) vào biểu thức Boole:** Trạng thái đầu ra tại thời điểm $t$ phụ thuộc vào đầu vào và trạng thái ở thời điểm trước đó $t-1$ (ví dụ: $Q_t = G \text{ OR } Q_{t-1}$).
- **Các mạch Flip-Flop:**
  - **SR Flip-Flop (Set-Reset):** Mạch lưu trữ 1 bit cơ bản được tạo từ 2 cổng vạn năng NAND. Khi tín hiệu $S$ (Set) lên 1 thì $Q=1$; khi $R$ (Reset) lên 1 thì $Q=0$.
  - **Clocked SR Flip-Flop:** Bổ sung cổng AND với tín hiệu xung nhịp (*Clock*) để mạch chỉ cập nhật trạng thái đúng vào thời điểm xung nhịp nhảy lên.
  - **D-type Flip-Flop:** Mạch lưu trữ 1 bit chuẩn được dùng phổ biến trong thực tế (khắc phục trạng thái không xác định của SR khi $S=R=1$). Khi có xung nhịp, giá trị trên đường dữ liệu $D$ sẽ được chốt và giữ nguyên ở đầu ra $Q$.

---

### 3. Các cỗ máy tuần tự nâng cao & Bộ nhớ RAM

- **Bộ đếm (Counters):** Mạch gồm chuỗi các D-type Flip-Flop nối với nhau sao cho đầu ra của cột này kích hoạt xung nhịp cho cột tiếp theo. Dùng để đếm số chu kỳ xung nhịp hoặc đếm các sự kiện tín hiệu.
- **Bộ tạo chuỗi (Sequencers):** Kết hợp bộ đếm với một bộ giải mã (*Decoder*) để kích hoạt lần lượt các thiết bị theo trình tự thời gian. Mạch tạo chuỗi này chính là nguyên lý cốt lõi để chế tạo Bộ điều khiển (*Control Unit - CU*) trong CPU.
- **Bộ nhớ truy xuất ngẫu nhiên (RAM - Random-Access Memory):**
  - Cho phép đọc và ghi dữ liệu tại bất kỳ địa chỉ nào với thời gian truy xuất nhanh và bình đẳng.
  - Được chế tạo từ ma trận các D-type Flip-Flop (mỗi Flip-Flop lưu 1 bit của từ dữ liệu/*word*), kết hợp với bộ giải mã địa chỉ (*Address Decoder*) cùng các đường chọn điều khiển Ghi/Đọc.
