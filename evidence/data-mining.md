# Đào data — cách đếm và kết quả

> Điền ở guide bước 1.2. Ôn lại: ngày 2, ngày 6 · lab ngày 2, lab ngày 6.
> Không đào data thì xoá file này. Script / công thức đếm để trong repo (vd `evidence/count.py` hoặc ghi công thức Sheets ngay dưới), người khác chạy lại phải ra cùng số.
> Repo chỉ chứa số đã tổng hợp và vài dòng ví dụ — không chép lại nguyên file data.

**Có 2 tập data đào được, cả hai đều công khai và chạy lại được bằng script trong repo:**

| # | Tập data | Script đếm | Câu hỏi trả lời |
|---|---|---|---|
| **D1** | **Review Google Play** — 46 app crypto (sàn + app theo dõi/bot chứng khoán giao dịch), 912 review thô | `evidence/count_reviews.py` | Người dùng có tự kể ra hành vi sai (FOMO, không stop-loss, bán thảm họa, không kế hoạch) không? |
| **D2** | **Số liệu thị trường Binance + Fear & Greed** — 529 cặp spot, 522 hợp đồng perp, 30 ngày | `evidence/count_market.py` | Tần suất thật của 3 cờ thị trường trong `spec.md` §7 là bao nhiêu? |

---

## 1. Cách đếm — viết TRƯỚC khi chạy

### D1 — review Google Play
- **Data dùng:** trang app công khai Google Play, mục "Xem tất cả đánh giá":
  `https://play.google.com/store/apps/details?id=<package>&hl=en&gl=US&showAllReviews=true` — thu thập **28/11/2026**, 46 package (danh sách **ghim cứng** trong `evidence/count_reviews.py`), 912 review thô. Khoảng thời gian trong review: **27/09/2018 → 25/11/2026**.
- **Đếm gì:** 9 nhãn hành vi viết bằng **regex ghim cứng** trong script (`LABELS`): 4 nhãn pain lõi (P1 FOMO · P2 không stop-loss · P3 bán thảm họa · P4 không có kế hoạch) + 5 nhãn dấu hiệu (S1 nhắc stop-loss · S2 đuổi giá · S3 mất tiền/lỗ · S4 người mới · S5 đòn bẩy/margin).
- **Lọc gì:** (1) loại 1 review boilerplate do Google chèn; (2) loại **8 review "template"** trùng lặp giữa nhiều app (near-duplicate, ngưỡng tương đồng ≥ 0.75 sau khi chuẩn hoá tên app).
- **Mẫu số là gì:** **N = 903 review** (912 thô − 1 boilerplate − 8 template). Mẫu số nằm ở **mức review**, không phải mức người: một người có thể viết nhiều review → **không suy ra "x người"**.
- **Script:** `python evidence/count_reviews.py` (chỉ `urllib` + `re` + `difflib`; không cần API key). `--json` in thêm tóm tắt để dán vào báo cáo.

### D2 — số liệu thị trường
- **Data dùng:** API công khai Binance (`/api/v3/exchangeInfo`, `/api/v3/klines`, `/fapi/v1/fundingRate`, `/fapi/v1/exchangeInfo`) + Alternative.me (`/fng/?limit=365`). Không cần key.
- **Đếm gì:** tần suất **3 cờ thị trường** trong `spec.md` §7: ① giá 24h đổi > 10% · ② Fear & Greed cực đoan (≤ 24 hoặc ≥ 75) · ③ |funding rate| > 0,05%.
- **Lọc gì:** bỏ token đòn bẩy (hậu tố UP/DOWN/BULL/BEAR) khỏi cặp spot; chỉ lấy hợp đồng perp `PERPETUAL` quote USDT; **mốc thời gian ghim** `ASOF = 2026-11-27T00:00Z` (không bao gồm) → nến ngày **2026-11-26** là ngày giao dịch đã đóng hoàn toàn (nến của ngày đang chạy còn đổi mỗi giây → không tái lập được).
- **Mẫu số là gì:** khác nhau theo từng cờ: ① N = **529 cặp** có nến trong ngày ghim · ② N = **30 ngày** có chỉ số F&G · ③ N = **86.059 sự kiện funding** (8h) của **522 hợp đồng**.
- **Script:** `python evidence/count_market.py` (stdlib `urllib` + `ThreadPoolExecutor`).

---

## 2. Đọc trước, đếm sau

**Đọc trước** (xem khoảng 50 review đầu tiên + mô tả cột trong bảng Google Play) thấy các *kiểu* nội dung sau — trước khi định nghĩa nhãn:

- **Phần lớn review nói về trải nghiệm sản phẩm**: đăng nhập, rút tiền, phí, độ trễ, tín hiệu sai, app treo — **không** nói về quyết định giao dịch của chính người viết.
- **Review "giả" / marketing**: có câu được dán giống hệt ở nhiều app khác nhau (đã loại 8 dòng này).
- **Một số review có thật sự nói về hành vi giao dịch**: kể lại đã đuổi giá, đã cắt lỗ, đã lỗ khi dùng đòn bẩy — nhưng **rất hiếm** (xem §3).
- Ở D2, trước khi đếm đã đọc định nghĩa ngưỡng của Alternative.me (0–24 Extreme Fear, 75–100 Extreme Greed) và quy ước funding 8h của Binance (mặc định 0,01%/8h) — đây là cơ sở chọn ngưỡng 0,05% (= 5× mức nền) ghi ở `spec.md` §7.

