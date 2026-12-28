"""Nhắc sao lưu khi quá 7 ngày chưa xuất tệp riêng tư."""
from chung import chay

DAT = "n => { S.lastBak = n === null ? undefined : iso(addDays(new Date(), -n)); renderBackup(); return [!document.querySelector('#bakNote').classList.contains('hide'), document.querySelector('#bakNote').textContent]; }"


def ca1(t):
    """Chưa sao lưu lần nào: có nhắc"""
    hien, chu = t.evaluate(DAT, None)
    assert hien and "lần nào" in chu, chu


def ca2(t):
    """Đúng 7 ngày: chưa nhắc; 8 ngày: nhắc"""
    assert not t.evaluate(DAT, 7)[0], "7 ngày đã nhắc"
    hien, chu = t.evaluate(DAT, 8)
    assert hien and "Đã 8 ngày" in chu, chu


def ca3(t):
    """Bấm Sao lưu ngay: tải tệp, lưu ngày, ẩn lời nhắc"""
    with t.expect_download() as tai:
        t.evaluate("() => document.querySelector('#bakNow').click()")
    assert tai.value.suggested_filename == "sao-luu-ban-doc-RIENG-TU.json"
    assert t.evaluate("() => S.lastBak === today() && document.querySelector('#bakNote').classList.contains('hide')")


def ca4(t):
    """Không có phiếu mượn: không nhắc"""
    assert not t.evaluate("() => { S.loans = []; S.lastBak = undefined; renderBackup(); return !document.querySelector('#bakNote').classList.contains('hide'); }")


if __name__ == "__main__":
    chay(ca1, ca2, ca3, ca4)
