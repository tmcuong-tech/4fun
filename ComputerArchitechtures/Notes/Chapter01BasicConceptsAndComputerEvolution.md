<<<<<<< HEAD
**Chapter 01 Basic Concepts and Computer Evolution**

---

# **Kiến trúc máy tính và tổ chức máy tính**

* Kiến trúc máy tính (**Compute Architectures**)
  * Là thuộc tính hệ thống mà **lập trình viên có thể nhìn thấy**, hay gọi các khác là những thuộc tính có ảnh hưởng trực tiếp đén việc thực thi logic của một chương trình.
  * Thường được gọi là **Kiến trúc tập lệnh** (**Instruction Set Architecture - ISA**)
  * Gồm: Tập lệnh (Instruction set), số lượng bit biểu diễn dạng dữ liệu, I/O, kỹ thật định địa chỉ bộ nhớ.

* Tổ chức máy tính (**Computer Organization**)
  * Là đơn vị vận hành phần cứng và kết nối và thực hiện các đặc tả của kiến trúc.
  * Gồm: Các chi tiết phàn cứng **ẩn đối với lập trình viên**, ví dụ như tín hiệu điều khiển, giao diện kết nối giũa máy tính và thiết bị ngoại vi, công nghệ bộ nhớ được sử dụng.

---

# Cấu trúc và Chức năng của Máy tính

||||||| parent of 934ceed (added chapter1 computer architecture)
=======
# **Chapter 01 Basic Concepts and Computer Evolution**

---

## Kiến trúc máy tính và tổ chức máy tính**
*(Computer Architecture and Computer Organization)*

### Kiến trúc máy tính (Compute Architectures)
  - Là thuộc tính hệ thống mà **lập trình viên có thể nhìn thấy**, hay gọi các khác là những thuộc tính có ảnh hưởng trực tiếp đến việc thực thi logic của một chương trình (**Program**).
  - Thường được gọi là **Kiến trúc tập lệnh** (**Instruction Set Architecture - ISA**)
  - Gồm: Tập lệnh (Instruction set), số lượng bit biểu diễn dạng dữ liệu, I/O, kỹ thật định địa chỉ bộ nhớ.

### Tổ chức máy tính (Computer Organization)
  - Là đơn vị vận hành phần cứng và kết nối và thực hiện các đặc tả của kiến trúc.
  - Gồm: Các chi tiết phàn cứng **ẩn đối với lập trình viên**, ví dụ như tín hiệu điều khiển, giao diện kết nối giũa máy tính và thiết bị ngoại vi, công nghệ bộ nhớ được sử dụng.

---

## Cấu trúc và Chức năng của Máy tính
*(Structure and Function)*

### Bốn chức năng cơ bản của máy tính (Function)
- 1. **Data processing** :  Thực hiện phép toán số học và logic trên data.
- 2. **Data Storage** : Lưu tạm dữ liệu đang xử lý (ngắn hạn) cũng như lưu trữ tệp tin lâu dài (dài hạn)
- 3. **Data movement** : Trao đổi Data qua lại với môi trường bên ngoài thông qua các thiết bị I/O (I/O Peripherals) hoặc truyền Data qua khoảng cách xa (Data communication)
- 4. **Control** : Đơn vị điều khiển quản lý tài nguyên máy tính và dieuf phối hoạt dộng của các thành phần chức năng theo các lệnh của chương trình.

### Cấu trúc cấp cao của Máy tính (Structure)
#### 1. Bốn thành phần cấu trúc chính của một Máy tính (Computer)
  - **CPU - Central Processing Unit** : Điều khiển hoạt động của máy tính và xử lý Data
  - **Main Memory** : Lưu dữ liệu (**Data**) và chương trình (**Program**)
  - **I/O** : Trao đổi Data giữa máy tính và môi trường bên ngoài
  - **System Interconnection** : Cơ chế cung cấp sự giao tiếp giữa CPU, Main Memory và I/O (thường là **System Bus**)

#### 2. Bốn thành phần cấu trúc chính bên trong CPU
- **Control Unit** : Điều khiển toàn bộ hoạt động của CPU
- **ALU - Arithmetic and Logic Unit** : Thực hiện các phép tính toán số học và logic
- **Registers** : Bộ nhớ nội bộ tốc độ cao bên trong CPU
- **CPU Interconnection** : Đường truyền kết nối giữa CPU, ALU và Registers

#### 3. Multicore Computer
- **CPU/Processor** : Mảnh silicon vật lý chứa một hoặc nhiều nhân vật lý
- **Core** : Một đơn vị xử lý riêng biệt trên chip, chứa đầy đủ logic lệnh (Instructure logic), ALU, Load/store logic và các bộ thệm L1/2 đính kèm

---

## Mô hình Máy tính IAS và Các Nguyên lý von Neumann
*(The IAS Computer and von Neumann Architecture)*

