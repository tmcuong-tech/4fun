# **Chapter 7: Digital CPU Design** *(Thiết kế CPU số)*

### 1. Giao diện lập trình viên & Tập lệnh Manchester Baby

Theo kiến trúc Von Neumann, cỗ máy Manchester Baby lưu trữ cả mã lệnh và dữ liệu chung trong cùng một không gian bộ nhớ RAM. Mỗi ô nhớ của Baby có độ dài **32-bit**.

Tập lệnh của Baby rất tinh giản, chỉ bao gồm **7 lệnh cơ bản**:

* **HLT (Halt)**: Dừng CPU và bật đèn báo hiệu đã hoàn thành công việc.
* **LDN (Load Negated)**: Nạp giá trị **đã bị đảo dấu (negated)** từ địa chỉ RAM chỉ định vào thanh ghi Tích lũy (Accumulator). *(Đây là một đặc thù/quirk nổi tiếng của Baby do giới hạn phần cứng thời đó, khiến việc nạp số `10` sẽ biến thành `-10` trong CPU.)*
* **STO (Store)**: Lưu kết quả từ Accumulator ra ô nhớ RAM chỉ định.
* **SUB (Subtract)**: Trừ giá trị tại ô nhớ RAM chỉ định khỏi giá trị đang có trong Accumulator.
* **JMP (Jump)**: Nhảy gián tiếp (*Indirect jump*) tới dòng lệnh ghi trong địa chỉ RAM chỉ định.
* **JRP (Jump Relative)**: Nhảy tương đối, tiến hoặc lùi một số dòng lệnh.
* **SKN (Skip Next)**: Rẽ nhánh có điều kiện — kiểm tra nếu giá trị trong Accumulator **nhỏ hơn 0 (`< 0`)** thì bỏ qua lệnh kế tiếp.

**Trình hợp dịch (Assembler):** Tự động dịch các chuỗi ký tự Assembly dễ đọc (ASCII) thành mã máy nhị phân 32-bit. Trong mã máy 32-bit của Baby, 13 bit thấp chứa tham số (**Operand** - địa chỉ ô nhớ) và 3 bit tiếp theo chứa mã thao tác (**Opcode**). Bản thân nhà toán học **Alan Turing** cũng từng trực tiếp viết một chương trình chia số nguyên dài bằng tập lệnh này cho máy Baby.

---

### 2. Các cấu trúc bên trong CPU (Internal Subcomponents)

CPU số được lắp ráp hoàn toàn từ các cỗ máy đơn giản đã học ở Chương 6:

* **Các Thanh ghi (Registers)**: Xây dựng từ mảng các Flip-Flop loại D 32-bit.
  * **User Register (Thanh ghi người dùng)**: Dùng kiến trúc **Accumulator (Acc)** — chỉ có duy nhất 1 thanh ghi người dùng để chứa dữ liệu tính toán.
  * **Internal Registers (Thanh ghi nội bộ)**: Gồm **Program Counter (PC)** (lưu địa chỉ dòng lệnh hiện tại) và **Instruction Register (IR)** (lưu bản sao mã máy của lệnh vừa lấy về).
* **Bộ luận lý số học (ALU)**: Gồm các mạch số học (Bộ cộng, Bộ trừ, Bộ nhân, Bộ chia) kết nối với các bộ dồn kênh MUX. Đầu ra của ALU được đưa qua một mạch so sánh (**Comparator**) để tạo ra **Cờ trạng thái (Status Flag)** kiểm tra xem kết quả có bằng 0 hay bị âm hay không.
* **Bộ điều khiển (CU - Control Unit)**: Đóng vai trò như "nhạc trưởng", gồm một bộ đếm (Counter 3-bit) và bộ giải mã (Decoder) tạo thành **Bộ tạo chuỗi (Sequencer)**. Bộ tạo chuỗi này kết nối với các bộ dồn kênh MUX để đóng/mở tạm thời các đường dây truyền dữ liệu giữa RAM, IR, PC và ALU theo đúng nhịp xung nhịp (*Clock ticks*). Kỹ thuật dùng ký hiệu **Tunnels** được sử dụng để nối các đường điều khiển mà không làm rối sơ đồ mạch.

---

### 3. Chu trình hoạt động: Fetch – Decode – Execute

Bộ điều khiển (CU) phát ra các tín hiệu theo chu kỳ đếm từ tick `0` đến tick `7` để điều khiển chu trình thực thi:

1. **Fetch (Lấy lệnh - Ticks 1 & 2)**:
   * `t1`: Đưa địa chỉ từ thanh ghi `PC` sang đường địa chỉ của RAM (`RAM_A <- PC`).
   * `t2`: Nạp dữ liệu mã máy từ RAM vào thanh ghi `IR` (`IR <- RAM_Dout`).
2. **Decode (Giải mã - Tick 2)**:
   * Tách 3 bit Opcode từ `IR` đưa vào Bộ giải mã để kích hoạt duy nhất 1 đường tín hiệu đại diện cho lệnh đó (`LDN`, `STO`, `SUB`, `JMP`, `SKN`...).
   * Tách 13 bit Operand để chuẩn bị làm địa chỉ RAM cho giai đoạn thực thi.
3. **Execute (Thực thi - Ticks 3, 4, 5)**:
   * **Lệnh LDN**: `t3`: Nối Operand vào địa chỉ RAM; `t4`: Đảo bit giá trị trả về từ RAM rồi nạp vào Accumulator (`Acc <- -RAM_Dout`).
   * **Lệnh STO**: `t3`: Nối Operand vào địa chỉ RAM và ghi dữ liệu từ Accumulator ra RAM (`RAM_Din <- Acc`).
   * **Lệnh SUB**: `t3`: Đọc dữ liệu RAM tại địa chỉ Operand; `t4`: Lấy Accumulator trừ cho dữ liệu vừa đọc rồi ghi đè lại vào Accumulator (`Acc <- Acc - RAM_Dout`).
   * **Điều khiển luồng (JMP/SKN)**: Mặc định ở `t0`, `PC` tự động tăng 1 (`PC <- PC + 1`). Nếu gặp lệnh `SKN` và giá trị Accumulator `< 0`, `PC` sẽ được cộng thêm 1 lần nữa ở `t5` để nhảy qua lệnh kế tiếp.

---

### 4. Mô tả bằng Ngôn ngữ chuyển thanh ghi (RTL)

Toàn bộ cỗ máy CPU số hoàn chỉnh của Manchester Baby có thể được tóm tắt bằng tập hợp các quy tắc **RTL (Register Transfer Language)** như sau:

```
t0: PC <- PC + 1
t1: RAM_A <- PC
t2: IR <- RAM_Dout
t3, LDN: RAM_A <- IR[operand]
t3, STO: RAM_A <- IR[operand]
t3, STO: RAM_Din <- Acc
t3, SUB: RAM_A <- IR[operand]
t4, SUB: Acc <- Acc - RAM_Dout
t4, LDN: Acc <- -RAM_Dout
t4, JMP: RAM_A <- IR[operand]
t4, JRP: RAM_A <- IR[operand]
t5, SKN, (Acc < 0): PC <- PC + 1
t5, JMP: PC <- RAM_Dout
t5, JRP: PC <- PC + RAM_Dout
```
