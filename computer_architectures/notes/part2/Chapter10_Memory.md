# **Chapter 10: Memory** *(Hệ thống bộ nhớ)*

### 1. Mô hình phân cấp bộ nhớ (The Memory Hierarchy)

Do sự đánh đổi giữa tốc độ, dung lượng và chi phí sản xuất, không thể có một loại bộ nhớ vừa cực nhanh, vừa cực lớn lại vừa rẻ. Hệ thống máy tính sắp xếp bộ nhớ theo hình kim tự tháp gồm 6 tầng:

- **Thanh ghi (Registers):** Nằm trực tiếp bên trong CPU, dung lượng vài KB, tốc độ nhanh nhất.
- **Bộ nhớ đệm (Cache):** Nằm ngay sát CPU, lưu bản sao của bộ nhớ chính, dung lượng vài MB.
- **Bộ nhớ chính (Primary Memory):** Gồm RAM và ROM, CPU có thể truy xuất trực tiếp qua tập lệnh LOAD/STORE.
- **Bộ nhớ thứ cấp (Secondary Memory):** Ổ cứng (HDD, SSD), đĩa quang; CPU truy xuất gián tiếp thông qua các khối I/O.
- **Bộ nhớ tam cấp (Tertiary Memory):** Các cỗ máy Jukebox rô-bốt tự động gắp/thay băng từ hoặc đĩa mà không cần con người.
- **Bộ nhớ ngoại tuyến (Offline Memory):** Các thiết bị tháo rời (Băng từ, thẻ nhớ, USB) cần con người can thiệp vật lý để kết nối.

**Khái niệm Máy tính Church:** Một máy tính vạn năng tiêu chuẩn cần có khả năng mở rộng không gian lưu trữ không giới hạn thông qua bộ nhớ thứ cấp và tam cấp.

---

### 2. Bộ nhớ chính & Các công nghệ RAM / ROM

Bộ nhớ chính lưu trữ chương trình và dữ liệu trong cùng một không gian địa chỉ (kiến trúc Von Neumann).

- **SRAM (Static RAM):**
  - Được chế tạo từ các Flip-Flop (khoảng 4 đến 6 transistor cho mỗi bit).
  - Tốc độ cực nhanh, trạng thái ổn định không cần nạp lại điện tích, nhưng rất đắt tiền. Dùng chủ yếu để làm bộ nhớ Cache.
- **DRAM (Dynamic RAM):**
  - Mỗi bit gồm 1 transistor + 1 tụ điện (*capacitor*). Giá thành rẻ và mật độ ô nhớ rất cao.
  - **Đặc tính "Dynamic":** Tụ điện bị rò rỉ điện theo thời gian và thao tác đọc sẽ làm xả tụ điện, do đó DRAM phải được nạp lại điện tích (*Refresh*) định kỳ (khoảng mỗi 64 ms).
  - Dữ liệu được tổ chức dưới dạng mảng 2D (Hàng - *Row* và Cột - *Column*).
  - **Lỗ hổng Rowhammer:** Tấn công cấp phần cứng xảy ra khi các tụ điện DRAM quá nhỏ và xếp quá dày, việc đọc/ghi liên tục một hàng có thể gây rò rỉ điện áp và lật bit ở hàng lân cận.
  - **ECC-RAM:** Bộ nhớ tích hợp chip kiểm tra lỗi tự động giúp sửa các lỗi lật bit do nhiễu hoặc tia vũ trụ (*cosmic rays*) gây ra.
- **Sự tiến hóa của ROM & Firmware:**
  - **Mask ROM (MROM):** Nạp dữ liệu cố định ngay từ khâu quang khắc sản xuất, không thể sửa đổi.
  - **PROM:** Cho phép người dùng ghi dữ liệu 1 lần duy nhất bằng cách đốt các cầu chì.
  - **EPROM:** Xóa toàn bộ dữ liệu bằng cách chiếu tia cực tím (UV) qua cửa sổ thạch anh trên chip để nạp lại.
  - **EEPROM:** Cho phép xóa và nạp lại hoàn toàn bằng tín hiệu điện tích hợp sẵn.
  - **Flash Memory:** Bản cải tiến của EEPROM cho phép xóa và ghi theo từng khối (*block-wise*) linh hoạt, làm nền tảng cho thẻ nhớ, USB và ổ cứng SSD.

