# Chapter 01: Basic Concepts and Computer Evolution

---

## Kiến trúc máy tính và Tổ chức máy tính
*(Computer Architecture and Computer Organization)*

### Kiến trúc máy tính (Computer Architecture)
- Là các thuộc tính hệ thống mà **lập trình viên có thể nhìn thấy**, hay nói cách khác là những thuộc tính ảnh hưởng trực tiếp đến việc thực thi logic của một chương trình (**Program**).
- Thường được gọi là **Kiến trúc tập lệnh** (**Instruction Set Architecture - ISA**).
- Gồm: tập lệnh (Instruction set), số bit biểu diễn các kiểu dữ liệu, I/O, kỹ thuật định địa chỉ bộ nhớ.

### Tổ chức máy tính (Computer Organization)
- Là các đơn vị vận hành phần cứng và các kết nối hiện thực hóa đặc tả của kiến trúc.
- Gồm: các chi tiết phần cứng **ẩn đối với lập trình viên**, ví dụ như tín hiệu điều khiển, giao diện kết nối giữa máy tính và thiết bị ngoại vi, công nghệ bộ nhớ được sử dụng.

---

## Cấu trúc và Chức năng của Máy tính
*(Structure and Function)*

### Bốn chức năng cơ bản của máy tính (Function)
1. **Data processing**: Thực hiện các phép toán số học và logic trên dữ liệu.
2. **Data storage**: Lưu tạm dữ liệu đang xử lý (ngắn hạn) cũng như lưu trữ tệp tin lâu dài (dài hạn).
3. **Data movement**: Trao đổi dữ liệu với môi trường bên ngoài thông qua các thiết bị I/O (I/O Peripherals), hoặc truyền dữ liệu qua khoảng cách xa (Data communication).
4. **Control**: Đơn vị điều khiển quản lý tài nguyên máy tính và điều phối hoạt động của các thành phần chức năng theo các lệnh của chương trình.

### Cấu trúc cấp cao của Máy tính (Structure)

#### 1. Bốn thành phần chính của một máy tính
- **CPU (Central Processing Unit)**: Điều khiển hoạt động của máy tính và xử lý dữ liệu.
- **Main Memory**: Lưu dữ liệu (**Data**) và chương trình (**Program**).
- **I/O**: Trao đổi dữ liệu giữa máy tính và môi trường bên ngoài.
- **System Interconnection**: Cơ chế giao tiếp giữa CPU, Main Memory và I/O (thường là **System Bus**).

#### 2. Bốn thành phần chính bên trong CPU
- **Control Unit**: Điều khiển toàn bộ hoạt động của CPU.
- **ALU (Arithmetic and Logic Unit)**: Thực hiện các phép tính số học và logic.
- **Registers**: Bộ nhớ nội bộ tốc độ cao bên trong CPU.
- **CPU Interconnection**: Đường truyền kết nối giữa Control Unit, ALU và Registers.

#### 3. Multicore Computer
- **CPU/Processor**: Mảnh silicon vật lý chứa một hoặc nhiều nhân (core).
- **Core**: Một đơn vị xử lý riêng biệt trên chip, chứa đầy đủ instruction logic, ALU, load/store logic và các bộ đệm (cache) L1/L2 đi kèm.

---

## Mô hình máy tính IAS và Kiến trúc von Neumann
*(The IAS Computer and von Neumann Architecture)*

### Ba nguyên lý cốt lõi của kiến trúc von Neumann
1. **Data and Instructions** được lưu chung trong một bộ nhớ đọc-ghi duy nhất.
2. Bộ nhớ được định địa chỉ theo vị trí, không phụ thuộc vào loại dữ liệu bên trong.
3. **Sequential execution**: Các lệnh được thực hiện tuần tự từ lệnh này sang lệnh kế tiếp, trừ khi có lệnh rẽ nhánh thay đổi luồng.

