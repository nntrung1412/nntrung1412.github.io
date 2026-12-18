# Quản lý thư viện

Website quản lý thư viện: biên mục, mượn – trả, phạt quá hạn, chatbot AI.
Địa chỉ: https://nntrung1412.github.io

Giảng viên hướng dẫn: Nguyễn Hữu Trung.
Nhóm sinh viên thực hiện: Nguyễn Ngọc Trung - 2510002664; Lê Thanh Phong - 2310060086.

## Cập nhật dữ liệu cho mọi người
1. Mở website, vào Quản trị, nhập PIN, chọn Thiết lập website, bấm Tải data.json.
2. Trên GitHub vào repository, chọn Add file, Upload files, thả data.json để ghi đè, rồi Commit changes.
3. Đợi 1–2 phút, tải lại trang. Trình duyệt đã từng mở site sẽ ưu tiên dữ liệu lưu cục bộ; bấm Nhập data.json hoặc xóa dữ liệu trang để nhận bản mới.

## Chatbot AI thật
Đặt URL proxy vào biến AI_ENDPOINT trong index.html. Không đưa API key vào repository.

## Dữ liệu cá nhân
- data.json (công khai) chỉ gồm thiết lập và danh mục sách.
- Thông tin bạn đọc (họ tên, ngày sinh, CMND/CCCD) và phiếu mượn chỉ lưu trên trình duyệt thủ thư. KHÔNG đưa file sao lưu riêng tư lên GitHub.
- Số CMND/CCCD được mã hóa SHA-256 và chỉ hiển thị 3 số cuối.
