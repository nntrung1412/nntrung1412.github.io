"""Danh sách phiếu sắp đến hạn trong 3 ngày."""
from chung import chay

DAT = """ds => {
  S.loans = ds.map(([con, tra], i) => ({id: 'L' + i, member: 'Bạn đọc ' + i, bookId: 'B001', out: today(), due: iso(addDays(new Date(), con)), back: tra ? today() : null}));
  renderAll();
  return [dueSoon().map(l => l.left), document.querySelector('#dueBox').textContent];
}"""


def ca1(t):
    """Giá trị biên: còn 0, 3 ngày có mặt; quá hạn 1 ngày và còn 4 ngày không có"""
    con, _ = t.evaluate(DAT, [[3, 0], [-1, 0], [0, 0], [4, 0]])
    assert con == [0, 3], con


def ca2(t):
    """Phiếu đã trả không hiện"""
    con, chu = t.evaluate(DAT, [[1, 1]])
    assert con == [] and "Không có phiếu nào" in chu, chu


def ca3(t):
    """Tên bạn đọc chứa mã HTML không chạy"""
    t.evaluate("() => { S.loans = [{id:'L1', member:'<img src=x onerror=window.hong=1>', bookId:'B001', out:today(), due:today(), back:null}]; renderAll(); }")
    t.wait_for_timeout(200)
    assert t.evaluate("() => !window.hong && !document.querySelector('#dueBox img')")


if __name__ == "__main__":
    chay(ca1, ca2, ca3)
