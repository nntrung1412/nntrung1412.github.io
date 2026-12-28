# Thư viện Sáng tạo

Website quản lý thư viện: biên mục, mượn – trả, phạt quá hạn, chatbot AI.
Địa chỉ: https://nntrung1412.github.io

Môn học: Công nghệ phần mềm - Lớp ECMP101_B01.
Giảng viên hướng dẫn: Nguyễn Hữu Trung.
Nhóm sinh viên thực hiện: Nguyễn Ngọc Trung - 2510002664; Lê Thanh Phong - 2310060086.

## Cập nhật dữ liệu cho mọi người
1. Mở website, vào Quản trị, đăng nhập bằng tài khoản quản trị viên, chọn Thiết lập website, bấm Tải data.json.
2. Trên GitHub vào repository, chọn Add file, Upload files, thả data.json để ghi đè, rồi Commit changes.
3. Đợi 1–2 phút, tải lại trang. Trình duyệt đã từng mở site sẽ ưu tiên dữ liệu lưu cục bộ; bấm Nhập data.json hoặc xóa dữ liệu trang để nhận bản mới.

## Chatbot AI thật
Đặt URL proxy vào biến AI_ENDPOINT trong index.html. Không đưa API key vào repository.

## Dữ liệu cá nhân
- data.json (công khai) chỉ gồm thiết lập và danh mục sách.
- Thông tin bạn đọc (họ tên, ngày sinh, CMND/CCCD) và phiếu mượn chỉ lưu trên trình duyệt thủ thư. KHÔNG đưa file sao lưu riêng tư lên GitHub.
- Số CMND/CCCD được mã hóa SHA-256 và chỉ hiển thị 3 số cuối.

## Đọc sách ngay trên website
- Các file sách nằm trong thư mục `books/` (UTF-8, định dạng .txt). Nguồn: Project Gutenberg (bản sao từ GITenberg, giữ nguyên phần giấy phép) và Khu đọc mở (CC0, phạm vi công cộng tại Việt Nam).
- Thêm sách mới: chỉ dùng sách thuộc phạm vi công cộng hoặc có giấy phép cho phép. Tải file .txt lên thư mục `books/`, vào Quản trị, Biên mục, nhập đường dẫn `books/ten-file.txt` vào ô "File sách trong website", rồi tải data.json mới đưa lên GitHub.
- Mỗi sách có link chia sẻ dạng `https://nntrung1412.github.io/#doc-B013`.

## Phạt quá hạn và liên hệ đóng phạt
- Vào Quản trị, Thiết lập website, nhập tên người quản lý, điện thoại, email và hình thức nộp phạt. Thông tin này hiển thị công khai ở mục Phạt quá hạn.
- Bạn đọc đang giữ sách quá hạn hoặc còn nợ phạt bị tạm dừng mượn. Khi nhận trả sách muộn, thủ thư chọn đã thu tiền hay chưa; nếu chưa, dùng nút Thu phạt sau khi bạn đọc nộp tiền.


## Tài khoản quản trị

- Khu quản trị chỉ có hai tài khoản: `ngoctrung` (Nguyễn Ngọc Trung) và `thanhphong` (Lê Thanh Phong). Không có mã PIN dùng chung.
- Mật khẩu không nằm trong mã nguồn. File chỉ chứa mã băm PBKDF2-SHA256 (210.000 vòng, mỗi tài khoản một salt riêng) trong mảng `ADMINS` ở đầu phần script của `index.html`.
- Đổi mật khẩu: đăng nhập, vào Thiết lập website, mục "Đổi mật khẩu quản trị viên", nhập mật khẩu mới để lấy dòng mã băm, rồi thay dòng tương ứng trong `ADMINS` và commit lên GitHub.
- Đăng nhập sai 5 lần sẽ bị khóa 5 phút trên trình duyệt đó. Phiên đăng nhập hết hạn khi đóng tab.
- Giới hạn: web tĩnh không có máy chủ, nên lớp đăng nhập chạy trên trình duyệt. Nó ngăn người dùng thường vào giao diện quản trị, nhưng không thay thế được xác thực phía máy chủ. Muốn bảo mật thật cần Firebase hoặc Supabase.

## Tài liệu sơ đồ

Xem thư mục [docs/](docs/README.md): sơ đồ Mermaid, Graphviz và mã nguồn.

Trang sơ đồ Mermaid: [docs.html](docs.html)

## Quy trình Git và Jira

- Công việc quản lý trên Jira, mã dạng `TVST-số`. Tên nhánh, commit và pull request đều có mã này.
- `main`: bản đang chạy, mỗi bản có tag. `develop`: nơi gộp tính năng.
- Tính năng: tách nhánh `TVST-số-mô-tả` từ `develop`, mở pull request vào `develop`.
- Phát hành: nhánh `release/...` tách từ `develop`, gộp vào `main` và `develop`.
- Sửa lỗi gấp: tách nhánh từ `main`, gộp vào cả `main` và `develop`.
- Các thay đổi: xem [CHANGELOG.md](CHANGELOG.md).

## Kiểm thử

Cần Python và Playwright (`pip install playwright`, `playwright install chromium`). Chạy từng tệp:

```
python tests/test_muon_trung.py
python tests/test_sao_luu.py
python tests/test_sap_den_han.py
```
