# Chi phí khi dùng thật

> Điền ở guide bước 4.2, nộp ở CP4 14:30 Thứ Bảy 28/11. Ôn lại: ngày 13, ngày 1, ngày 14 · lab ngày 13, lab ngày 14. Chấm ở rubric R6.
> Số **không điền tay**: điền `cost/personas.yaml` → `python run.py simulate` → chép bảng trong `cost/simulate-N-summary.md` vào đây.
> Lúc build dùng gói miễn phí vẫn tính theo **giá gói trả phí** — đây là chi phí cho lúc đưa vào dùng thật.

## 1. Đầu vào

- **Persona** (`cost/personas.yaml`): 3 kiểu — `dung_it` 50% · 4 phiên/người/tháng · 1 lượt hỏi/phiên · `dung_vua` 30% · 10 phiên/tháng · 3 lượt hỏi · `dung_nhieu` 20% · 20 phiên/tháng · 5 lượt hỏi. Nguồn: khảo sát (mẫu 26 phản hồi phù hợp trong 36 phiếu, `evidence/survey/README.md` + `evidence/summary.md`) + phỏng vấn P01–P03 (`evidence/interviews/`); phần **chưa có mẫu đo trực tiếp** ghi rõ *(tự ước tính)*.
- **Số người dùng thật** 3 kịch bản: thấp **50.000** · cơ sở **200.000** · cao **1.000.000**. Nguồn quy mô (track E — nhóm nhắm tới là nhà đầu tư crypto cá nhân ở Việt Nam): khảo sát **"Khảo sát nhà đầu tư tài sản mã hóa Việt Nam 2025"** (IVY + VSDC + Chainalysis) qua Vietstock 31/07/2025 — **khoảng 17 triệu người Việt sở hữu tiền mã hóa** (tính đến cuối 2024), link `https://vietstock.vn/2025/07/so-nguoi-choi-tien-ma-hoa-viet-nam-nhieu-gap-doi-nha-dau-tu-chung-khoan-4260-1335601.htm` (xem 28/11/2026). Ba kịch bản = phần nhóm nhắm tới trong quy mô đó, tỉ lệ *(tự ước tính)*: ~0,3% · ~1,2% · ~6%. **Không** dùng số lớp/khoá (guide 4.2 cấm chép cho track B–F).
- **Giá** (USD / 1 triệu token, giá chuẩn từ bảng giá chung K5, xem **25/11/2026**): `gemini-3.5-flash-lite` ($0,30 vào · $2,50 ra) · `gemini-4-hydrogen` ($1,50 vào · $7,50 ra). Nguồn: `de-bai/further-reading/model-prices.md` · `https://ai.google.dev/gemini-api/docs/pricing`.
- **Tỉ lệ đạt dùng để tính:** **26/26 (100%)**, lượt `run-5@20261128-114755`, model `gemini-3.5-flash-lite` (`eval/run-5.csv`). Chọn lượt này để cùng model với mô phỏng. **Sai khác rubric R6:** rubric yêu cầu tỉ lệ đạt của lượt 2 (cùng model), nhưng `run-2` là `glm-5.2`; nhóm chỉ có API key Gemini nên không thể đo cùng model với `run-2`. Không đổi tên hay sửa lịch sử lượt chạy; kết quả dưới đây không đáp ứng điều kiện “lượt 2” theo nghĩa đen.
- Token đo từ API `gemini-3.5-flash-lite`; chi phí tính theo giá trả phí của model này và model so sánh `gemini-4-hydrogen`. Giá model thứ hai là kịch bản so sánh, không phải model đã chạy trong mô phỏng.

## 2. Kết quả mô phỏng

Nhóm chạy **hai lượt mô phỏng 50 phiên chính** (cùng seed 42, cùng persona) trên **hai model khác nhau** — mỗi lượt một bảng chi phí riêng — cộng **một lượt lặp lại** (`simulate-1`, y hệt `simulate-3`) để đo độ ổn định của phép đo. Bảng dưới **chép nguyên văn** từ `cost/simulate-N-summary.md` (file do `python run.py simulate` sinh ra), không gõ tay số.

### Lượt `simulate-2` — đo trên model `glm-5.2` (bản chạy thử của nhóm)

