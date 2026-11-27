# Reflection — Trần Thị Lý

1. **Vai trò + phần mình làm:** Đội trưởng. Tôi điều phối lịch 15 ngày, viết và chốt `spec.md` (kiến trúc §4, chuẩn "đạt" §7, changelog §10) và nộp các checkpoint (CP1–CP4). Các commit chính: `e1deade` (nền định lượng + API thị trường thật + guardrail), `0a236ce` (mở rộng 26 câu), `1465a24` (lượt 2 + 3 nhóm lỗi + 4 test hồi quy), `a19c405` (lượt 4 26/26 + đào data + hồ sơ đánh giá).

2. **AI hỗ trợ tôi thế nào:** Tôi dùng AI để quét lỗi trong `codebase/agent.py` và đọc lại `spec.md` sau mỗi lần sửa. Chỗ phải sửa lại output AI: khi AI tóm tắt "lý do không dẫn số → đã sửa" thì tôi không tin ngay, phải mở `eval/run-2.csv` đối chiếu từng câu; và các đề xuất "thêm thư viện" (ví dụ `ccxt`, `pandas`) đều bị tôi bác vì đề bài chỉ cho phép thư viện chuẩn của Python.

3. **Một câu thử trượt của nhóm và bài học:** Lượt 2, câu **K07** (LONG BTC 5x, ký quỹ 200 USD, vốn 2000 USD, không stop-loss) trượt vì lý do không dẫn con số nào. Bài học: một lý do đúng về mặt định tính vẫn là lý do **vô dụng** nếu người dùng không dùng nó để hành động — từ đó cờ "không stop-loss" bắt buộc phải kèm số tiền và số vốn, và tôi ghi rõ trong `eval/report.md` §3 rằng điểm phải đo là lời văn có số, không phải mức rủi ro đúng hay sai.
