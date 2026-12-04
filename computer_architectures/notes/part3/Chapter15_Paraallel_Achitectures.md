# **Chapter 15: Parallel Architectures** *(Kiến trúc tính toán song song &amp; GPU)*

### 1. Tại sao phải chuyển sang Tư duy Song song? (Serial vs. Parallel Thinking)

* **Sự kết thúc của Định luật Moore về Tốc độ xung nhịp**: Khi tốc độ xung nhịp CPU bị chạm trần ở mức ~3.5 GHz do giới hạn nhiệt năng (*Power Wall*), chúng ta không thể làm CPU tuần tự chạy nhanh hơn được nữa. Tuy nhiên, mật độ transistor vẫn tiếp tục tăng, buộc các nhà kiến trúc phải dùng lượng transistor dư thừa đó để thực hiện **tính toán song song**.
* **Nút thắt cổ chai tuần tự (Serial Bottleneck)**: Tư duy tuần tự giống như 1.000 người xếp hàng chờ duy nhất 1 công nhân xử lý xong công việc. Tư duy song song giải phóng 1.000 người đó, biến mỗi đơn vị thành một lõi xử lý chủ động tự truyền nhận dữ liệu cho nhau.

---

### 2. SIMD trên CPU (Single Instruction, Multiple Data)

Khái niệm **SIMD** nghĩa là dùng **1 lệnh duy nhất** để thực thi đồng thời trên **nhiều phần tử dữ liệu**.

* **Nguyên lý đóng gói dữ liệu**: Dữ liệu được đóng gói thành các đoạn nhỏ trong một thanh ghi cỡ lớn (*Vector Register*). Ví dụ: Một thanh ghi 64-bit có thể chia làm bốn đoạn 16-bit để tính toán đồng thời 4 số nguyên trong 1 chu kỳ xung nhịp.
* **Ứng dụng thực tế**: Cực kỳ phù hợp cho đồ họa 3D (toán ma trận/vector 4D), xử lý ảnh (RGB + Alpha), mã hóa video và tín hiệu âm thanh.
* **Sự phát triển của các tập lệnh SIMD trên x86**:
  * **MMX**: Tập lệnh SIMD đầu tiên trên x86 mở rộng các thanh ghi 64-bit cho số nguyên.
  * **SSE (Streaming SIMD Extensions)**: Bổ sung các thanh ghi vector 128-bit (`XMM0–XMM31`), hỗ trợ cả tính toán số thực dấu phẩy động cho game 3D.
  * **AVX (Advanced Vector Extensions)**: Mở rộng thanh ghi vector lên 256-bit (`YMM`) và 512-bit (`ZMM`).
  * **Tập lệnh chuyên dụng**: Tích hợp phần cứng mã hóa internet AES (`aesenc`) và các tập lệnh tăng tốc mạng nơ-ron AI như Intel **DL Boost** (`AVX512-VNNI`).

---

### 3. SIMD trên GPU & Lập trình Card đồ họa

GPU đã chuyển mình từ vi xử lý hiển thị hình ảnh đơn thuần thành **Cỗ máy tính toán song song tổng quát** chứa hàng ngàn lõi xử lý.

* **Kiến trúc phần cứng chuẩn Khronos**:
  * Một máy tính (**Host**) chứa các card GPU (**Compute Device**).
  * Mỗi GPU chứa nhiều khối tính toán (**Compute Unit - CU**). Mỗi CU chứa hàng loạt phần tử xử lý (**Processing Element - PE**) chia sẻ chung một bộ điều khiển và Program Counter để thực thi SIMD thực sự.
* **Khái niệm Lập trình GPU (Nvidia PTX & CUDA)**:
  * **Kernel**: Đoạn chương trình nhỏ do người dùng viết để thực thi đồng thời trên hàng ngàn dữ liệu.
  * **Work-item & Work-group**: Work-item là một luồng thực thi trên 1 PE; Work-group là tập hợp các work-item chạy song song.
  * **Xử lý rẽ nhánh (`IF/ELSE`) trên GPU**: Rẽ nhánh phá vỡ tính đồng bộ của SIMD. GPU xử lý bằng kỹ thuật **Masking** (chèn lệnh rỗng `NOP` cho các luồng không thỏa điều kiện) hoặc chia thành các nhóm nhỏ **Subgroups/Warps** và đồng bộ lại tại điểm rào cản (**Barrier**).
  * **Ngôn ngữ & Trình dịch**: Mã assembly ảo **PTX** (*Parallel Thread Execution*) của Nvidia dịch ra mã máy **SASS**; các ngôn ngữ bậc cao gồm **CUDA**, **OpenCL** và chuẩn trung gian mở **SPIR-V** (Vulkan).

---

### 4. MIMD (Multiple Instruction, Multiple Data)

MIMD cho phép **nhiều chương trình khác nhau** thực thi đồng thời trên **nhiều tập dữ liệu khác nhau**.

* **MIMD trên 1 CPU (VLIW)**: *Very Long Instruction Word* — đóng gói nhiều phép tính hoàn toàn khác nhau vào trong 1 từ lệnh siêu dài.
* **MIMD Bộ nhớ chia sẻ (Shared-Memory MIMD / Multicore)**:
  * Nhiều lõi CPU (**Cores**) nằm trên cùng một chip silicon cùng truy xuất vào một không gian địa chỉ RAM chung.
  * Yêu cầu cơ chế duy trì tính đồng nhất bộ nhớ đệm (**Cache Coherence**) phức tạp giữa các lõi.
* **Kiến trúc NUMA (Non-Uniform Memory Access)**:
  * Sử dụng trong các siêu máy tính (như **AMD Frontier** - siêu máy tính đạt ngưỡng Exaflop).
  * Tốc độ truy xuất bộ nhớ phụ thuộc vào khoảng cách vật lý giữa lõi CPU và ô nhớ RAM.
* **Tính toán phân tán (Distributed Computing)**:
  * **Cluster Computing**: Kết nối nhiều máy tính thông thường qua mạng tốc độ cao (như Beowulf cluster).
  * **Grid Computing / SPMD**: Chạy cùng một chương trình trên các máy tính độc lập với dữ liệu khác nhau (như mạng lưới máy chủ CERN).
  * **Decentralized Computing**: Tính toán phi tập trung huy động tài nguyên rảnh rỗi của hàng triệu máy tính cá nhân qua internet (như dự án **SETI@home** hay Bitcoin).

---

### 5. Tính toán song song không dùng lệnh (Instructionless Parallelism)

Đây là đỉnh cao của tính toán song song khi loại bỏ hoàn toàn chu trình Fetch-Decode-Execute tuần tự của CPU:

* **Kiến trúc Dataflow (Dòng dữ liệu)**: Dữ liệu chảy liên tục qua các đường nối giữa các mạch phần cứng thực thi thời gian thực (như các thiết bị xử lý tín hiệu âm thanh hay chip ASIC/FPGA).
*
