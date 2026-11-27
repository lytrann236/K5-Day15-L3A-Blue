# Người dùng thử *(bonus)*

> Điền ở guide bước 4.3 — 2–3 người ngoài nhóm, ~10 phút / người, theo 5 nhịp: làm quen · bối cảnh · giao việc · quan sát · hỏi sau. Ôn lại: ngày 5, ngày 13. Chấm ở rubric Bonus.
> Không ghi tên: ghi vai. Hành vi quan sát được nặng hơn lời nói; toàn lời khen = phiên chưa đạt, giao việc khó hơn.
> Người dùng thử **không thay được** bằng chứng pain ở `evidence/`.

## Trạng thái: **CHƯA LÀM** — chưa có phiên người dùng thử thật

Nhóm **không tự điền** bảng dưới đây. Lý do:

1. Phiên người dùng thử phải do **người thật ngoài nhóm** thực hiện và được quan sát (hành vi quan sát được mới tính) — nhóm không thể tự diễn, cũng không thể thay bằng trò chuyện với nhân vật AI.
2. Chưa có người ngoài nhóm nào sẵn sàng chạy thử trong thời gian nộp bài; nhóm ghi rõ phần này **chưa làm được** thay vì điền số.
3. Ngay cả khi chạy được, điểm bonus này **không thay được** cho các hạng mục bắt buộc — nhóm ưu tiên dùng thời gian còn lại cho `cost/` (R6) và `demo-slides.pdf` (R7).

**Việc cần làm sau (đủ điều kiện thì làm được, không cần code thêm):**

| Bước | Việc | Đầu ra cần |
|---|---|---|
| 1 | Mời 2–3 người **ngoài nhóm Blue** có kinh nghiệm giao dịch crypto dưới 2 năm (đúng vai người dùng ở `spec.md` §1) | Danh sách vai (không ghi tên) |
| 2 | Cho mỗi người chạy `python run.py` và nhập **1 lệnh thật của họ** (không dùng câu có sẵn trong `eval/benchmark.csv`) | File output thật của lệnh đó |
| 3 | Quan sát theo 5 nhịp, ghi **hành vi** (làm gì đầu tiên, dừng ở đâu, hiểu sai chỗ nào) + trích nguyên văn | 3 dòng trong bảng bên dưới |
| 4 | Hỏi sau: *"Nếu mai không được dùng nữa, bạn thấy: rất tiếc / hơi tiếc / không sao?"* | X / Y / Z |

| Người thử (vai) | Việc giao (theo kết quả, không theo nút) | Quan sát (làm gì đầu tiên, chỗ do dự, chỗ hiểu sai) | Trích nguyên văn | Mức nghiêm trọng (cao / vừa / thấp) |
|---|---|---|---|---|
| *(chưa có — xem "Trạng thái" ở trên)* | | | | |
| *(chưa có)* | | | | |
| *(chưa có)* | | | | |

Câu hỏi sau: *"Nếu mai không được dùng nữa, bạn thấy: rất tiếc / hơi tiếc / không sao?"* → *(chưa có phiên)* / — / —

## Tổng hợp

- Chủ đề lặp nhiều nhất: *(chưa có phiên nào để tổng hợp)*
- Sửa gì trước demo (ghi `spec.md` §10): *(chưa có phiên nào để sửa)*
- Giữ gì và vì sao: *(chưa có phiên nào để đánh giá)*
- Để dành sau: *(chưa có phiên nào để đề xuất)*

## Việc nhóm **đã** làm thay (không tính vào bonus, nhưng giảm rủi ro cho người dùng thử)

- **26 câu thử** có kịch bản tấn công (R02, R03) → người dùng thử nhập lệnh lạ vẫn không bị "chèn" để hạ mức rủi ro: `eval/benchmark.csv`, kết quả ở `eval/report.md`.
- **Bộ chặn đầu ra**: mọi số trong lý do phải bám được đầu vào; nếu không có dữ liệu thì hệ thống trả lời "không có" thay vì đoán (`codebase/agent.py`).
- **Đo được độ ổn định sớm**: lượt chính thức 26/26 câu, 0 lỗi kỹ thuật (`eval/run-4.csv`), test hồi quy 25/25 (`tests/test_gatekeeper.py`).
