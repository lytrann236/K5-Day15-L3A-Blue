# Tóm tắt mô phỏng simulate-1@20261128-115415

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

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