### Cấu trúc máy tính IAS (thế hệ thứ nhất - đèn chân không)
- **Main Memory**: Gồm 4,096 vị trí lưu trữ (từ nhớ - words), mỗi từ dài 40 bits. Mỗi từ nhớ có thể chứa một số 40-bit hoặc 2 lệnh 20-bit (lệnh trái và lệnh phải).
- **Cấu trúc lệnh IAS (20 bits)**: gồm **8 bits Opcode** để chỉ định phép tính và **12 bits địa chỉ** để chỉ định 1 trong 4,096 vị trí bộ nhớ.
- **Các thanh ghi chính trong IAS**:
  - **MAR (Memory Address Register)**: Chứa địa chỉ bộ nhớ sắp được đọc/ghi.
  - **MBR (Memory Buffer Register)**: Chứa dữ liệu vừa đọc từ bộ nhớ hoặc chuẩn bị ghi vào bộ nhớ.
  - **PC (Program Counter)**: Chứa địa chỉ của cặp lệnh tiếp theo sẽ được nạp từ bộ nhớ.
  - **IR (Instruction Register)**: Chứa opcode 8-bit của lệnh đang được thực thi.
  - **IBR (Instruction Buffer Register)**: Bộ đệm tạm thời chứa lệnh bên phải của từ nhớ.
  - **AC (Accumulator) và MQ (Multiply-Quotient)**: Các thanh ghi tạm thời chứa toán hạng và kết quả tính toán của ALU.

---

## Linh kiện phần cứng, Sự tiến hóa và Định luật Moore
*(Gates, Memory Cells, Chips and Moore's Law)*

### Hai linh kiện số cơ bản
- **Gate**: Thiết bị thực thi hàm Boolean đơn giản (như AND, OR, NOT) để kiểm soát luồng dữ liệu.
- **Memory Cell**: Thiết bị có khả năng duy trì một trong hai trạng thái ổn định (0 hoặc 1) để lưu 1 bit dữ liệu.

### Các thế hệ máy tính và Vi mạch tích hợp (IC)
- **Thế hệ 1**: Sử dụng **đèn chân không (Vacuum tubes)**.
- **Thế hệ 2**: Sử dụng **bóng bán dẫn (Transistors)**.
- **Thế hệ 3 trở đi**: Sử dụng **vi mạch tích hợp (Integrated Circuits - IC)** trên các phiến silicon (chips).
  - **SSI (Small-Scale Integration)**: Mật độ tích hợp nhỏ.
  - **MSI, LSI, VLSI, ULSI**: Mật độ tích hợp tăng từ hàng trăm lên hàng triệu/hàng tỷ transistor trên một chip.

### Định luật Moore (Moore's Law)
- Do Gordon Moore (đồng sáng lập Intel) đưa ra từ năm 1965: **số lượng transistor tích hợp trên một vi mạch tăng gấp đôi sau mỗi 18 - 24 tháng**.
- Định luật này thúc đẩy tốc độ xử lý tăng vọt và chi phí máy tính giảm đáng kể qua nhiều thập kỷ.

---

## Các dòng kiến trúc tiêu biểu và Hệ thống nhúng
*(x86, ARM & Embedded Systems)*

### Kiến trúc Intel x86
- Đại diện điển hình cho triết lý thiết kế **CISC (Complex Instruction Set Computer - Máy tính tập lệnh phức tạp)**.
- Tiến hóa liên tục qua nhiều thập kỷ, tích hợp các kỹ thuật tiên tiến từ máy tính lớn (Mainframe) như Pipelining, Superscalar và Đa nhân (Multicore).

### Kiến trúc ARM
- Đại diện điển hình cho triết lý thiết kế **RISC (Reduced Instruction Set Computer - Máy tính tập lệnh thu gọn)**.
- Chiếm ưu thế trong các thiết bị di động (điện thoại, máy tính bảng) và hệ thống nhúng nhờ tối ưu hóa tiêu thụ điện năng.

### Hệ thống nhúng (Embedded Systems)
- Là sự kết hợp giữa linh kiện điện tử và phần mềm bên trong một sản phẩm chuyên dụng (ô tô, máy giặt, thiết bị y tế, cảm biến IoT), khác với máy tính đa năng (Desktop/Laptop).
- Thường sử dụng **vi điều khiển (Microcontrollers)** tích hợp sẵn CPU, bộ nhớ và các cổng I/O trên cùng một chip.