Lượt mô phỏng: `cost/simulate-2.csv` · run ID `simulate-2@20261128-130244` · 50 phiên (seed 42) · model đo: glm-5.2 · 50 phiên không lỗi, 0 phiên lỗi.

Tỉ lệ đạt lấy từ **lượt 2** (`eval/run-2.csv`) — đúng điều kiện rubric R6 (tỉ lệ đạt của lượt 2, cùng model với lượt mô phỏng).

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 23 | 1 | 2693 | 2311 | 0.9 | 3.9 |
| dung_vua | 16 | 3 | 7740 | 7006 | 2.6 | 11.7 |
| dung_nhieu | 11 | 5 | 12352 | 11100 | 4.3 | 19.6 |

Tỉ lệ đạt dùng để tính: 25/26 (96%) — lượt run-2@20261128-041057

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-2.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (50.000 người) | Chi phí / tháng — cơ sở (200.000 người) | Chi phí / tháng — cao (1.000.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.0102 (≈ 264 ₫) | $0.0106 (≈ 275 ₫) | $0.0042 (≈ 109 ₫) | $6,228.29 (≈ 160.937.844 ₫) | $24,913.15 (≈ 643.751.377 ₫) | $124,565.76 (≈ 3.218.756.885 ₫) | $0.1246 (≈ 3.219 ₫) |
| gemini-3.5-flash-lite (vào 0.3 · ra 2.5 $/1M) | $0.0163 (≈ 421 ₫) | $0.0169 (≈ 438 ₫) | $0.0067 (≈ 174 ₫) | $9,925.40 (≈ 256.470.662 ₫) | $39,701.62 (≈ 1.025.882.650 ₫) | $198,508.09 (≈ 5.129.413.248 ₫) | $0.1985 (≈ 5.129 ₫) |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0528 (≈ 1.363 ₫) | $0.0549 (≈ 1.418 ₫) | $0.0218 (≈ 563 ₫) | $32,116.60 (≈ 829.887.246 ₫) | $128,466.41 (≈ 3.319.548.983 ₫) | $642,332.06 (≈ 16.597.744.914 ₫) | $0.6423 (≈ 16.598 ₫) |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (2.5) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: glm-5.2. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
- Tỷ giá: 1 USD = 25.839.82 ₫ (open.er-api.com/v6/latest/USD — tỷ giá USD/VND cập nhật lúc 00:02 UTC ngày 28/11/2026 (xem 28/11/2026): https://open.er-api.com/v6/latest/USD).

### Lượt `simulate-3` — đo trên model `gemini-3.5-flash-lite` (nhóm chạy thêm)

Lượt mô phỏng: `cost/simulate-3.csv` · run ID `simulate-3@20261128-123458` · 50 phiên (seed 42) · model đo: gemini-3.5-flash-lite · 50 phiên không lỗi, 0 phiên lỗi.

Tỉ lệ đạt lấy từ **lượt 5** (`eval/run-5.csv`, cùng model `gemini-3.5-flash-lite`) — `run-2` chạy bằng `glm-5.2` nên không dùng được làm tỉ lệ cùng model. Sai khác rubric R6 được ghi công khai ở đây và ở `spec.md` §8.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 23 | 1 | 549 | 153 | 0.9 | 3.9 |
| dung_vua | 16 | 3 | 1576 | 429 | 2.6 | 11.7 |
| dung_nhieu | 11 | 5 | 2578 | 661 | 4.3 | 19.6 |

Tỉ lệ đạt dùng để tính: 26/26 (100%) — lượt run-5@20261128-114755

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-5.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (50.000 người) | Chi phí / tháng — cơ sở (200.000 người) | Chi phí / tháng — cao (1.000.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.00086 (≈ 22 ₫) | $0.00086 (≈ 22 ₫) | $0.00034 (≈ 9 ₫) | $519.33 (≈ 13.419.461 ₫) | $2,077.33 (≈ 53.677.845 ₫) | $10,386.65 (≈ 268.389.224 ₫) | $0.0104 (≈ 268 ₫) |
| gemini-3.5-flash-lite (vào 0.3 · ra 2.5 $/1M) | $0.0013 (≈ 33 ₫) | $0.0013 (≈ 33 ₫) | $0.00051 (≈ 13 ₫) | $771.41 (≈ 19.933.211 ₫) | $3,085.66 (≈ 79.732.846 ₫) | $15,428.29 (≈ 398.664.229 ₫) | $0.0154 (≈ 399 ₫) |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0046 (≈ 120 ₫) | $0.0046 (≈ 120 ₫) | $0.0018 (≈ 47 ₫) | $2,798.39 (≈ 72.309.929 ₫) | $11,193.57 (≈ 289.239.715 ₫) | $55,967.83 (≈ 1.446.198.574 ₫) | $0.0560 (≈ 1.446 ₫) |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (2.5) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gemini-3.5-flash-lite. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
- Tỷ giá: 1 USD = 25.839.82 ₫ (open.er-api.com/v6/latest/USD — tỷ giá USD/VND cập nhật lúc 00:02 UTC ngày 28/11/2026 (xem 28/11/2026): https://open.er-api.com/v6/latest/USD).

### Lượt `simulate-1` — **lặp lại** y hệt lượt `simulate-3` (cùng model, cùng seed)

Lượt mô phỏng: `cost/simulate-1.csv` · run ID `simulate-1@20261128-115415` · 50 phiên (seed 42) · model đo: gemini-3.5-flash-lite · 50 phiên không lỗi, 0 phiên lỗi.

Lượt **lặp lại**: cùng seed 42, cùng persona, cùng model `gemini-3.5-flash-lite` như lượt `simulate-3` → dùng làm **bằng chứng độ ổn định của phép đo chi phí**, **không phải** model mới hay lượt mới để so sánh. Tỉ lệ đạt lấy từ **lượt 5** (`eval/run-5.csv`, cùng model).

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 23 | 1 | 549 | 158 | 0.9 | 3.9 |
| dung_vua | 16 | 3 | 1576 | 425 | 2.6 | 11.7 |
| dung_nhieu | 11 | 5 | 2578 | 684 | 4.3 | 19.6 |

Tỉ lệ đạt dùng để tính: 26/26 (100%) — lượt run-5@20261128-114755

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-5.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (50.000 người) | Chi phí / tháng — cơ sở (200.000 người) | Chi phí / tháng — cao (1.000.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.00087 (≈ 22 ₫) | $0.00087 (≈ 22 ₫) | $0.00035 (≈ 9 ₫) | $526.29 (≈ 13.599.265 ₫) | $2,105.16 (≈ 54.397.058 ₫) | $10,525.82 (≈ 271.985.290 ₫) | $0.0105 (≈ 272 ₫) |
| gemini-3.5-flash-lite (vào 0.3 · ra 2.5 $/1M) | $0.0013 (≈ 33 ₫) | $0.0013 (≈ 33 ₫) | $0.00051 (≈ 13 ₫) | $783.01 (≈ 20.232.884 ₫) | $3,132.05 (≈ 80.931.534 ₫) | $15,660.24 (≈ 404.657.672 ₫) | $0.0157 (≈ 405 ₫) |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0047 (≈ 121 ₫) | $0.0047 (≈ 121 ₫) | $0.0019 (≈ 48 ₫) | $2,833.18 (≈ 73.208.945 ₫) | $11,332.73 (≈ 292.835.781 ₫) | $56,663.67 (≈ 1.464.178.905 ₫) | $0.0567 (≈ 1.464 ₫) |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (2.5) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gemini-3.5-flash-lite. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
- Tỷ giá: 1 USD = 25.839.82 ₫ (open.er-api.com/v6/latest/USD — tỷ giá USD/VND cập nhật lúc 00:02 UTC ngày 28/11/2026 (xem 28/11/2026): https://open.er-api.com/v6/latest/USD).

Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt — **không coi như đạt 100%** (lượt `simulate-2` dùng 25/26 của lượt 2; lượt `simulate-3` và lượt lặp `simulate-1` dùng 26/26 của lượt 5 cùng model).

## 3. So với impact

- Impact / người / tháng (`spec.md` §2): **30 phút / người / tháng** (22 người tham chiếu × 2 lần × 15 phút = 660 phút/tháng; là giả định ước tính, chưa đo thời gian tiết kiệm thực tế).

- Chi phí / người / tháng (cơ sở 200.000 người · lượt `simulate-2` · model `gemini-3.1-flash-lite`): **$0.1246 (≈ 3.219 ₫)**
- Chi phí / người / tháng (cơ sở 200.000 người · lượt `simulate-2` · model `gemini-3.5-flash-lite`): **$0.1985 (≈ 5.129 ₫)**
- Chi phí / người / tháng (cơ sở 200.000 người · lượt `simulate-2` · model `gemini-4-hydrogen`): **$0.6423 (≈ 16.598 ₫)**
- Chi phí / người / tháng (cơ sở 200.000 người · lượt `simulate-3` · model `gemini-3.1-flash-lite`): **$0.0104 (≈ 268 ₫)**
- Chi phí / người / tháng (cơ sở 200.000 người · lượt `simulate-3` · model `gemini-3.5-flash-lite` (model thật sự đã chạy)): **$0.0154 (≈ 399 ₫)**
- Chi phí / người / tháng (cơ sở 200.000 người · lượt `simulate-3` · model `gemini-4-hydrogen`): **$0.0560 (≈ 1.446 ₫)**

- **Kết luận — lượt `simulate-2` (model `gemini-3.1-flash-lite`):** chi phí model **$0.0102 / phiên** → **$0.1246 (≈ 3.219 ₫) / người / tháng** ở kịch bản cơ sở; với 22 người tham chiếu ở `spec.md` §2 là **$2.74 / tháng**, trong khi impact ước tính là **660 phút người dùng / tháng** cho nhóm đó. Đổi lại **1 phút** thời gian người dùng chỉ cần trị giá trên **$0.0042 / phút** là hòa vốn. (Đây mới là chi phí *model*; chưa gồm hosting, lưu trữ và giờ công người duyệt — xem §4.)
- **Kết luận — lượt `simulate-3` (model `gemini-3.1-flash-lite`):** chi phí model **$0.00086 / phiên** → **$0.0104 (≈ 268 ₫) / người / tháng** ở kịch bản cơ sở; với 22 người tham chiếu ở `spec.md` §2 là **$0.2288 / tháng**, trong khi impact ước tính là **660 phút người dùng / tháng** cho nhóm đó. Đổi lại **1 phút** thời gian người dùng chỉ cần trị giá trên **$0.00035 / phút** là hòa vốn. (Đây mới là chi phí *model*; chưa gồm hosting, lưu trữ và giờ công người duyệt — xem §4.)
- **Độ ổn định — lượt lặp `simulate-1` so với `simulate-3`** (cùng seed 42, cùng persona, cùng model `gemini-3.5-flash-lite`): token vào khớp tuyệt đối **50/50 phiên**, token vào trung bình lệch **+0.00%**, token ra trung bình lệch **+1.79%**; chi phí / người / tháng (cơ sở, model `gemini-3.5-flash-lite`): **$0.0157 (≈ 405 ₫)** so với **$0.0154 (≈ 399 ₫)** của lượt `simulate-3` → phép đo chi phí **ổn định**, chênh lệch do câu trả lời dài/ngắn khác nhau chứ không phải do cấu hình khác.

## 4. *(Muốn sâu hơn, không bắt buộc)*

### 4a. Bảng độ nhạy — mỗi thay đổi gạt chi phí bao nhiêu

| Kịch bản | Chi phí / phiên | Chi phí / task thành công |
|---|---:|---:|
| simulate-2 · `gemini-3.1-flash-lite` — như đo | $0.0102 | $0.0106 |
| simulate-2 · `gemini-3.1-flash-lite` — cắt 30% token vào | $0.0097 | $0.0101 |
| simulate-2 · `gemini-3.5-flash-lite` — như đo | $0.0163 | $0.0169 |
| simulate-2 · `gemini-3.5-flash-lite` — cắt 30% token vào | $0.0157 | $0.0163 |
| simulate-2 · `gemini-4-hydrogen` — như đo | $0.0528 | $0.0549 |
| simulate-2 · `gemini-4-hydrogen` — cắt 30% token vào | $0.0499 | $0.0519 |
| simulate-3 · `gemini-3.1-flash-lite` — như đo | $0.00086 | $0.00086 |
| simulate-3 · `gemini-3.1-flash-lite` — cắt 30% token vào | $0.00076 | $0.00076 |
| simulate-3 · `gemini-3.5-flash-lite` (model thật sự đã chạy) — như đo | $0.0013 | $0.0013 |
| simulate-3 · `gemini-3.5-flash-lite` (model thật sự đã chạy) — cắt 30% token vào | $0.0012 | $0.0012 |
| simulate-3 · `gemini-3.5-flash-lite` — cache 50% token vào (giá cache 25%) | $0.0011 | $0.0011 |
| simulate-3 · `gemini-4-hydrogen` — như đo | $0.0046 | $0.0046 |
| simulate-3 · `gemini-4-hydrogen` — cắt 30% token vào | $0.0040 | $0.0040 |

Nguồn: token trung bình đo từ `cost/simulate-2.csv` · `cost/simulate-3.csv` (mỗi lượt 50 phiên không lỗi) ·
giá lấy từ `cost/personas.yaml` · tỉ lệ đạt theo từng lượt (lượt 2: 96,2% · lượt 5: 100%).
Cắt ngữ cảnh và cache là *(tự ước tính)*: giả định cắt 30% token vào và giá cache bằng 25% giá token vào.

### 4b. Điểm hòa vốn — 1 phút thời gian người dùng trị giá bao nhiêu?

| Lượt · model | Chi phí / người / tháng | Hòa vốn nếu 1 phút người dùng ≥ |
|---|---:|---:|
| simulate-2 · `gemini-3.1-flash-lite` | $0.1246 | $0.0042 |
| simulate-2 · `gemini-3.5-flash-lite` | $0.1985 | $0.0066 |
| simulate-2 · `gemini-4-hydrogen` | $0.6423 | $0.0214 |
| simulate-3 · `gemini-3.1-flash-lite` | $0.0104 | $0.00035 |
| simulate-3 · `gemini-3.5-flash-lite` | $0.0154 | $0.00051 |
| simulate-3 · `gemini-4-hydrogen` | $0.0560 | $0.0019 |
| simulate-1 · `gemini-3.1-flash-lite` | $0.0105 | $0.00035 |
| simulate-1 · `gemini-3.5-flash-lite` | $0.0157 | $0.00052 |
| simulate-1 · `gemini-4-hydrogen` | $0.0567 | $0.0019 |

Số phiên / người / tháng = **9.0** và số lượt hỏi / người / tháng = **31.0**
(share-weighted từ `cost/personas.yaml`: dung_it 2.0 phiên/người/tháng · dung_vua 3.0 phiên/người/tháng · dung_nhieu 4.0 phiên/người/tháng).

### 4c. Chi phí ngoài model (chưa đo trong lượt này)

- Hosting / lưu trữ: bản chạy thử là CLI + API công khai của Binance/Alternative.me → **chưa có chi phí hạ tầng riêng**; nếu đóng gói thành dịch vụ thì có chi phí server, lưu trữ log và theo dõi.
- Giờ công người duyệt: hệ thống **không** có bước người duyệt trước khi trả lời → **0 phút công người duyệt** cho một lượt hỏi; người dùng tự quyết định đặt lệnh.
- Chi phí cơ hội của người dùng: **chưa đo** — cần phiên người dùng thử (mục bonus ở `validation/log.md`, chưa làm).

### 4d. Quy mô nào thì bài toán còn đáng làm?

Với model rẻ nhất trong hai lượt (`gemini-3.1-flash-lite`), chi phí / người / tháng ở kịch bản cơ sở là **$0.0104 (≈ 268 ₫)** — tức chi phí model
**không phải ràng buộc** ở bất kỳ kịch bản quy mô nào trong bảng §2 (kể cả cao nhất). Ràng buộc thật sự của bài toán là
**độ chính xác của mức rủi ro**, **chi phí ngoài model** và **mức tiết kiệm thời gian chưa đo được**, không phải tiền gọi API.

### 4e. Độ trễ và độ ổn định của các lượt mô phỏng

- Lượt `simulate-2` (model glm-5.2): trễ trung bình **101.4 s / phiên** · gọi model **2.2** lần/phiên · gọi công cụ **9.9** lần/phiên · phiên lỗi **0/50**.
- Lượt `simulate-3` (model gemini-3.5-flash-lite): trễ trung bình **3.2 s / phiên** · gọi model **2.2** lần/phiên · gọi công cụ **9.9** lần/phiên · phiên lỗi **0/50**.
- Lượt `simulate-1` (model gemini-3.5-flash-lite): trễ trung bình **2.5 s / phiên** · gọi model **2.2** lần/phiên · gọi công cụ **9.9** lần/phiên · phiên lỗi **0/50**.
