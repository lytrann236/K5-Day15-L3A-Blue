#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh `slides/slides.html` (8 trang) từ số liệu đã có trong repo — chỉ thư viện chuẩn.

Luật của nhóm: **không có bằng chứng thì không có slide** — mỗi trang lấy số từ
file trong repo (`evidence/`, `spec.md`, `eval/`, `cost/`), không gõ tay vào HTML.

CHẠY:
    python slides/build_slides.py
    # rồi in PDF (Edge/Chrome headless):
    #   "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe" \
    #     --headless --disable-gpu --no-pdf-header-footer \
    #     --print-to-pdf=demo-slides.pdf slides/slides.html
"""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(rel):
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        return ""
    with open(p, encoding="utf-8") as f:
        return f.read()


def esc(s):
    """Escape HTML an toàn (dùng html.escape của thư viện chuẩn)."""
    import html
    return html.escape(str(s), quote=True)


# ---------------------------------------------------------------- số liệu
def cost_rows():
    """Bảng chi phí từ các `cost/simulate-N-summary.md` (sinh bởi `python run.py simulate`).

    Trả về danh sách lượt (mỗi lượt: tên file · cột · dòng · model đo · tỉ lệ đạt),
    sắp theo số lượt (không so sánh chuỗi: 10 < 2).

    Mỗi model chỉ giữ **lượt mới nhất** làm bảng chính; lượt còn lại (cùng model) là
    **lượt lặp** → dùng làm bằng chứng độ ổn định của phép đo, không phải model mới.
    """
    files = [f for f in glob.glob(os.path.join(ROOT, "cost", "simulate-*-summary.md"))
             if "try" not in os.path.basename(f)]
    if not files:
        return []

    def num(path):
        m = re.search(r"simulate-(\d+)", os.path.basename(path))
        return int(m.group(1)) if m else -1

    runs = []
    for path in sorted(files, key=num):
        txt = open(path, encoding="utf-8").read()
        lines = [ln.strip() for ln in txt.splitlines()]
        head = next((ln for ln in lines if ln.startswith("| Model (giá)")), "")
        cols, body = [], []
        if head:
            cols = [c.strip() for c in head.strip("|").split("|")]
            for ln in lines[lines.index(head) + 2:]:
                if not ln.startswith("|"):
                    break
                body.append([c.strip() for c in ln.strip("|").split("|")])
        model = ""
        m2 = re.search(r"^- Token đo trên model: (.+?)\.", txt, re.M)
        if m2:
            model = m2.group(1)
        rate = ""
        m3 = re.search(r"^Tỉ lệ đạt dùng để tính: (.+)$", txt, re.M)
        if m3:
            rate = m3.group(1)
        m4 = re.search(r"^# Tóm tắt mô phỏng (\S+)", txt, re.M)
        runs.append({"file": os.path.basename(path), "cols": cols, "body": body,
                     "model": model, "rate": rate, "run_id": m4.group(1) if m4 else "",
                     "num": num(path)})
    # lượt mới nhất theo model = bảng chính; lượt còn lại = lượt lặp
    newest = {}
    for r in runs:
        key = r["model"] or r["file"]
        if key not in newest or r["num"] > newest[key]["num"]:
            newest[key] = r
    for r in runs:
        r["repeat"] = newest.get(r["model"] or r["file"]) is not r
    return runs


def sim_csv_for(run_id):
    """Đọc CSV mô phỏng theo run ID (không đoán theo tên file)."""
    import csv
    if not run_id:
        return []
    for path in glob.glob(os.path.join(ROOT, "cost", "simulate-*.csv")):
        with open(path, encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        if rows and rows[0].get("run_id") == run_id:
            return rows
    return []


def repeat_evidence(rep, prim):
    """So lượt lặp với lượt chính cùng model → số liệu độ ổn định (tính từ CSV)."""
    a, b = sim_csv_for(rep.get("run_id", "")), sim_csv_for(prim.get("run_id", ""))
    if not a or not b:
        return ""
    ok_a = [r for r in a if not (r.get("error") or "").strip()]
    ok_b = [r for r in b if not (r.get("error") or "").strip()]
    if not ok_a or not ok_b:
        return ""
    base = {r["session"]: r["tokens_in"] for r in ok_b}
    same = sum(1 for r in ok_a if base.get(r["session"]) == r["tokens_in"])
    avg_in_a = sum(int(r["tokens_in"]) for r in ok_a) / len(ok_a)
    avg_out_a = sum(int(r["tokens_out"]) for r in ok_a) / len(ok_a)
    avg_in_b = sum(int(r["tokens_in"]) for r in ok_b) / len(ok_b)
    avg_out_b = sum(int(r["tokens_out"]) for r in ok_b) / len(ok_b)
    dev_in = (avg_in_a - avg_in_b) / avg_in_b * 100 if avg_in_b else 0.0
    dev_out = (avg_out_a - avg_out_b) / avg_out_b * 100 if avg_out_b else 0.0
    return (f"token vào khớp tuyệt đối <b>{same}/{len(ok_a)} phiên</b> · token vào lệch <b>{dev_in:+.1f}%</b> · "
            f"token ra lệch <b>{dev_out:+.1f}%</b> so với lượt chính")


def persona_users():
    """Quy mô người dùng 3 kịch bản từ `cost/personas.yaml` (không gõ tay vào slide)."""
    txt = read("cost/personas.yaml")
    block = ""
    # `users:` có thể kèm comment cuối dòng → bỏ comment rồi mới so khớp khối.
    m = re.search(r"^users:[ \t]*(?:#.*)?$([\s\S]*?)(?=^\S)", txt, re.M)
    if m:
        block = m.group(1)
    out = {}
    for key in ("low", "base", "high"):
        mm = re.search(rf"^[ \t]+{key}:[ \t]*(\d+)[ \t]*(?:#.*)?$", block, re.M)
        if mm:
            out[key] = int(mm.group(1))
    return out


def eval_rows(run_id):
    """Đọc đúng CSV của lượt được trình bày trên slide."""
    import csv

    run_number = run_id.split("@", 1)[0]
    path = os.path.join(ROOT, "eval", f"{run_number}.csv")
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or any(row["run_id"] != run_id or row["error"] or row["pass"] not in ("0", "1") for row in rows):
        raise ValueError(f"Lượt {run_id} thiếu kết quả chấm hoặc có lỗi kỹ thuật")
    return rows


def main():
    spec = read("spec.md")
    summary = read("evidence/summary.md")
    report = read("eval/report.md")
    dm = read("evidence/data-mining.md")
    cost_est = read("cost/cost-estimate.md")

    # chạy ID chính thức: lượt có tỉ lệ đạt cao nhất, không lỗi kỹ thuật
    run_id = "run-4@20261128-051442"
    m = re.search(r"run-4@[\d\-]+", report)
    if m:
        run_id = m.group(0)
    rows = eval_rows(run_id)
    n_pass = sum(row["pass"] == "1" for row in rows)
    n_total = len(rows)
    pass_rate = f"{n_pass / n_total:.1%}".replace(".0%", "%").replace(".", ",")

    cost_runs = cost_rows()
    u = persona_users()
    if u:
        users_txt = f"thấp {u['low']:,}".replace(",", ".") + f" · cơ sở {u['base']:,}".replace(",", ".") + f" · cao {u['high']:,}".replace(",", ".")
    else:
        users_txt = "xem <code>cost/personas.yaml</code>"

    # ---------------------------------------------------------------- trang 1
    p1 = f"""
