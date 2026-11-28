# Tóm tắt mô phỏng simulate-3@20261128-123458

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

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
