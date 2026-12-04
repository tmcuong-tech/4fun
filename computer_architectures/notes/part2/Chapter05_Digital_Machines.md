# **Chapter 5: Digital Logic** *(Mạch logic số)*

# 1. Claude Shannon & Phát minh ra Cổng Logic (Claude Shannon and Logic Gates)

- **Bối cảnh lịch sử:** Đến năm 1936, các tổng đài điện thoại tự động đối mặt với sự bùng nổ mạng lưới dây nối và nhóm công tắc vô cùng phức tạp.
- **Luận văn thạc sĩ vĩ đại của Claude Shannon (1936):** Shannon đã đưa ra hai cải tiến thay đổi ngành kiến trúc máy tính mãi mãi:
  - **Khái niệm Cổng Logic (Logic Gate):** Trừu tượng hóa một nhóm công tắc thành một cổng nhận các tín hiệu nhị phân đầu vào và tạo đầu ra nhị phân với cùng mức năng lượng/mã hóa. Việc bổ sung nguồn điện bên ngoài giúp bù đắp năng lượng tiêu hao do nhiệt, cho phép nối hàng loạt cổng logic liên tiếp mà không bị sụt áp hay nhiễu tín hiệu.
  - **Ánh xạ mạch chuyển mạch sang Đại số Boole:** Shannon chứng minh mọi phép tính toán đều có thể thực hiện bằng cách kết hợp các cổng logic cơ bản (AND, OR, NOT) và ánh xạ chúng lên lý thuyết đại số do George Boole phát minh từ 100 năm trước đó (1836) để rút gọn mạch.

---

# 2. Các Cổng Logic Cơ Bản & Cổng Vạn Năng (Logic Gates & Universal Gates)

- **Các cổng logic 1 hoặc 2 đầu vào tiêu chuẩn:** AND, OR, NOT (bộ đảo), XOR (*Exclusive OR* - chỉ đúng khi đúng 1 trong 2 đầu vào), NOR (phủ định của OR) và NAND (phủ định của AND).
- **Bảng chân lý (Truth Table):** Liệt kê tất cả các kết hợp trạng thái đầu vào và kết quả đầu ra tương ứng để mô tả hoàn toàn chức năng của một cổng logic.
- **Cổng vạn năng (Universal Gates):** Shannon chứng minh rằng chỉ cần dùng một loại cổng duy nhất là NAND (hoặc NOR), ta có thể tái tạo lại toàn bộ các cổng logic khác (NOT, AND, OR) và xây dựng bất kỳ cỗ máy tính toán nào. Lợi ích vô cùng to lớn là các nhà sản xuất chip vi mạch chỉ cần tập trung chế tạo duy nhất một loại cổng trên phiến silicon.

---

# 3. Tự chế tạo Cổng Logic từ Transistor & Vi mạch IC

- **Tại sao không thể dùng 1 transistor đơn lẻ làm cổng AND?** Vì transistor bị tiêu hao một phần năng lượng thành nhiệt nên điện áp đầu ra bị suy giảm, không thể dùng trực tiếp làm đầu vào cho cổng tiếp theo.
- **Cổng CMOS NAND:** Trong các vi mạch hiện đại, cổng NAND được chế tạo từ 4 transistor (2 p-type và 2 n-type) kết nối với nguồn điện ngoài để luôn giữ điện áp chuẩn.
- **Dòng chip IC TTL 7400 kinh điển:** Xuất hiện từ thập niên 1960, mỗi chip chứa một vài cổng logic cùng loại (ví dụ: chip 7400 chứa 4 cổng NAND, chip 7486 chứa 4 cổng XOR). Người học có thể mua các chip 7400 này cùng breadboard để tự nối dây lắp ráp mạch logic hoặc CPU.

---

# 4. Đại số Boole & Rút gọn mạch logic (Boolean Logic & Simplification)

- **Quy đổi logic sang đại số:** Coi Đúng (True/1) như số 1, Sai (False/0) như số 0; thay phép AND bằng phép nhân nhị phân ($AB$), phép OR bằng phép cộng nhị phân ($A+B$), và phép NOT bằng ký hiệu gạch ngang ($\bar{A}$).
- **Các luật đại số quan trọng:** Luật giao hoán, kết hợp, phân phối, luật De Morgan ($\overline{AB} = \bar{A} + \bar{B}$), và luật hấp thụ ($A + AB = A$).
- **Hai phương pháp kiểm tra tính tương đương của 2 mạch logic:**
  - **Model checking:** Lập bảng chân lý cho cả hai vế công thức và so sánh từng dòng.
  - **Chứng minh bằng quy tắc đại số (Proof):** Dùng các định luật đại số Boole để biến đổi vế này thành vế kia.
- **Ứng dụng rút gọn mạch:** Chuyển sơ đồ cổng logic thành công thức Boole $\rightarrow$ dùng đại số Boole để rút gọn $\rightarrow$ vẽ lại thành mạch logic mới nhỏ hơn. Mạch ít cổng logic hơn sẽ dùng ít transistor hơn, giảm chi phí sản xuất và tiết kiệm điện năng.

---

# 5. Triển khai Mạch Logic lên Phần cứng (Laying Out Digital Logic)

Có nhiều cấp độ triển khai thiết kế logic ra thực tế:

- **Nối dây thủ công trên Breadboard với chip 7400:** Phù hợp cho thử nghiệm nhỏ.
- **Quang khắc vi mạch chuyên dụng (ASIC / Photolithography):** Tạo ra phần cứng nhỏ nhất và nhanh nhất, nhưng chi phí làm bộ mặt nạ (*masks*) rất đắt đỏ (~5 triệu USD).
- **Mảng Logic Lập trình được (PLA - Programmable Logic Array):** Chip sản xuất hàng loạt chứa sẵn ma trận cổng AND và OR nối với các cầu chì (*fuses*). Kỹ sư chỉ cần "đốt" các cầu chì không cần thiết để tạo ra mạch mong muốn.
- **FPGA (Field Programmable Gate Array):** Thay vì đốt cầu chì cố định 1 lần như PLA, FPGA dùng các công tắc điện tử linh hoạt nối các khối logic tiêu chuẩn (*Logic Blocks*). Người thiết kế có thể nạp/ghi lại sơ đồ mạch nhiều lần qua phần mềm với chi phí rất rẻ (chỉ từ 30 USD).
