# Bật tính năng quên mật khẩu qua email (Firebase)

Website tĩnh không tự gửi được email, nên dùng Firebase Authentication (miễn phí) để gửi thư đặt lại mật khẩu.

1. Vào https://console.firebase.google.com, tạo dự án mới (tắt Google Analytics cũng được).
2. **Build → Authentication → Get started → Sign-in method → Email/Password → Enable**.
3. **Authentication → Users → Add user**: thêm email của từng quản trị viên kèm một mật khẩu tạm (sau đó mỗi người tự đổi trong Khu quản trị, hoặc bấm "Quên mật khẩu?").
4. **Project settings (biểu tượng bánh răng) → General → Web API Key**: sao chép khóa này.
5. Mở `index.html`, dán khóa vào `const FIREBASE_API_KEY = "...";` và điền email của `thanhphong` trong `ADMIN_EMAILS`, rồi tải lên GitHub.
6. Nên giới hạn khóa theo tên miền: Google Cloud Console → APIs & Services → Credentials → khóa trình duyệt → Application restrictions: HTTP referrers → `https://nntrung1412.github.io/*`.
7. Tùy chọn: Authentication → Templates → Password reset để đổi tiêu đề và nội dung thư sang tiếng Việt.

Khi `FIREBASE_API_KEY` còn để trống, website dùng mật khẩu cục bộ như trước. Tài khoản đã có email và đã bật Firebase thì chỉ đăng nhập bằng mật khẩu Firebase (mật khẩu mặc định cũ không còn dùng được).

Lưu ý: Firebase chỉ xác thực mật khẩu. Khu quản trị vẫn là giao diện chạy trên trình duyệt, dữ liệu thư viện lưu ở localStorage, nên đây không phải bảo mật cấp máy chủ.
