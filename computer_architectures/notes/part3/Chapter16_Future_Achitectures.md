# **Chapter 16: Future Architectures** *(Kiến trúc tương lai: Quang học, DNA, Lượng tử)*

### 1. Kỷ nguyên Hoàng kim Mới & Phần cứng Mã nguồn mở

- **Bình dân hóa thiết kế Chip:** Nhờ tập lệnh mã nguồn mở RISC-V, các bộ mô phỏng như BOOM, ngôn ngữ Chisel và board FPGA giá rẻ, việc thiết kế vi xử lý không còn là đặc quyền riêng của các tập đoàn công nghệ lớn.
- **Kiến trúc chuyên biệt cho miền ứng dụng (Domain-Specific Architectures):** Xu hướng phát triển các vi mạch tăng tốc tùy chỉnh (như GPU, NPU/TPU) tiếp tục bùng nổ nhằm tối ưu hóa riêng cho từng thuật toán như Trí tuệ nhân tạo hay Mật mã học.
- **Phần cứng minh bạch:** Trào lưu phần cứng mã nguồn mở giúp loại bỏ mối lo ngại về các cửa sau (*backdoors*) hay các hệ điều hành ẩn bên trong vi xử lý thương mại.

---

### 2. Giới hạn Nguyên tử & Khối Silicon 3D

- **Rào cản nguyên tử của Định luật Moore:** Dự báo đến khoảng năm 2060, mật độ transistor silicon sẽ chạm ngưỡng kích thước nguyên tử, nơi các hiệu ứng lượng tử gây ra sự bất định về vị trí electron. Các vật liệu mới như ống nano carbon hay graphene (với các transistor kích thước nguyên tử carbon chạy nhanh gấp hàng triệu lần) đang được thử nghiệm.
- **Kiến trúc Silicon 3D:** Thay vì xếp transistor trên mặt phẳng 2D, các vi chip tương lai được chồng xếp theo hình khối 3D để thu ngắn chiều dài dây dẫn. Thách thức lớn nhất của khối chip 3D là bài toán cấp năng lượng và tản nhiệt cho các tầng nằm sâu bên trong.
- **Lưu trữ Bền vững 10.000 năm:** Trong khi các phương tiện lưu trữ hiện đại (HDD, SSD, băng từ) bị suy thoái trong vòng 100 năm, các công nghệ mới như M-disc, đĩa nickel hay khắc nanostructure bằng laser trong khối thủy tinh 3D hứa hẹn lưu trữ hàng trăm TB dữ liệu bền vững từ 10.000 năm đến hàng tỷ năm.

---

### 3. Kiến trúc Quang học (Optical Architectures)

- **Tính chất của Photon:** Ánh sáng (photon) di chuyển với tốc độ cực đại của vũ trụ, có băng thông cao và tiêu tốn cực kỳ ít năng lượng so với dòng electron di chuyển trong dây đồng.
- **Nút thắt tương tác:** Vì photon là hạt boson nên chúng không tự đâm vào nhau để tạo thành công tắc đóng/mở trực tiếp như electron. Do đó, các công tắc quang học đòi hỏi các vi mạch lai Quang - Điện tử (*Electro-optical hybrids*).
- **Bộ tương quan Quang học (Optical Correlator / Hệ thống 4f):**
  - Sử dụng hiện tượng nhiễu xạ ánh sáng qua thấu kính để tính toán Phép biến đổi Fourier nhanh (DFT) trong thời gian $O(1)$ ở tốc độ ánh sáng.
  - Bằng cách kết hợp Bộ điều chế ánh sáng không gian (SLM) và cảm biến ảnh CMOS, hệ thống 4f cho phép thực hiện phép tính tích chập (*Convolution*) cực nhanh, giúp tăng tốc tối đa cho các Mạng nơ-ron Tích chập (CNN) trong xử lý ảnh và video.

---

