# **Chapter 4: Switches** *(Công tắc &amp; Linh kiện bán dẫn)*

# 1. Hệ thống định hướng (Directional Systems) & Diode

Một công tắc hoạt động dựa trên một hệ thống có tính định hướng (chỉ cho phép dòng năng lượng/hạt di chuyển theo một chiều). Việc duy trì tính một chiều này luôn đòi hỏi phải tiêu tốn năng lượng và tỏa nhiệt ra môi trường.

- **Van nước một chiều (Water Valve):** Khi áp lực nước đi theo chiều thuận (*forward-bias*), van sẽ bị đẩy mở để dòng nước chảy qua. Khi áp lực nước đi theo chiều ngược (*reverse-bias*), van bị ép chặt vào vách ngăn và chặn dòng nước lại.
- **Diode nhiệt / Đèn chân không (Heat Diode):** Gồm cực catốt (*cathode*), cực anốt (*anode*) và dây đốt nóng (*heater*) đặt trong bóng thủy tinh rút chân không. Khi được đốt nóng và đặt điện áp chiều thuận, electron nhận năng lượng nhiệt để bay từ catốt sang anốt. Ở chiều ngược, electron không đủ năng lượng để thoát khỏi anốt nên dòng điện bị chặn.
- **Diode bán dẫn tiếp giáp p-n (p-n Junction Diode):**
  - **Cơ sở bán dẫn:** Nguyên tử Silicon (số hiệu 14) có 4 electron ở lớp ngoài cùng. Pha tạp chất (*doping*) tạo ra vùng n (thừa electron) và vùng p (thiếu electron / có lỗ trống).
  - **Vùng suy giảm (Depletion zone):** Tại tiếp giáp giữa 2 vùng, các electron thừa tự động tràn sang lấp đầy lỗ trống, tạo thành một lớp cách điện ổn định ở trạng thái năng lượng thấp gọi là vùng suy giảm.
  - **Phân cực thuận/ngược:** Đặt điện áp chiều thuận sẽ bơm năng lượng giúp electron vượt qua vùng suy giảm để dẫn điện. Đặt điện áp chiều ngược sẽ làm vùng suy giảm mở rộng ra, tiếp tục ngăn cản dòng điện. Trong Diode phát quang (LED), năng lượng giải phóng khi electron rơi vào trạng thái năng lượng thấp hơn sẽ phát ra ánh sáng nhìn thấy.

---

# 2. Sự phát triển của Công tắc (Switching) & Transistor

Bằng cách dùng một dòng điện nhỏ để đóng/mở một dòng điện lớn hơn, chúng ta tạo ra công tắc điện tử.

- **Công tắc đèn chân không (Vacuum Tube Switch / Triode):** Bổ sung thêm một lưới kim loại (*Grid*) vào giữa catốt và anốt. Đưa electron vào lưới làm nó tích điện âm và đẩy lùi dòng electron từ catốt sang anốt, giúp ngắt mạch. Đây là công tắc dùng trong các máy tính thời kỳ đầu như ENIAC nhưng dễ hỏng và tỏa nhiệt lớn.
- **Transistor lưỡng cực p-n-p (BJT):** Ghép hai tiếp giáp p-n đối đầu nhau với cực Base (vùng n) ở giữa cực Emitter và cực Collector. Bơm electron vào chân Base sẽ mở hai tiếp giáp p-n, cho phép dòng chính chạy từ Emitter sang Collector.
- **Transistor hiệu ứng trường (Field-Effect Transistors - FET / MOSFET):**
  - **Cải tiến cốt lõi:** Bọc chân Base/Gate bằng một lớp cách điện (như Silicon Oxide - $\text{SiO}_2$).
  - **Lợi ích:** Điện trường xuyên qua lớp cách điện để đẩy/hút electron mà không làm thất thoát electron vào cực Collector. Việc này giúp giảm hao phí năng lượng, ít tỏa nhiệt và hoạt động nhanh hơn rất nhiều.

---

# 3. Tín hiệu xung nhịp (Clocks)

- Tín hiệu Clock là một sóng vuông bật/tắt liên tục theo chu kỳ, đóng vai trò đồng bộ hóa các hoạt động trong hệ thống mạch tuần tự (*sequential logic*) của CPU.
- Các bộ dao động xung nhịp tốc độ cao được chế tạo từ tinh thể thạch anh (*Quartz crystals*) nhờ đặc tính áp điện (*piezoelectric*).

---

# 4. Quy trình chế tạo Transistor & Mạch tích hợp (Fabrication)

- **Từ cát đến Chip:** Silicon tinh khiết được đúc thành thỏi (*ingots*), cắt thành các lát mỏng (*wafers*), và trên mỗi wafer sẽ chế tạo hàng ngàn chip bán dẫn nhỏ.
- **Quang khắc (Photolithography):** Dùng các tấm mặt nạ (*masks*) để chiếu năng lượng và cấy các nguyên tử tạp chất vào bề mặt silicon theo từng lớp.
- **Công nghệ CMOS:** Kết hợp cả transistor p-type và n-type. Quy trình CMOS hiện đại có thể dùng hàng trăm lớp mặt nạ với các dây dẫn bằng đồng xếp chồng 3D. Một nhà máy chế tạo chip (*fab*) có chi phí xây dựng lên tới hàng tỷ USD.

---

# 5. Định luật Moore & Bức tường công suất (Power Wall)

- **Định luật Moore:** Mật độ transistor trên một đơn vị diện tích silicon tăng gấp đôi sau mỗi khoảng 2 năm.
- **Bức tường công suất (Power Wall):** Công suất tiêu thụ và lượng nhiệt tỏa ra tỉ lệ thuận với tốc độ xung nhịp theo công thức $P = C \cdot V^2 \cdot f$.
- Khi xung nhịp CPU tăng lên mức khoảng 3.5 GHz, lượng nhiệt tỏa ra quá lớn không thể tản kịp hiệu quả. Do đó, "Định luật Moore về tốc độ xung nhịp" đã dừng lại, buộc các nhà kiến trúc máy tính phải chuyển sang thiết kế CPU đa lõi (*Multicore*) và xử lý song song.
