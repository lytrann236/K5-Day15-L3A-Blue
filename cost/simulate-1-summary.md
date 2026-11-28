# Tóm tắt mô phỏng simulate-1@20261128-115415

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 23 | 1 | 549 | 158 | 0.9 | 3.9 |
| dung_vua | 16 | 3 | 1576 | 425 | 2.6 | 11.7 |
| dung_nhieu | 11 | 5 | 2578 | 684 | 4.3 | 19.6 |

Tỉ lệ đạt dùng để tính: 26/26 (100%) — lượt run-5@20261128-114755

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-5.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (300 người) | Chi phí / tháng — cơ sở (700 người) | Chi phí / tháng — cao (1.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.00087 | $0.00087 | $0.00035 | $3.16 | $7.37 | $10.53 | $0.0105 |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0047 | $0.0047 | $0.0019 | $17.00 | $39.66 | $56.66 | $0.0567 |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (2.5) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gemini-3.5-flash-lite. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