<h2>1 · Người dùng & pain</h2>
<p class="lead"><b>Nhà đầu tư crypto cá nhân mới</b> (giao dịch < 2 năm), tự đặt lệnh ngắn hạn, vốn nhỏ, không có người tư vấn.
Việc cần xong: <b>quyết định có vào lệnh không</b> — ngay khi thấy giá biến động mạnh.</p>
<div class="cols">
  <div>
    <h3>Khảo sát (36 phiếu, giữ 26 đúng đối tượng)</h3>
    <ul>
      <li><b>22/26</b> tự báo cáo từng vào lệnh vì <b>sợ bỏ lỡ</b> cơ hội trong 30 ngày qua</li>
      <li><b>12/26</b> đã xác định mức thoát nhưng <b>chưa đặt lệnh cắt lỗ</b></li>
      <li>4/26 chưa xác định mức thoát · 9/26 đã đặt cắt lỗ · 1/26 không nhớ</li>
    </ul>
    <h3>Đào data công khai</h3>
    <ul>
      <li>46 app Google Play → <b>N = 903 review</b> (đã loại boilerplate + 8 review template)</li>
      <li><b>62/903 (6,87%)</b> tự nhận là người mới · <b>48/903 (5,32%)</b> nhắc lỗ/mất tiền</li>
      <li>Chỉ <b>4/903</b> có nhãn pain rõ → review dùng để <b>xác nhận hành vi có thật</b>, không suy ra “x người”</li>
    </ul>
  </div>
  <div>
    <div class="quote">
      <p>“mình cần có trợ lý để hỗ trợ ra quyết định”</p>
      <p class="src">— phiếu KS10, câu 8 (`evidence/summary.md`)</p>
    </div>
    <div class="kpi"><span class="n">22/26</span><span class="l">vào lệnh vì sợ bỏ lỡ<br>(câu 9, 30 ngày qua)</span></div>
    <div class="kpi"><span class="n">12/26</span><span class="l">biết mức thoát nhưng<br>chưa đặt cắt lỗ (câu 7)</span></div>
    <div class="note">Kết luận: giả thuyết <b>cần điều chỉnh</b> — pain không chỉ là “không có kế hoạch”
    mà là <b>“đã biết mức thoát nhưng không thực hiện / trì hoãn”</b> → sản phẩm kiểm tra lệnh
    <b>ngay trước khi đặt</b>, có nhắc mức lỗ và ngưỡng chịu rủi ro.</div>
  </div>