**Kết luận đọc trước → đếm sau:** vì review sản phẩm không nói nhiều về hành vi giao dịch, nên tỉ lệ nhãn pain **dự kiến thấp** — đó chính là điều cần đo, không phải điều giả định.

---

## 3. Kết quả

### D1 — review Google Play (N = 903 review)

| Đếm gì | x / N | % | Ghi chú |
|---|---|---|---|
| P1 — nhắc FOMO / sợ bỏ lỡ | 2/903 | 0,22% | cả 2 dòng đều là **dùng từ** FOMO trong ngữ cảnh không rõ → xem §4 |
| P2 — nói không có / không đặt được stop-loss | 2/903 | 0,22% | dòng mạnh: "bots don't have stop loss in the strategies" |
| P3 — bán thảm họa (panic sell) | 0/903 | 0,00% | **không có dòng nào** — người dùng không viết bằng từ này |
| P4 — nói không có kế hoạch / thoát | 0/903 | 0,00% | **không có dòng nào** |
| S1 — có nhắc tới stop-loss | 22/903 | 2,44% | phần lớn là **khen tính năng** của sàn, không phải kể lỗ |
| S2 — đuổi giá (chase) | 2/903 | 0,22% | đã loại false positive "purchase" (sửa regex: `(?<!pur)\bchas…`) |
| S3 — nhắc lỗ / mất tiền | 48/903 | 5,32% | **nhãn có tần suất cao nhất** trong nhóm "hành vi" |
| S4 — tự nhận là người mới (beginner / first time) | 62/903 | 6,87% | **cao nhất toàn bộ** → phần lớn người viết là người mới |
| S5 — nhắc đòn bẩy / margin / futures | 20/903 | 2,21% | |

### D2 — tần suất cờ thị trường (mốc ghim 2026-11-27T00:00Z)

| Đếm gì | x / N | % | Ghi chú |
|---|---|---|---|
| ① Giá 24h đổi > 10% (nến 2026-11-26) | 18/529 | 3,40% | 10 tăng / 8 giảm; định nghĩa close→close cho kết quả y hệt |
| ② Fear & Greed cực đoan, 30 ngày | 14/30 | 46,67% | **toàn bộ là Extreme Fear (≤ 24), 0 ngày Extreme Greed** |
| ③ Funding cực đoan (|rate| > 0,05%), 30 ngày | 3.712/86.059 | 4,31% | 995 long / 2.717 short |
| ③' Hợp đồng **từng chạm** ngưỡng funding trong 30 ngày | 233/522 | 44,64% | đo theo hợp đồng thay vì theo sự kiện |

Ghi dạng "x/N (y%)". "Nhiều bạn…" không phải số.

**Đọc kết quả — điều này dùng để chỉnh ngưỡng, không phải để khoe số:**

- **Cờ ① hiếm (3,4% cặp)** → ngưỡng "biến động > 10%" là ngưỡng **hiếm, đúng nghĩa là cảnh báo**, không phải trạng thái thường.
- **Cờ ② rất thường (14/30 ngày = 46,7%)** → nhưng cờ này **có chiều**: chỉ bật khi **mua** mà F&G ≥ 75, hoặc **bán** mà F&G ≤ 24. Trong cửa sổ 30 ngày ghim **không có ngày nào Extreme Greed**, nên **cờ ② chỉ bật ở phía bán**. Hệ quả đã ghi nhận ở `spec.md` §10: một lệnh BÁN trong 14/30 ngày đó luôn có ≥ 1 cờ chỉ vì tâm lý thị trường.
- **Cờ ③ dễ chạm ngưỡng (44,6% hợp đồng từng chạm)** và giá trị cực đoan chạm đúng trần **−2,00%** (40× ngưỡng 0,05%) → ngưỡng 0,05% **không nhạy** với biên độ thực tế, khác với ngưỡng ①.
- **Tổng:** ngưỡng hiện dùng **không phải ngưỡng "chặt" trên dữ liệu** — ① và ③ là ngưỡng tự đặt theo mặt bằng chung, ② bám thang chính thức của Alternative.me. Không sửa ngưỡng ở CP3 (đã chốt §7 trước CP2) — ghi nhận tại §10 để chỉnh ở vòng sau.

---

## 4. ≥5 ví dụ cụ thể (mã dòng / mã đã ẩn danh, không đoán ai là ai)