### 4. Kiến trúc ADN & Sinh học Tổng hợp (DNA Computing)

- **Tính toán bằng Phản ứng Hóa sinh:** Chuỗi ADN (gồm 4 ký hiệu A, T, C, G) có thể dùng để mã hóa dữ liệu số và thực thi tính toán sinh học. Một ly dung dịch ADN nhỏ chứa nhiều phân tử hơn toàn bộ số bit dữ liệu của cả thế giới cộng lại.
- **Giải bài toán NP-hard bằng PCR:** Phản ứng chuỗi PCR (*Polymerase Chain Reaction*) đóng vai trò như một thuật toán tìm kiếm song song khổng lồ. Bằng cách tạo ra vô số chuỗi đại diện cho các nghiệm ứng viên, PCR tự động sao chép và nhân bản nghiệm đúng với tốc độ mũ, giúp giải quyết các bài toán độ phức tạp NP-hard (như Bài toán Người du lịch - *Traveling Salesperson*).

---

### 5. Kiến trúc Thần kinh & Vi mạch Vỏ não (Neural Architectures)

- **So sánh Sinh học & Điện tử:** Kênh ion (*Ion channels*) tương ứng với Transistor; tế bào Nơ-ron tương ứng với Cổng logic; tín hiệu hóa học qua synapse tương ứng với Dây dẫn đồng.
- **Vi mạch Cột vỏ não (Cortical Columns):** Khác với máy tính có hàng ngàn loại mạch đơn giản khác nhau, vỏ não người được cấu tạo từ các cấu trúc hình trụ lặp đi lặp lại gọi là Cột vỏ não (đường kính ~20 µm, gồm 6 lớp nơ-ron). Việc giải mã hoàn toàn mô hình tính toán của vi mạch vỏ não là một trong những sứ mệnh lớn nhất của khoa học thế kỷ 21 nhằm tạo ra các kiến trúc máy tính học tập như não người.

---

### 6. Kiến trúc Lượng tử (Quantum Architectures)

- **Bit lượng tử (Qubit):** Không chỉ nhận giá trị 0 hoặc 1 cố định như bit cổ điển, Qubit tồn tại ở trạng thái Chồng lắp (*Superposition*) — là sự kết hợp xác suất của cả 0 và 1 cùng lúc.
- **Sức mạnh tính toán song song qua các thế giới:** Một thanh ghi lượng tử $N$-qubit có thể lưu trữ và tính toán đồng thời trên $2^N$ trạng thái song song.
- **Trạng thái Vướng víu (Entanglement):** Các qubit trong thanh ghi liên kết chặt chẽ với nhau, thay đổi trạng thái của một qubit sẽ lập tức ảnh hưởng đến các qubit còn lại.
- **Thách thức Decoherence:** Hiện tượng mất tính đồng bộ do nhiễu môi trường xung quanh là rào cản lớn nhất khiến các qubit bị sụp đổ trạng thái lượng tử về bit cổ điển.
- **Thuật toán Lượng tử (như Grover):** Sử dụng cơ chế triệt tiêu sóng để làm triệt tiêu các thế giới chứa kết quả sai và khuếch đại xác suất xuất hiện của thế giới chứa kết quả đúng khi đo đạc.

---

### 7. Vượt trên Lượng tử: Kiến trúc Vật lý Tương lai (Future Physics)

- **Máy tính dựa trên Lý thuyết Trường Lượng tử (QFT):** Khai thác sự tương tác của các hạt cơ bản trong Mô hình Chuẩn (như hạt Higgs) để tính toán.
- **Siêu tính toán (Hypercomputation) & Lý thuyết Tương đối:** Sử dụng sự cong vênh của không-thời gian (lỗ sâu/*wormholes*) để tạo ra các vòng lặp thời gian kín (*Closed timelike curves*), cho phép giải quyết những bài toán không thể giải được trên máy tính Turing truyền thống (như Bài toán Dừng - *Halting Problem*).