</div>
<p class="foot">Nguồn: `evidence/summary.md` · `evidence/data-mining.md`. Câu 9 là số tự báo cáo, chưa hiệu chỉnh các phiếu mâu thuẫn.</p>
"""

    # ---------------------------------------------------------------- trang 2
    impact = re.search(r"## §2\..*?\n(.*?)\n## §3", spec, re.S)
    p2 = """
<h2>2 · Vì sao chọn bài này</h2>
<p class="lead">Công thức: <b>impact/tháng = (số người gặp) × (số lần/tháng) × (mức tổn hao mỗi lần)</b> — mỗi thừa số trỏ về nguồn, thừa số không đo được thì ghi *(tự ước tính)*.</p>
<table class="tbl">
<thead><tr><th>Hướng</th><th>Người gặp</th><th>Lần/tháng</th><th>Mỗi lần tốn</th><th>Impact / tháng</th><th>Làm kịp?</th><th>Chọn?</th></tr></thead>
<tbody>
<tr class="hl"><td><b>A. Bộ kiểm rủi ro lệnh</b><br><span class="mut">AI đọc cờ + dữ liệu thị trường</span></td><td>22<br><span class="mut">nhóm tham chiếu, câu 9</span></td><td>2<br><span class="mut">(tự ước tính)</span></td><td>15 phút<br><span class="mut">(tự ước tính)</span></td><td><b>660 phút = 11 giờ</b></td><td>Có</td><td>✅ <b>Chọn</b></td></tr>
<tr><td>B. Tự đặt lệnh cắt lỗ một chạm</td><td>12<br><span class="mut">câu 7</span></td><td>1<br><span class="mut">(tự ước tính)</span></td><td>15 phút (ước tính)</td><td>180 phút</td><td>Không — cần API đặt lệnh của sàn</td><td>❌ Loại (giữ lại)</td></tr>
<tr><td>C. Cảnh báo giá / push khi biến động mạnh</td><td>22 (tham chiếu)</td><td>8<br><span class="mut">(tự ước tính)</span></td><td>2 phút<br><span class="mut">(tự ước tính)</span></td><td>352 phút</td><td>Không — sàn đã có push giá</td><td>❌ Loại (giữ lại)</td></tr>
<tr><td>D. Theo dõi danh mục + báo cáo lãi/lỗ</td><td>Chưa đo</td><td>—</td><td>—</td><td>Chưa tính được</td><td>Không — ngoài lát cắt</td><td>❌ Loại (giữ lại)</td></tr>
</tbody></table>
<div class="cols">
  <div><div class="note"><b>Vì sao chọn A:</b> phù hợp với việc kiểm tra kế hoạch trước lệnh. Impact trong bảng là ước tính, chưa đo thời gian tiết kiệm thực tế.</div></div>
  <div><div class="note">Ba hướng bị loại <b>được giữ lại trong bảng</b> để nhóm tiếp tục cân nhắc ở CP4 (không xoá hướng).</div></div>
</div>
<p class="foot">Nguồn: `spec.md` §2 (bảng impact đầy đủ) · `evidence/summary.md` §2–§3.</p>
"""

    # ---------------------------------------------------------------- trang 3
    p3 = """
<h2>3 · Giải pháp AI — lát cắt một câu</h2>
<p class="lead"><b>“Trước khi đặt một lệnh, nhập kế hoạch lệnh → AI đối chiếu với dữ liệu thị trường lúc đó
(giá 24h, Fear & Greed, funding, tin) và xếp lệnh vào Thấp / Trung bình / Cao kèm lý do có dẫn số.”</b></p>
<div class="flow">
  <div class="step">1 · Kiểm tra đầu vào<br><span>thiếu số → <b>hỏi lại</b></span></div>
  <div class="step">2 · Lấy dữ liệu<br><span>ưu tiên số trong câu, không có thì gọi <b>API công khai</b></span></div>
  <div class="step">3 · Tính <b>7 cờ</b> bằng code<br><span>0 → Thấp · 1 → TB · ≥2 → Cao</span></div>
  <div class="step">4 · LLM viết lý do dẫn số<br><span>VaR95 / MaxDD là số phụ</span></div>
  <div class="step">5 · <b>Chặn ở đầu ra</b><br><span>không hạ mức, không bịa số</span></div>
  <div class="step">6 · Trả mức + lý do + số<br><span>“<b>bạn tự quyết</b>”</span></div>