**Từ D1 (review Google Play — bỏ tên người viết, mã = package#index):**

1. `com.bitsgap.pwa#10` · 2025-02-08 · 3★ — nhãn **P2 + S1 + S3**: *"The issue in this platform that bots don't have stop loss in the strategies"* → người dùng **thiếu stop-loss trong công cụ giao dịch** — đúng pain lõi.
2. `com.tradesanta#06` · 2020-04-24 · 2★ — nhãn **P2 + S1 + S3**: *"…many times when creating bots, I can't set a value for stop loss other than 0.3 USDT…"* → không đặt được mức cắt lỗ ngoài ý muốn.
3. `com.cornix#17` · 2026-02-25 · 1★ — nhãn **S1 + S3 + S5**: *"…Cant set per leverage master personal stop loss. one personal stop loss for 3x 5x 10x and 20x leverage…"* → **đòn bẩy + stop-loss không tách theo mức** = đúng tổ hợp rủi ro mà hệ thống đang cảnh báo.
4. `com.tradingview.tradingviewapp#12` · 2026-11-25 · 1★ — nhãn **S2 (đuổi giá)**: *"I can't stand the way it changes the order you're about to place from a limit order to a stop based on if you're above or under price… I can't tell you how many times I've got caught chasing price…"* → **đuổi giá là hành vi có thật, không phải chuyện phỏng đoán**.
5. `ai.profit.chart#02` · 2026-11-02 · 3★ — nhãn **S4 (người mới)**: *"good annalist but no experience jet as a beginner"* → người mới dùng công cụ phân tích để vào lệnh.
6. `com.procryptosignals#14` · 2024-05-07 · 1★ — nhãn **S3 (lỗ)**: *"…In 5 trades 3 loss and I wonder when it gives signal 1-2 signals only perday…"* → mất tiền theo chu kỳ tín hiệu.
7. `com.btcc.hy#17` · 2026-09-29 · 1★ — nhãn **P1 (FOMO)**: *"…Oh well, I'm comfortable in pumpfun & fomo"* → **yếu**: chỉ nhắc từ, ngữ cảnh không rõ là kể lại hành vi hay không.

**Từ D2 (số liệu thị trường công khai):**

8. `INITUSDT` · nến 2026-11-26 UTC: **+66,71%** → cờ ① đuổi giá bật (một cặp trong 18/529).
9. `ACEUSDT` · 2026-11-23 12:00 UTC: funding **−2,0000%** → cờ ③ bật, chạm trần biên độ (40× ngưỡng 0,05%).
10. Fear & Greed · 2026-11-14: **13 — "Extreme Fear"** → cờ ② bật ở phía bán (1 trong 14/30 ngày).

**Điểm yếu đã biết của D1:** chỉ 2/903 review chứa nhãn pain rõ, và cả 2 đều yếu. Vì vậy **review KHÔNG đủ để đứng một mình** làm bằng chứng pain ở mức "x người" — nó được dùng để (a) xác nhận hành vi có thật trong lời văn, (b) cung cấp trích dẫn nguyên văn có nguồn, (c) định lượng tần suất. Bằng chứng định lượng về **hành vi người dùng** đến từ khảo sát và phỏng vấn (`evidence/summary.md`), và **ngưỡng cờ** đến từ D2.

---

## 5. Giới hạn của data

Data cho biết người ta **làm gì**, không cho biết **vì sao**. Thiếu gì, lệch về phía nào:
- **D1 lệch mạnh về phía "người mới"**: 62/903 review tự nhận là beginner / first time, và 48/903 nhắc lỗ → tần suất trong corpus này **không đại diện cho nhà đầu tư đã có kinh nghiệm**; đồng thời review là **mẫu tự chọn** (người có điều tự muốn nói mới viết).
- **D1 mẫu số là review, không phải người**: một người viết nhiều review → không đọc thành "x người".
- **D1 bị chặn phân trang**: Google chặn `POST /store/getreviews` (HTTP 400) và `batchexecute` (`PlayDataError`) → chỉ lấy được ~20 review đầu mỗi app. Vì vậy corpus là **trang đầu của mỗi app**, không phải toàn bộ lịch sử review.
- **D2 đo bối cảnh thị trường, không đo hành vi người dùng**: cờ ① ③ là ngưỡng nhóm tự đặt, chỉ có cờ ② bám thang chính thức; số liệu ghim một mốc thời gian nên **không suy rộng** cho mọi giai đoạn thị trường (ví dụ 30 ngày Extreme Fear liên tiếp là một giai đoạn đặc biệt).
→ Kiểm lại bằng phỏng vấn / khảo sát nào: khảo sát 36 phản hồi (giữ 26 theo tiêu chí kinh nghiệm dưới 2 năm) + phỏng vấn P01–P03 — xem `evidence/summary.md`, `evidence/survey/README.md`. Điều đã khớp: người mới / ít kinh nghiệm chiếm tỉ lệ lớn trong cả corpus lẫn mẫu khảo sát giữ lại; điều **chưa khớp**: khảo sát cho thấy 9/26 người **đã đặt lệnh cắt lỗ** ở lệnh gần nhất (thêm 12/26 đã xác định mức thoát nhưng chưa đặt cắt lỗ), còn corpus review chỉ có 22/903 dòng nhắc stop-loss → review phản ánh **nỗ lực tìm stop-loss**, không phản ánh việc đặt lệnh cắt lỗ thành công.
