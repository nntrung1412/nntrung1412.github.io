"""Mỗi bạn đọc chỉ mượn một bản của cùng một nhan đề."""
from chung import chay

LAP = """([the, sach]) => {
  const truoc = S.loans.length;
  document.querySelector('#lm').innerHTML = `<option value="${the}" selected></option>`;
  document.querySelector('#lb').innerHTML = `<option value="${sach}" selected></option>`;
  document.querySelector('#loanForm').dispatchEvent(new Event('submit', {cancelable: true}));
  return [S.loans.length - truoc, document.querySelector('#toast').textContent];
}"""


def ca1(t):
    """Mượn lần hai cùng nhan đề khi chưa trả: bị chặn, có thông báo"""
    # L002 mẫu: TV0412 đang mượn B003
    them, tb = t.evaluate(LAP, ["TV0412", "B003"])
    assert them == 0, "vẫn lập được phiếu"
    assert "Mỗi nhan đề chỉ được mượn một bản" in tb, tb


def ca2(t):
    """Mượn nhan đề khác: vẫn được"""
    them, tb = t.evaluate(LAP, ["TV0412", "B001"])
    assert them == 1, tb


def ca3(t):
    """Trả rồi mượn lại cùng nhan đề: được"""
    t.evaluate("() => { const l = S.loans.find(x => x.id === 'L002'); l.back = today(); l.paid = true; bookOf('B003').avail++; }")
    them, tb = t.evaluate(LAP, ["TV0412", "B003"])
    assert them == 1, tb


def ca4(t):
    """Người khác mượn cùng nhan đề: được"""
    them, tb = t.evaluate(LAP, ["TV0158", "B003"])
    assert them == 1, tb


if __name__ == "__main__":
    chay(ca1, ca2, ca3, ca4)