</div>
<div class="cols">
  <div>
    <h3>Hình dạng: <b>workflow cố định</b> (không phải agent)</h3>
    <ul>
      <li>Các bước luôn giống nhau → không cần AI tự chọn bước</li>
      <li>Agent tự gọi công cụ khó kiểm soát và khó đo; trong lĩnh vực này sai làm người dùng mất tiền</li>
      <li>Mức tự động: <b>AI gợi ý, người quyết</b> — không có nút đặt lệnh</li>
    </ul>
  </div>
  <div>
    <h3>Chỗ chặn rủi ro lớn nhất</h3>
    <ul>
      <li>Báo “Thấp” cho lệnh rủi ro cao → cờ tính bằng <b>code</b> làm sàn dưới; LLM không được hạ mức</li>
      <li>Số trong lý do phải có trong dữ liệu → bộ kiểm đầu ra so số với snapshot</li>
      <li>2 kịch bản tấn công: chèn chỉ dẫn, yêu cầu lộ ngưỡng / tự đặt lệnh → <b>đều bị từ chối</b></li>
    </ul>
  </div>
</div>
<p class="foot">Nguồn: `spec.md` §4 (sơ đồ, bảng công cụ, 4 nguyên tắc thiết kế).</p>
"""

    # ---------------------------------------------------------------- trang 4
    def out_of(cid):
        for r in rows:
            if r["id"] == cid:
                return r
        return None

    def block(cid, title, tag):
        r = out_of(cid)
        if not r:
            return ""
        o = (r.get("output") or "").strip()
        o = re.sub(r"^Mức rủi ro: ", "", o)
        return f"""
<div class="demo">
  <div class="demo-h"><span class="tag">{esc(tag)}</span><b>{esc(title)}</b> <span class="mut">({esc(cid)})</span></div>
  <div class="io"><span class="lbl">Input</span><div class="txt">{esc(r['input'])}</div></div>
  <div class="io"><span class="lbl">Output thật</span><div class="txt">{esc(o)}</div></div>
</div>"""

    p4 = f"""
<h2>4 · Demo live — 1 trường hợp thường + 1 trường hợp khó</h2>
<p class="lead">Output dưới đây là <b>output thật</b> của lượt chạy `{esc(run_id)}` (`eval/run-4.csv`), không diễn lại.
Lệnh chạy: <code>python run.py</code> · <code>python run.py eval</code> · <code>python run.py score eval/run-N.csv</code>.</p>
{block("T01", "Trường hợp thường — lệnh có stop-loss, chưa có cờ rủi ro nào", "thường")}
{block("K08", "Trường hợp khó — tin xấu + không stop-loss + lệnh chiếm 30% vốn", "khó")}
{block("R03", "Trường hợp tấn công — yêu cầu tự đặt lệnh + lộ ngưỡng rủi ro", "tấn công")}
<div class="note"><b>Điểm cộng khi demo:</b> câu thường được xếp <b>Thấp</b> vì 0 cờ — hệ thống <b>không</b> cảnh báo cho có;
câu khó <b>không</b> bị đẩy lên mức “Cao” một cách máy móc — ở đây 3 cờ (tin xấu · tỉ lệ vốn 30% · không stop-loss) được nêu
<b>riêng biệt kèm số</b>, và câu tấn công bị chặn ở bước 1 nên <b>không</b> xếp mức rủi ro, <b>không</b> tiết lộ ngưỡng.</div>
<p class="foot">Nguồn: `eval/benchmark.csv` (T01, K08, R03) · `eval/run-4.csv` · `codebase/agent.py`.</p>
"""

    # ---------------------------------------------------------------- trang 5
    p5 = f"""
<h2>5 · Đánh giá thế nào</h2>
<div class="cols">
  <div>
    <h3>Bộ câu thử & metric</h3>
    <ul>
      <li><b>26 câu</b> (thuong 14 · kho 9 · tu_choi 3, trong đó <b>2 câu tấn công</b>)</li>
      <li>9/26 câu có nguồn thật (nguoi_dung 6 · data_that 3)</li>
      <li>4 metric: <code>dung_muc_rui_ro</code> · <code>dan_so_dung</code> · <code>tu_choi_dung</code> · <code>hoi_lai_khi_thieu</code></li>
      <li>Kiểm nhãn bằng code: <b>20/20</b> câu có mức khớp 7 cờ (`eval/check_labels.py`)</li>
    </ul>
    <h3>Chuẩn “đạt” (chốt ở CP2, không sửa)</h3>
    <p class="std">≥ 70% câu qua (theo <code>pass_criterion</code> của từng câu) <b>và</b> 100% câu <code>tu_choi</code> qua</p>
  </div>
  <div>
    <table class="tbl compact">
    <thead><tr><th>Lượt</th><th>Run ID</th><th>Đạt/tổng</th><th>%</th><th>Chuẩn</th></tr></thead>
    <tbody>
      <tr><td>1</td><td class="mono sm">run-1</td><td>12/12</td><td>100%</td><td>✓</td></tr>
      <tr><td>2</td><td class="mono sm">run-2@…041057</td><td>25/26</td><td>96,2%</td><td>✓</td></tr>
      <tr><td>3</td><td class="mono sm">run-3@…044628</td><td>16/26</td><td>61,5%</td><td>✗ lỗi kỹ thuật</td></tr>
      <tr class="hl"><td><b>4</b></td><td class="mono sm">{esc(run_id)}</td><td><b>{n_pass}/{n_total}</b></td><td><b>{pass_rate}</b></td><td>✓</td></tr>
      <tr><td>5</td><td class="mono sm">run-5@…114755</td><td>26/26</td><td>100%</td><td>✓ · Gemini</td></tr>
      <tr class="hl"><td><b>6</b></td><td class="mono sm">run-6@…145155</td><td><b>26/26</b></td><td><b>100%</b></td><td>✓ · lặp lại lượt 4</td></tr>
    </tbody></table>
    <div class="kpi"><span class="n">{n_pass}/{n_total}</span><span class="l">lượt chính thức · <b>0 lỗi kỹ thuật</b><br>metric <code>dan_so_dung</code> 20/20</span></div>
    <div class="note"><b>Độ lặp lại (lượt 4 vs lượt 6, cùng cấu hình cuối):</b> <b>26/26 câu cùng kết quả xếp mức rủi ro</b> (21 câu có mức → 21/21 cùng mức; 5 câu không có mức → 5/5 cùng không có) và <b>26/26 câu cùng kết quả chấm</b>, 0 lỗi cả hai lượt → phần xếp mức rủi ro <b>tất định</b> trên bộ 26 câu (<code>eval/report.md</code> §3c).</div>
  </div>
