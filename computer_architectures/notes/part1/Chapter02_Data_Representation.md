# **Chapter 2: Data Representation** *(Biểu diễn dữ liệu)*

# 1. Lịch sử biểu diễn dữ liệu (A Brief History of Data Representation)

- **Từ thẻ đếm đến con số:** Con người ban đầu dùng vết khắc trên xương (*Tally sticks*) hoặc các thẻ đất sét niêm phong trong cối (*Bulla* của người Sumerian) để ghi chép và lưu trữ thông tin giao dịch.
- **Sự phát triển chữ số:** Chuyển từ chữ số La Mã, chữ số Ai Cập sang chữ số Tô Châu (*Suzhou Chinese* - dựa trên bàn tính) và hệ chữ số Ả Rập.
- **Mối liên hệ Khoa học máy tính & Toán học:** Toán học chấp nhận các con số như một khái niệm trừu tượng, còn Khoa học máy tính nghiên cứu cách biểu diễn đối tượng và xây dựng thuật toán/phần cứng dựa trên những biểu diễn đó.

---

# 2. Các hệ đếm hiện đại trong máy tính (Modern Number Systems)

| Hệ đếm | Cơ số (Base) | Tập ký hiệu / Đặc điểm | Ứng dụng & Lợi ích trong máy tính |
|---|---|---|---|
| **Thập phân (Decimal)** | 10 | 0 đến 9 | Dùng cho giao diện con người |
| **Nhị phân (Binary)** | 2 | 0 và 1 (bit) | Tương ứng với điện áp thấp (0V/Ground) và điện áp cao (5V/3.3V). Phép dịch bit (*Binary Shift*) giúp nhân/chia cho $2^n$ rất nhanh |
| **Thập lục phân (Hexadecimal)** | 16 | 0-9 và a-f (tiền tố `0x`) | Mỗi chữ số Hex tương ứng chính xác với 4 bit nhị phân (1 *Nybble*). Dùng hiển thị địa chỉ bộ nhớ hoặc đọc/sửa tập tin nhị phân trong Hex Editors |
| **Cơ số 256 (Byte)** | 256 | Ghép cặp 2 chữ số Hex (ví dụ: `2D 4F`) | 1 Byte = 8 bit, là đơn vị tính toán và lưu trữ cơ bản |

**Chuyển đổi cơ số:**
- Đổi sang thập phân: tính tổng các lũy thừa của cơ số.
- Đổi từ thập phân sang cơ số khác: chia lấy phần dư liên tiếp.

---

# 3. Biểu diễn các dạng số phức tạp

## Số tự nhiên (Natural Numbers - $\mathbb{N}$)
Biểu diễn bằng dãy bit nhị phân hoặc hệ thống 1-of-N (chỉ 1 đèn/mạch bật sáng).

## Số nguyên âm (Integers - $\mathbb{Z}$)
- **Signed magnitude:** Dùng 1 bit làm bit dấu, gây khó khăn cho phần cứng do có hai số 0 (+0 và -0).
- **One's complement (Bù một):** Đảo toàn bộ các bit của số dương.
- **Two's complement (Bù hai):** Lấy Bù một rồi cộng thêm 1. Giúp mạch cộng/trừ trong ALU được thiết kế cực kỳ đơn giản nên được dùng phổ biến trên hầu hết máy tính hiện đại.

## Số điểm cố định (Fixed Point)
Cố định vị trí dấu chấm thập phân để tách phần nguyên và phần phân số, biểu diễn bằng cặp số nguyên.

## Số điểm động (Floating Point) & Chuẩn IEEE 754
- Gồm phần **Mantissa** (định trị) và **Exponent** (mũ).
- **Chuẩn IEEE 754:** Ví dụ chuẩn 64-bit dùng 53 bit cho Mantissa và 11 bit cho Exponent. Hỗ trợ các giá trị đặc biệt như *Infinity* (vô cực) và *NaN* (Not a Number - khi chia 0/0).

## Computable Reals (Số thực tính được)
Khái niệm trong khoa học máy tính đại diện cho mọi số thực có thể biểu diễn bằng một chương trình máy tính có độ dài hữu hạn.

---

# 4. Biểu diễn Văn bản, Đa phương tiện & Cấu trúc dữ liệu

## Văn bản (Text)
- **ASCII:** Chuẩn 7-bit (128 ký tự) lưu chữ cái Latinh, con số và mã điều khiển (Line feed - 10, Carriage return - 13, Null - 0). Kế thừa thiết kế bit thứ 8 bằng 0 để mở rộng sau này.
- **Unicode (UTF-8, UTF-16, UTF-32):** UTF-8 là định dạng độ dài linh hoạt (1 đến 4 byte) mở rộng từ ASCII, hỗ trợ hơn 1 triệu ký tự bao gồm tất cả ngôn ngữ trên thế giới, ký tự cổ, ký tự toán học và Emoji.

## Hình ảnh & Đa phương tiện
- **Ảnh mảng 2D (Pixels):** Ảnh xám dùng mảng 2D chứa các giá trị 8-bit (256 mức xám). Ảnh màu phối hợp 3 kênh RGB hoặc 4 kênh RGBA (thêm kênh Alpha thể hiện độ trong suốt, tạo thành màu 32-bit).
- **Âm thanh & Video:** Số hóa sóng âm theo chu kỳ (*Sampling rate*); nếu tín hiệu vượt mức giới hạn sẽ bị hiện tượng xén tiếng (*Clipping*). Video kết hợp hình ảnh và âm thanh trong các định dạng container như Ogg hay MP4.

## Cấu trúc dữ liệu & Chuỗi hóa (Serialization)
Chuyển đổi các đối tượng (Object/Struct) thành một chuỗi bit tuyến tính tuần tự để lưu vào bộ nhớ.

---

# 5. Đơn vị đo lường dữ liệu (Measuring Data)

- **Đơn vị cơ bản:** Bit (b) và Byte (B).
- **Sự khác biệt giữa Tiền tố SI và Tiền tố Nhị phân (IEC):**
  - **Tiền tố SI (cơ số 10):** Kilo ($10^3 = 1.000$), Mega ($10^6$), Giga ($10^9$).
  - **Tiền tố IEC (cơ số 2):** Kibi (KiB = $2^{10} = 1.024$), Mebi (MiB = $2^{20}$), Gibi (GiB = $2^{30}$).