---

### 3. Bộ nhớ đệm (Caches) & Chính sách quản lý

Cache là tầng SRAM tốc độ cao nằm giữa các thanh ghi CPU và DRAM chậm hơn nhằm xóa bỏ nút thắt cổ chai hiệu năng.

- **Nguyên lý địa phương (Principle of Locality):**
  - **Temporal locality (Địa phương thời gian):** Dữ liệu vừa truy xuất có xu hướng sẽ được dùng lại sớm.
  - **Spatial locality (Địa phương không gian):** Các dữ liệu nằm gần ô nhớ vừa truy xuất có khả năng cao sẽ được truy xuất tiếp theo.
- **Cấu trúc Dòng Cache (Cache Line):** Gồm **Tag** (địa chỉ nhận diện), **Block** (khối dữ liệu) và **Dirty bit** (cờ báo dữ liệu đã bị thay đổi).
- **Chính sách đọc Cache (Read Policies):**
  - **Direct Mapped (Ánh xạ trực tiếp):** Mỗi địa chỉ RAM được ánh xạ cố định vào duy nhất 1 dòng Cache qua hàm Hash. Mạch đơn giản, rẻ nhưng dễ bị tranh chấp dòng.
  - **Fully Associative (Liên kết hoàn toàn):** Dữ liệu có thể nằm ở bất kỳ dòng Cache nào. Cần bộ so sánh song song đắt tiền cho tất cả các dòng.
  - **Set Associative (Liên kết theo tập hợp):** Dung hòa hai phương pháp; ánh xạ địa chỉ vào một "tập hợp" dòng Cache, sau đó so sánh song song trong tập hợp đó.
- **Chính sách ghi Cache (Write Policies):**
  - **Write-Back:** Chỉ ghi dữ liệu từ Cache về RAM khi dòng Cache đó bị ghi đè/thay thế (*victimized*).
  - **Write-Through:** Tự động cập nhật liên tục dữ liệu thay đổi từ Cache về RAM ở chế độ chạy nền.
- **Phân tách Cache L1:** Ở cấp độ L1, người ta chia làm 2 vùng Cache riêng biệt: Instruction Cache (chứa mã lệnh) và Data Cache (chứa dữ liệu) để tăng tốc đường ống xử lý.

---

# 4. Bộ nhớ thứ cấp, Tam cấp & Ngoại tuyến (Secondary, Tertiary & Offline Memory)

- **Băng từ (Tapes) & Băng LTO:** Lưu trữ dữ liệu tuần tự 1D. Băng LTO (*Linear Tape Open*) được dùng rộng rãi để sao lưu dự phòng lâu dài cho doanh nghiệp.
- **Đĩa từ (Disks - Floppy & HDD):** Định dạng dữ liệu 2D gồm các đường tròn đồng tâm (*Tracks*), chia thành các *Sectors* và gom thành các *Clusters*. Tốc độ truy xuất phụ thuộc vào thời gian định vị đầu đọc (*Seek time*) và độ trễ quay của đĩa (*Rotational delay*).
- **Đĩa quang (Optical Discs):** Đọc các vết lõm (*pits*) trên đĩa bằng tia laser. Tiến hóa qua các thế hệ: CD (laser hồng ngoại 780 nm) $\rightarrow$ DVD (laser đỏ 650 nm) $\rightarrow$ Blu-ray (laser xanh 405 nm).
- **Ổ cứng thể rắn (SSD):** Sử dụng chip nhớ Flash, không có bộ phận chuyển động cơ khí, truy xuất ngẫu nhiên thực sự và độ bền cao.
- **Trung tâm dữ liệu (Data Centers):** Các nhà kho chứa hàng trăm ngàn thiết bị lưu trữ kết hợp nhiều tầng phân cấp bộ nhớ để phục vụ điện toán đám mây.