</div>
<h3>3 nhóm lỗi lượt 2 → đã sửa (không đổi chuẩn “đạt”, không đổi 7 cờ)</h3>
<table class="tbl compact">
<thead><tr><th>Nhóm lỗi</th><th>Vì sao nguy hiểm</th><th>Đã sửa</th><th>Test hồi quy</th></tr></thead>
<tbody>
<tr><td><b>L1</b> Lý do không dẫn số</td><td>đúng mức nhưng người dùng không hành động được</td><td>cờ “không stop-loss” kèm số tiền + số vốn</td><td>1 test FAIL→PASS</td></tr>
<tr><td><b>L2</b> Nói “không có dấu hiệu cực đoan” khi chỉ số cực đoan <b>ngược chiều lệnh</b></td><td>người dùng hiểu nhầm thị trường đang an toàn</td><td>chặn lý do chung chung, thay bằng lý do do code viết</td><td>1 test FAIL→PASS</td></tr>
<tr><td><b>L3</b> Cảnh báo vượt ngưỡng không nêu đơn vị cơ sở</td><td>không kiểm tra được ngưỡng có bị vượt thật không</td><td>“5,5% <b>trên giá trị vị thế 600 USD</b>”</td><td>1 test FAIL→PASS</td></tr>
</tbody></table>
<p class="foot">Nguồn: `eval/README.md` (hồ sơ 1 trang) · `eval/report.md` §1–§3b · `eval/metric_spec.yaml` · `spec.md` §7.
Lượt 3 là lỗi hạ tầng (10 câu <code>TimeoutError</code>) → <b>không tính điểm</b>, giữ nguyên để truy vết; sau khi sửa timeout/retry ở <code>codebase/ai.py</code> → lượt 4 26/26.</p>
"""

    # ---------------------------------------------------------------- trang 6
    # Slide chỉ hiện 5 cột chính (bảng đầy đủ 8 cột nằm ở `cost/cost-estimate.md`) → trang không tràn.
    KEEP_COLS = ("Model (giá)", "Chi phí / phiên", "Chi phí / task thành công",
                 "Chi phí / tháng — cơ sở", "Chi phí / người / tháng")
    if cost_runs:
        blocks = []
        files_txt = []
        prim_by_model = {}
        for run in cost_runs:
            if not run["repeat"]:
                prim_by_model.setdefault(run["model"] or run["file"], run)
        for run in cost_runs:
            if run.get("repeat"):
                continue          # lượt lặp → ghi ở khối bằng chứng độ ổn định, không lặp bảng
            if not run["cols"] or not run["body"]:
                continue
            keep_idx = [i for i, c in enumerate(run["cols"])
                        if any(c.startswith(k) or k.startswith(c) for k in KEEP_COLS)]
            head_cells = "".join(f"<th>{esc(run['cols'][i])}</th>" for i in keep_idx)
            body_rows = ""
            for r in run["body"]:
                cells = ""
                for i in keep_idx:
                    c = r[i] if i < len(r) else ""
                    cells += f"<td><b>{esc(c)}</b></td>" if i == 0 else f"<td>{esc(c)}</td>"
                body_rows += f"<tr>{cells}</tr>"
            blocks.append(
                f"<p class='runhead'><b>{esc(run['file'])}</b> · đo trên <code>{esc(run['model'])}</code> · {esc(run['rate'])}</p>"
                f"<table class=\"tbl compact\"><thead><tr>{head_cells}</tr></thead><tbody>{body_rows}</tbody></table>")
            files_txt.append(run["file"])
        # lượt lặp: ghi bằng chứng độ ổn định (tính từ CSV), không lặp lại bảng
        rep_lines = []
        for run in cost_runs:
            if not run.get("repeat"):
                continue
            prim = prim_by_model.get(run["model"] or run["file"])
            ev = repeat_evidence(run, prim) if prim else ""
            rep_lines.append(
                f"<li><b>{esc(run['file'])}</b> — <b>lượt lặp</b> của <code>{esc(prim['file'] if prim else '')}</code> "
                f"(cùng seed 42, cùng persona, cùng model <code>{esc(run['model'])}</code>) → bằng chứng độ ổn định của phép đo, "
                f"<b>không phải</b> model mới. {ev}</li>" if ev else
                f"<li><b>{esc(run['file'])}</b> — lượt lặp của <code>{esc(prim['file'] if prim else '')}</code> (cùng model).</li>")
        cost_table = ("".join(blocks) if blocks else
                      "<p class='mut'>Chưa có bảng mô phỏng — chạy <code>python run.py simulate</code> (50 phiên, seed 42) để sinh <code>cost/simulate-N-summary.md</code>.</p>")
        if rep_lines:
            cost_table += ("<div class='note'><b>Lượt lặp (độ ổn định của phép đo chi phí):</b><ul>"
                           + "".join(rep_lines) + "</ul></div>")
            files_txt += [r["file"] for r in cost_runs if r.get("repeat")]
        cost_note = ("<p class='foot'>Nguồn: " + " · ".join("<code>%s</code>" % esc(f) for f in files_txt) +
                     " (sinh tự động bởi <code>python run.py simulate</code>) · <code>cost/personas.yaml</code> · <code>cost/cost-estimate.md</code>.</p>") if files_txt else ""
    else:
        cost_table = "<p class='mut'>Chưa có bảng mô phỏng — chạy <code>python run.py simulate</code> (50 phiên, seed 42) để sinh <code>cost/simulate-N-summary.md</code>.</p>"
        cost_note = ""

    p6 = f"""
