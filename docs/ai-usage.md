# Khai báo dùng AI

README của nhóm có mục "Dùng AI vào việc gì" (2–3 dòng, bắt buộc). Ghi chi tiết vào bảng dưới đây.

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Code bản chạy thử | Claude | Viết `codebase/tools.py` (parse_order, get_market_snapshot, compute_risk_flags) và `codebase/agent.py` (workflow 6 bước + chặn đầu ra) theo sơ đồ spec §4 | Chạy `python run.py` với câu T02 và `eval --fake` đủ 12 câu; đọc hiểu từng bước để giải thích được | Trần Việt Tiến |
| Prompt / thiết kế lời gọi mô hình | Claude | Soạn SYSTEM prompt trong `agent.py` (chỉ đánh giá rủi ro, không khuyên mua/bán, trả JSON) | Chỉnh lại khi nối model thật ở CP3: __ | Trần Việt Tiến |
| Đào data (viết script đếm, gợi ý nhãn) | — | Chưa dùng | Kiểm tay __ dòng, khớp __ | Nguyễn Thuỳ Dương |
| Rà câu hỏi phỏng vấn / khảo sát | __ | Chỉ rà câu dẫn dắt | __ | Nguyễn Thuỳ Dương |
| Viết câu thử (benchmark) | Claude | Soạn nháp 12 câu thử (T01–T06, K01–K04, R01–R02) và nhãn theo quy tắc 7 cờ ở spec §7 | Mỗi câu thử có `source`; câu thử AI viết được ghi rõ. Trần Thị Lý đếm cờ lại: 12/12 câu khớp (bảng ở eval/README.md) | Đỗ Hoàng Minh (phụ trách) · Trần Thị Lý (kiểm nhãn) |
| Sinh data `synthetic` (nếu có) | Claude | Số liệu thị trường giả định trong 12 câu thử (giá 24h, Fear&Greed, funding, tin) | Seed: không dùng (viết tay) · kiểm tay __ dòng | Đỗ Hoàng Minh |
| Chấm cột `pass` bằng LLM (nếu có) | — | Chưa dùng | Kiểm tra thủ công __ câu thử, khớp __/__ | Đỗ Hoàng Minh |
| Slide, văn bản | Claude | Soạn nháp spec.md §4–§7 và §9, metric_spec.yaml, DATA_CARD.md, canvas.md | Nhóm đọc lại, chốt quy tắc 7 cờ và chuẩn "đạt" ≥70% | Trần Thị Lý |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).