### Ba nguyên lý cốt lỗi của cấu trúc von Neumann
- 1. **Data and Instructions** : được lưu trữ chung trong bộ nhớ đọc-ghi duy nhất
- 2. Bộ nhớ được định địa theo vị trí, không phụ thuộc vào loại Data bên trong
- 3. **Sequential execution** : Các lệnh được thực hiện tuần tự từ lệnh này sang lệnh kế tiếp, trừ khi có lệnh rẽ nhánh thay đổi luồng.

### Cấu trúc Máy tính IAS (Máy tính thế hệ thứ nhất - Đèn chân không)
- **Main Memory** : Gồm 4,096 vị trí lưu trữ (từ nhớ - words), mỗi từ có độ dài 40 bits. Mỗi từ nhớ có thể chứa một số 40-bit hoặc chứa 2 lệnh 20-bit (Lệnh trái và Lệnh phải)
- Cấu trúc **Lệnh IAS** (20 bits): Gồm **8 bits Mã thao tác (Opcode)** để chỉ định phép tính và 12 bits Địa chỉ để chỉ định 1 trong 4,096 vị trí bộ nhớ
- Các thanh ghi chính trong IAS:
  - **MAR (Memory Address Register)** : Chứa địa chỉ bộ nhớ sắp được đọc/ghi
  - **MBR (Memory Buffer Register)** : Chứa Data vừa đọc từ bộ nhớ hoặc chuẩn bị ghi vào bộ nhớ
  - **PC (Program Register)** : chứa địa chỉ của cặp lệnh tiếp theo sẽ được nạp vào bộ nhớ
  - **IR (Instruction Register)** : Chứa mã opcode 8-bit của lệnh đang được thực thi
  - **IBR (Instruction Buffer Register)** : Bộ đệm tạm thời chứa lệnh bên phải của từ nhớ
  - **AC (Accumulator) and MQ (Multiply-Quotient)** : Các thanh ghhi tạm thời dùng chứa toán hạng và kết quả tính toàn của ALU

---

## Linh kiện Phần cứng, Sự Tiến hóa và Định luật Moore
*(Gates, Memory Cells, Chips and Moore's Law)*

### Hai linh kiện số cơ bản
- **Gate** : Thiết bị thực thi hàm Boolean đơn giản (như AND, OR, NOT) để kiểm soát luồng Data
- **Memory Cell** : Thiết bị có khả năng duy trì một trong hai trạng thái ổn định (0 hoặc 1) để lưu trữ 1 bit Data

### Các thiết bị Máy tính vaf Vi mạch tích hợp (IC)
- **Thế hệ 1** : Sử dụng **Đèn chân không (Vacuum tubes)**
- **Thế hẹ 2** : Sử dụng **Bóng bán đẫn (Transistors)**
- **Thế hệ 3 trở đi** : Sử dụng **Vi mạch tích hợp (Intergrated Circuits - IC)** trên các phiến Silicon (Chips)
  - **SSI (Smalll-Scale Integration)** : Mật độ tích hợp nhỏ
  - **MSI, LSI, VLSI, ULSI** : Mật độ tích hợp tăng từ hàng trăm lên hàng triệu/hàng tỷ transistor trên một chip

### Định luật Moore (Moore's Law)
- Được đưa ra bởi Gordon Moore (đồng sáng lập Intel) vào năm 1965: **Số lượng transistor có thể tích hợp trên một vi mạch sẽ tăng gấp đôi sau mỗi 18 - 24 tháng**. Định luật này đã thúc đẩy tốc độ xử lý tăng vọt và chi phí máy tính giảm đáng kể qua nhiều thập kỷ

---

## Các Dòng Kiến trúc Tiêu biểu và Hệ thống Nhúng
*(x86, ARM &amp; Embedded Systems)*

### Kiến trúc Intel x86
  * Đại diện điển hình cho triết lý thiết kế **Máy tính Tập lệnh Phức tạp (CISC - Complex Instruction Set Computer)**.
  * Tiến hóa liên tục qua nhiều thập kỷ, tích hợp các kỹ thuật tiên tiến từ máy tính lớn (Mainframe) như Pipelining, Superscalar, và Đa nhân (Multicore).
### Kiến trúc ARM
  * Đại diện điển hình cho triết lý thiết kế **Máy tính Tập lệnh Thu gọn (RISC - Reduced Instruction Set Computer)**.
  * Chiếm ưu thế tuyệt đối trong các thiết bị di động (điện thoại, máy tính bảng) và hệ thống nhúng nhờ tối ưu hóa tiêu thụ điện năng.
### Hệ thống Nhúng (Embedded Systems)
  * Là việc kết hợp linh kiện điện tử và phần mềm bên trong một sản phẩm chuyên dụng (ô tô, máy giặt, thiết bị y tế, cảm biến IoT), khác với máy tính đa năng (Desktop/Laptop). Thường sử dụng các **Vi điều khiển (Microcontrollers)** tích hợp sẵn CPU, bộ nhớ và các cổng I/O trên cùng một chip.
>>>>>>> 934ceed (added chapter1 computer architecture)
