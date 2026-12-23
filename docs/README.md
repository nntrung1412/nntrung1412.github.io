# Tài liệu sơ đồ

Xem trực tiếp trên website: `docs.html`.

Sơ đồ của đề tài được vẽ bằng mã nguồn nên có thể sửa và vẽ lại. Công cụ: **Mermaid** (GitHub hiển thị trực tiếp bên dưới), **Graphviz (DOT)** và **Matplotlib**.

| Thư mục | Nội dung |
|---|---|
| `mermaid/` | Mã nguồn Mermaid (`.mmd`) |
| `graphviz/` | Mã nguồn Graphviz (`.dot`) và Matplotlib (`.py`) |
| `images/` | Ảnh PNG đã dựng |

## Trạng thái phiên đăng nhập quản trị

```mermaid
stateDiagram-v2
    direction TB
    [*] --> ChuaDangNhap
    ChuaDangNhap --> DaDangNhap: đúng tài khoản và mật khẩu
    ChuaDangNhap --> ChuaDangNhap: sai (đếm số lần sai)
    ChuaDangNhap --> BiKhoa5Phut: sai 5 lần liên tiếp
    BiKhoa5Phut --> ChuaDangNhap: hết 5 phút
    DaDangNhap --> ChuaDangNhap: bấm Đăng xuất
    DaDangNhap --> [*]: đóng tab (hết phiên)
```

## Tuần tự đăng nhập quản trị

```mermaid
sequenceDiagram
    actor TT as Thủ thư
    participant F as Form đăng nhập
    participant A as Xác thực (trình duyệt)
    participant S as sessionStorage
    TT->>F: nhập tài khoản, mật khẩu
    F->>A: kiemTra(taiKhoan, matKhau)
    A->>A: tính PBKDF2-SHA256 (210000 vòng, muối riêng)
    alt hash khớp
        A->>S: lưu phiên quản trị
        A-->>F: thành công
        F-->>TT: mở Khu quản trị
    else sai
        A->>S: tăng số lần sai
        A-->>F: thất bại (khóa 5 phút nếu sai 5 lần)
        F-->>TT: báo lỗi đăng nhập
    end
```

## Quy trình đưa website lên GitHub Pages

```mermaid
flowchart TD
    A[Sửa index.html, data.json, books/] --> B[Commit và push lên GitHub]
    B --> C[GitHub Pages dựng trang]
    C --> D{HTTPS đã bật?}
    D -- Có --> E[Website chạy tại nntrung1412.github.io]
    D -- Chưa --> F[Bật Enforce HTTPS trong Settings] --> C
    E --> G[Bạn đọc mở bằng trình duyệt]
    G --> H[(localStorage lưu bạn đọc, phiếu mượn)]
```

Vẽ lại ảnh: `npm i @mermaid-js/mermaid-cli` rồi `npx mmdc -i mermaid/login_state.mmd -o images/login_state.png`; với Graphviz: `dot -Tpng graphviz/class_access.dot -o images/class_access.png`.