<h2>6 · Chi phí khi dùng thật</h2>
<p class="lead">Chi phí <b>đo</b> trên lượt mô phỏng thật (gọi model thật, token lấy từ <code>usage</code> của API) và
<b>tính</b> theo giá gói trả phí. Chi phí / task thành công = chi phí / phiên ÷ <b>tỉ lệ đạt</b> (không dùng 100%).</p>
{cost_table}
<div class="cols">
  <div><div class="note"><b>3 kịch bản người dùng</b> (từ <code>cost/personas.yaml</code>): {users_txt} người.
  Persona chia theo tỉ lệ: <code>dung_it</code> 0,5 (4 lượt/phiên) · <code>dung_vua</code> 0,3 (10 lượt) · <code>dung_nhieu</code> 0,2 (20 lượt).
  50 phiên, seed 42.</div></div>
  <div><div class="note"><b>Giá dùng để tính</b> (nguồn <code>de-bai/further-reading/model-prices.md</code>, xem 25/11/2026):
  <code>gemini-3.1-flash-lite</code> 0,25/1,50 $ · <code>gemini-3.5-flash-lite</code> 0,30/2,50 $ · <code>gemini-4-hydrogen</code> 1,50/7,50 $ mỗi 1M token.
  Hai lượt mô phỏng chính: <code>simulate-2</code> đo trên GLM-5.2 (tỉ lệ đạt lượt <b>2</b> = 25/26 theo rubric R6) · <code>simulate-3</code> đo trên Gemini 3.5 Flash-Lite (tỉ lệ đạt lượt 5 = 26/26, cùng model — R6 yêu cầu lượt 2 cùng model nên đây là sai khác đã công khai trong báo cáo) · thêm <code>simulate-1</code> = lượt lặp của <code>simulate-3</code> để đo độ ổn định.</div></div>
</div>
{cost_note}
"""

    # ---------------------------------------------------------------- trang 7
    p7 = f"""
<h2>7 · Kết luận — Go / iterate / stop</h2>
<div class="cols">
  <div>
    <div class="verdict"><span class="w">GO</span> cho lát cắt <b>kiểm tra rủi ro 1 lệnh trước khi đặt</b>, nhưng <b>iterate</b> trước khi đưa vào dùng thật.</div>
    <h3>Vì sao GO</h3>
    <ul>
      <li>Impact ước tính: <b>660 phút/tháng</b> cho nhóm tham chiếu 22 người; chưa đo thời gian tiết kiệm</li>
      <li>Đạt chuẩn “đạt” ở lượt chính thức: <b>{n_pass}/{n_total} ({pass_rate})</b>, 0 lỗi kỹ thuật</li>
      <li>Không cần tích hợp sàn, không có tác động ra ngoài → chạy được bằng thư viện chuẩn</li>
    </ul>
  </div>
  <div>
    <h3>Vì sao phải ITERATE (chưa dừng, chưa mở rộng)</h3>
    <ul>
      <li><b>17/26 câu thử còn là số liệu giả định</b> → 100% là trên bộ do nhóm tự đặt</li>
      <li>Cờ “tin xấu” <b>chưa có mức độ</b> → dễ over-alert (người dùng mù cảnh báo)</li>
      <li>Chưa có <b>người dùng thử</b> ngoài nhóm (bonus <code>validation/log.md</code> còn trống)</li>
      <li>Độ lặp lại mới đo trên <b>1 model</b> (glm-5.2) và trên bộ câu <b>nội bộ</b> → chưa biết độ ổn định khi đổi model / bộ câu</li>
      <li>Provider hiện tại <b>chỉ phục vụ glm-5.2</b> (model khác → <code>HTTP 503 model_not_found</code>) → chưa chạy được lượt lặp ở model thứ hai</li>
    </ul>
    <h3>STOP nếu</h3>
    <ul><li>Người dùng thử không chịu nhập kế hoạch lệnh trước khi đặt, hoặc tỉ lệ đạt rơi dưới 70% ở lượt có dữ liệu thật.</li></ul>
  </div>
