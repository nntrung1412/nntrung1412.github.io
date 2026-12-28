"""Phần dùng chung cho các ca kiểm thử (Playwright, chạy trên máy cục bộ)."""
import functools, http.server, pathlib, threading
from playwright.sync_api import sync_playwright

GOC = pathlib.Path(__file__).resolve().parent.parent


class Lang(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def chay(*cac_ca):
    """Mở website, chạy từng ca trên một phiên trình duyệt sạch."""
    may = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Lang, directory=str(GOC)))
    threading.Thread(target=may.serve_forever, daemon=True).start()
    dia_chi = f"http://127.0.0.1:{may.server_port}/"
    hong = 0
    with sync_playwright() as p:
        trinh_duyet = p.chromium.launch()
        for ca in cac_ca:
            phien = trinh_duyet.new_context(timezone_id="Asia/Ho_Chi_Minh")
            phien.route("**/*", lambda r: r.continue_() if r.request.url.startswith(("http://127.0.0.1", "blob:")) else r.abort())
            trang = phien.new_page()
            loi = []
            trang.on("pageerror", lambda e: loi.append(str(e)))
            trang.goto(dia_chi)
            trang.wait_for_function("typeof S !== 'undefined' && S && S.books.length > 0")
            try:
                ca(trang)
                assert not loi, f"Lỗi JavaScript: {loi}"
                print("ĐẠT ", ca.__doc__)
            except AssertionError as e:
                hong += 1
                print("HỎNG", ca.__doc__, "|", e)
            phien.close()
        trinh_duyet.close()
    may.shutdown()
    raise SystemExit(1 if hong else 0)
