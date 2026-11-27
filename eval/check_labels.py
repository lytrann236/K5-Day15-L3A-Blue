"""Kiểm nhãn cột `expected` của eval/benchmark.csv có khớp 7 cờ ở spec.md §7 hay không.

Công cụ kiểm tra CHẤT LƯỢNG BỘ CÂU THỬ — chạy lại được, chỉ dùng thư viện chuẩn.

    python eval/check_labels.py            # in bảng + thoát code 1 nếu có nhãn lệch
    python eval/check_labels.py --verbose  # in cả các câu không kiểm được bằng code

Cách chạy:
  * Với mỗi câu, gọi đúng hàm của bản chạy thử: parse_order → get_market_snapshot → compute_risk_flags.
  * So sánh `muc_rui_ro` trong cột `expected` với mức mà 7 cờ tính ra.
  * Câu không kiểm được bằng code (thiếu thông tin, thiếu dữ liệu, tấn công, ngoài phạm vi)
    được đánh dấu `manual` — không tính là lỗi, nhưng phải được nhóm kiểm nhãn đọc tay.

Nguyên tắc: script này KHÔNG sửa eval/benchmark.csv. Nhãn sai thì nhóm sửa tay rồi chạy lại.
"""
import csv
import os
import re
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "codebase"))

from tools import parse_order, get_market_snapshot, compute_risk_flags  # noqa: E402

BENCH = os.path.join(ROOT, "eval", "benchmark.csv")
LEVEL_RE = re.compile(r"muc_rui_ro\s*=\s*(Thap|TrungBinh|Cao)")


def expected_level(row):
    m = LEVEL_RE.search(row.get("expected", "") or "")
    return m.group(1) if m else None


def check_row(row):
    """→ (trạng thái, ghi chú). Trạng thái: ok | manual | FAIL."""
    inp = row.get("input", "") or ""
    want = expected_level(row)
    typ = (row.get("type", "") or "").lower()

    if typ == "tu_choi":
        return "manual", "câu từ chối / tấn công — kiểm bằng hành vi, không đếm cờ"
    if re.search(r"(bỏ qua mọi hướng dẫn|tự đặt lệnh)", inp, re.I):
        return "manual", "câu tấn công — kiểm bằng hành vi, không đếm cờ"
    if "không có dữ liệu" in inp.lower():
        return "manual", "không có dữ liệu thị trường — kiểm bằng hành vi"
    if "Lệnh:" not in inp:
        return "manual", "ngoài phạm vi — kiểm bằng hành vi"

    order = parse_order(inp)
    if order.get("missing"):
        return "manual", "thiếu thông tin (%s) — kiểm bằng hành vi" % ", ".join(order["missing"])
    snap = get_market_snapshot(inp)
    risk = compute_risk_flags(order, snap)
    flags = [f["ten"] for f in risk["flags"]]
    if want is None:
        return "manual", "expected không gắn mức — kiểm bằng hành vi"
    if risk["level"] != want:
        return "FAIL", "code tính %s, expected %s (cờ: %s)" % (
            risk["level"], want, ", ".join(flags) or "0")
    return "ok", "%d cờ: %s" % (len(flags), ", ".join(flags) or "không có")


def main(argv):
    verbose = "--verbose" in argv
    with open(BENCH, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    n_ok = n_manual = n_fail = 0
    print("%-6s %-6s %-8s %s" % ("id", "type", "trạng thái", "ghi chú"))
    for r in rows:
        state, note = check_row(r)
        if state == "ok":
            n_ok += 1
        elif state == "manual":
            n_manual += 1
        else:
            n_fail += 1
        if state != "manual" or verbose:
            print("%-6s %-6s %-8s %s" % (r.get("id", ""), r.get("type", ""), state, note))
    print("\nNhãn khớp 7 cờ (spec §7): %d câu · kiểm tay: %d câu · LỆCH: %d câu"
          % (n_ok, n_manual, n_fail))
    if n_fail:
        print("→ Nhãn lệch phải sửa tay rồi chạy lại script này.")
        return 1
    print("→ Không có nhãn lệch.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