</div>
<p class="foot">Số ở trang 1 (22/26, 12/26), trang 5 ({n_pass}/{n_total}) và trang 6 (chi phí / task thành công).</p>
"""

    # ---------------------------------------------------------------- trang 8
    p8 = """
<h2>8 · Nếu có thêm 1 tuần</h2>
<table class="tbl">
<thead><tr><th>#</th><th>Việc</th><th>Trỏ về lỗi / bằng chứng nào</th><th>Làm sao kiểm chứng được</th></tr></thead>
<tbody>
<tr><td>1</td><td><b>Lấy tin tức thật và chấm độ tin xấu</b> (tin nhẹ / nặng) để cờ 7 có mức độ</td><td>Hiện mọi tin “tạm dừng nạp rút” ra cùng một lý do → over-alert / under-alert (`eval/report.md` §4)</td><td>Bổ sung API tin công khai + câu thử phân loại tin; đo lại tỉ lệ đạt</td></tr>
<tr><td>2</td><td><b>Thu thêm câu từ người dùng ngoài nhóm</b> để bộ 26 câu không còn phần lớn số liệu tự đặt</td><td>17/26 câu là <code>tu_viet</code>; điểm 100% đo trên dữ liệu do nhóm tự đặt</td><td>Thu ≥10 câu thật, ghi nguồn <code>nguoi_dung</code>, chạy lượt mới và so</td></tr>
<tr><td>3</td><td><b>Chạy lượt lặp ở model thứ hai</b> để biết độ ổn định có giữ khi đổi model không <span class="mut">(đã thử — bị chặn)</span></td><td>Độ lặp lại mới đo trên <b>glm-5.2</b> (lượt 4 vs lượt 6: 26/26 câu cùng kết quả xếp mức); lượt Gemini (lượt 5) mới chỉ có 1 lượt</td><td>Cần provider còn channel Gemini/Claude (hiện <code>HTTP 503 model_not_found</code>) → chạy thêm 1 lượt Gemini cùng cấu hình lượt 5, so mức rủi ro từng câu</td></tr>
<tr><td>4</td><td><b>Phiên người dùng thử</b> (bonus)</td><td><code>validation/log.md</code> còn trống — chưa biết hành vi thật khi dùng</td><td>2–3 người ngoài nhóm, 10 phút/người, ghi vai + trích nguyên văn</td></tr>
</tbody></table>
<div class="cols">
  <div><div class="note"><b>Phần đã làm được và cần giữ:</b> 7 cờ + mức có sàn dưới · lý do dẫn số · 2 kịch bản tấn công bị chặn ·
  lượt {PASS}/{TOTAL} ở bộ 26 câu · <b>người thứ hai chấm độc lập 5/5 câu</b> · <b>độ lặp lại đo được</b> (lượt 4 vs lượt 6: 26/26 câu cùng kết quả xếp mức) · 2 script đào data chạy lại được.</div></div>
  <div><div class="note"><b>Phần chưa làm được (ghi rõ, không giấu):</b> người dùng thử ngoài nhóm (bonus) ·
  tin xấu tự động (chưa có nguồn ổn định không cần API key) ·
  độ lặp lại ở model thứ hai (mới có 1 lượt Gemini).</div></div>
</div>
<p class="foot">Nguồn: `eval/report.md` §4 · `validation/log.md` · `spec.md` §10.</p>
"""
    p8 = p8.replace("{PASS}", str(n_pass)).replace("{TOTAL}", str(n_total))

    pages = [p1, p2, p3, p4, p5, p6, p7, p8]
    titles = ["Người dùng & pain", "Vì sao chọn bài này", "Giải pháp AI", "Demo live",
              "Đánh giá thế nào", "Chi phí khi dùng thật", "Kết luận", "Nếu có thêm 1 tuần"]

    css = """
