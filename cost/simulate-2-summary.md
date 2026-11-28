# Tóm tắt mô phỏng simulate-2@20261128-130244

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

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