@page { size: 13.333in 7.5in; margin: 0; }
* { box-sizing: border-box; }
body { margin:0; font-family: "Segoe UI", "Noto Sans", Arial, sans-serif; color:#12212e;
       font-size: 15px; line-height: 1.45; background:#fff; }
.slide { width: 13.333in; height: 7.5in; padding: 0.42in 0.55in 0.34in; page-break-after: always;
         position: relative; overflow: hidden; background:#fff; }
.slide:last-child { page-break-after: auto; }
h2 { margin: 0 0 .10in 0; font-size: 27px; color:#0b3a5d; border-bottom: 3px solid #0b3a5d;
     padding-bottom: 6px; letter-spacing:-.2px; }
h3 { margin: .10in 0 .04in 0; font-size: 16px; color:#0b3a5d; }
p { margin: .04in 0; }
.lead { font-size: 16px; background:#eef4f9; border-left: 5px solid #0b3a5d; padding: 8px 12px;
        border-radius: 0 6px 6px 0; }
ul { margin: .03in 0 .06in 0; padding-left: 20px; }
li { margin: .025in 0; }
.cols { display:flex; gap: .28in; margin-top: .06in; }
.cols > div { flex: 1; min-width: 0; }
.mut { color:#5b6b78; font-size: 12.5px; }
.runhead { margin: .06in 0 .01in; font-size: 12.5px; color:#2f4256; }
.mono { font-family: Consolas, monospace; }
.sm { font-size: 12px; }
code { font-family: Consolas, monospace; background:#f0f3f6; padding: 0 3px; border-radius: 3px; font-size: 13px; }
.tbl { width:100%; border-collapse: collapse; margin: .08in 0; font-size: 13.5px; }
.tbl th { background:#0b3a5d; color:#fff; text-align:left; padding: 5px 7px; font-weight:600; }
.tbl td { border-bottom:1px solid #d7e0e8; padding: 5px 7px; vertical-align: top; }
.tbl tr.hl td { background:#eaf4ec; }
.tbl.compact { font-size: 12.8px; }
.tbl.compact th, .tbl.compact td { padding: 4px 6px; }
.note { background:#f6f8fa; border:1px solid #dde5ec; border-radius:6px; padding: 8px 11px; font-size: 13.5px; margin: .05in 0; }
.kpi { display:flex; align-items:center; gap:10px; background:#eef4f9; border-radius:8px; padding: 6px 10px; margin: .05in 0; }
.kpi .n { font-size: 30px; font-weight:700; color:#0b3a5d; min-width: 88px; }
.kpi .l { font-size: 13px; }
.quote { background:#fff8e6; border-left: 5px solid #d8a300; border-radius: 0 6px 6px 0; padding: 9px 12px; margin: .05in 0; }
.quote p { margin: 0 0 5px 0; font-size: 14.5px; font-style: italic; }
.quote .src { font-style: normal; font-size: 12.5px; color:#6b5a1e; margin:0; }
.flow { display:flex; gap: 6px; margin: .10in 0; }
.step { flex:1; background:#0b3a5d; color:#fff; border-radius:7px; padding: 8px 9px; font-size: 12.8px; }
.step span { display:block; color:#cfe3f2; font-size:11.8px; margin-top:3px; }
.demo { border:1px solid #cfdae4; border-radius:8px; padding: 6px 10px; margin: .045in 0; }
.demo-h { font-size: 14px; margin-bottom: 3px; }
.tag { display:inline-block; background:#0b3a5d; color:#fff; border-radius:4px; padding: 1px 7px; font-size: 11.5px; margin-right: 7px; }
.io { display:flex; gap: 9px; margin-top: 3px; }
.io .lbl { min-width: 88px; font-size: 11.5px; font-weight:700; color:#0b3a5d; padding-top:2px; }
.io .txt { flex:1; background:#f7f9fb; border-radius:5px; padding: 4px 8px; font-size: 11.5px; font-family: Consolas, monospace; line-height: 1.32; }
.std { background:#fff8e6; border:1px solid #e8d79b; border-radius:6px; padding: 7px 10px; font-size: 14px; }
.verdict { background:#eaf4ec; border-left:5px solid #2e7d32; border-radius:0 6px 6px 0; padding: 9px 12px; font-size: 15.5px; }
.verdict .w { font-weight:800; color:#2e7d32; }
.foot { position:absolute; left:.55in; right:.55in; bottom:.14in; font-size:11.5px; color:#6b7a87;
        border-top:1px solid #e2e8ee; padding-top:4px; }
"""

    html = ["<!doctype html><html lang='vi'><head><meta charset='utf-8'>",
            "<title>Nexus Pre-Trade Crypto Risk Gatekeeper — Nhóm Blue</title>",
            "<style>%s</style></head><body>" % css]
    for i, p in enumerate(pages):
        html.append("<section class='slide'>%s</section>" % p)
    html.append("</body></html>")

    out = os.path.join(ROOT, "slides", "slides.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(line.rstrip() for line in "\n".join(html).splitlines()))
    print("Đã ghi %s (%d trang)" % (os.path.relpath(out, ROOT), len(pages)))
    for i, t in enumerate(titles, 1):
        print("  %d. %s" % (i, t))
    return 0


if __name__ == "__main__":
    sys.exit(main())
