> ARCHIVE: [README.md](README.md) contains the current record (2026-11-28). This file is retained as an earlier snapshot.

# Khảo sát — log và trạng thái nguồn

> Nguồn khảo sát của nhóm. **Trạng thái: CHƯA đạt ngưỡng** (xem §4) — file này ghi lại đúng những gì đã xác nhận được, không tự bịa câu hỏi hay câu trả lời.
> Số chính + trích dẫn đã chép sang `evidence/summary.md` §2–§3.

## 1. Kênh & thời gian

| Mục | Nội dung |
|---|---|
| Link form | [Google Form](https://docs.google.com/forms/d/e/1FAIpQLSe7hTPWk5RsTHOFn9AzoK6KGiVB9h3bDMPAw3p6qHW9CK2hWA/formResponse) (do nhóm cung cấp) |
| Bản xuất kết quả | `Khảo sát thói quen kiểm tra trước khi đặt lệnh crypto _ Nhóm Blue (Câu trả lời).xlsx` — **nằm ngoài repo** (thư mục cha), nhóm cung cấp, đã đọc và đối chiếu ngày **27/11/2026** |
| Quy mô | **20 phản hồi · 11 cột** |
| Kênh gửi | Google Form (nhóm gửi link cho lớp/khoá) |
| Thời gian mở / chốt | *(chưa được nhóm ghi nhận trong repo)* |

## 2. Cách chọn mẫu phân tích (ghi trước khi tổng hợp)

- Tiêu chí giữ lại: **có kinh nghiệm giao dịch từ dưới 6 tháng đến dưới 2 năm** (đúng nhóm người dùng của lát cắt ở `spec.md` §1).
- Cách chọn: giữ theo **thứ tự dòng trong file xuất**.
- Loại: **9 người chưa từng đặt lệnh** + **1 người từ 2 năm trở lên** → còn **10 phản hồi**, gán mã **KS01–KS10** (mã gán theo thứ tự 10 phiếu giữ lại).
- Không gom số giữa khảo sát và phỏng vấn (chưa biết 3 người phỏng vấn có thuộc mẫu khảo sát hay không).

## 3. Những gì đã xác nhận được từ bản xuất

**Số đếm (mẫu số 10 người → ghi x/10, không ghi %):**

| Câu | Kết quả |
|---|---|
| Câu 7 — khi vào lệnh gần nhất, đã đặt lệnh cắt lỗ chưa? | **7/10** đã đặt lệnh cắt lỗ · **2/10** đã xác định mức thoát nhưng chưa đặt lệnh cắt lỗ · **1/10** không nhớ · **0** chọn "chưa xác định mức giá cụ thể" |
| Câu 9 — trong 30 ngày qua có đặt lệnh vì sợ bỏ lỡ cơ hội không? | **7/10** có · **2/10** không lần nào · **1/10** không nhớ. Lọc 2 phiếu mâu thuẫn và 1 phiếu không nhớ → còn **5/7** người báo có hành vi đó |
| Câu 8 — sẵn lòng trao đổi thêm? | **5/10** sẵn lòng |

**Câu trả lời nguyên văn (đã bỏ tên, giữ mã):**

| Mã | Câu | Trích nguyên văn |
|---|---|---|
| KS02 | 4 | “Đã có kế hoạch từ trước” (lý do đặt lệnh gần nhất) |
| KS03 | 4 | “Giá vừa tăng hoặc giảm mạnh” (lý do đặt lệnh gần nhất) |
| KS08 | 6 | “Trên 15 phút” (thời gian kiểm tra trước khi đặt lệnh) |
| KS05 | 7 | “Có, đã xác định mức giá nhưng chưa đặt lệnh cắt lỗ khi vào lệnh” |
| KS10 | 8 | “mình cần có trợ lý để hỗ trợ ra quyết định” |

**Ghi nhận mâu thuẫn (giữ nguyên câu trả lời gốc, không tự sửa):**

- **KS01** — ở một câu chọn thời gian “Không kiểm tra”, nhưng ở câu trước có chọn “Mức lỗ có thể chịu”.
- **KS09** — ghi lệnh gần nhất cách hơn 30 ngày trước, nhưng báo 1–3 lệnh trong 30 ngày qua.

## 4. Vì sao nguồn này **chưa** đánh dấu đạt ngưỡng

Ngưỡng khảo sát của rubric: **≥ 20 người ngoài nhóm, đúng người dùng, giữ log đủ câu hỏi và từng câu trả lời**. Ba điểm chưa đạt:

1. **Chưa có trường xác nhận người trả lời ngoài nhóm** → 20 phiếu không thể khẳng định là 20 người ngoài nhóm.
2. **Chỉ giữ 10/20 phiếu** đúng đối tượng theo tiêu chí kinh nghiệm → mẫu phân tích là 10 người, không phải 20.
3. **Chưa commit được log từng câu trả lời**: bản xuất gốc nằm ngoài repo và **không có trong working copy hiện tại**; nhóm không thể xác nhận từng dòng còn lại mà không bịa.
   → Vì vậy `evidence/survey/` **không có** `results.csv` đầy đủ. File này chỉ ghi những gì đã được xác nhận ở §3.

**Việc cần làm sau (không làm được trong lần này):** nhóm bổ sung cột xác nhận “tôi không thuộc nhóm Blue” vào form của lần sau, dùng form này để hỏi thêm để đủ ≥ 20 phiếu **ngoài nhóm**, rồi commit `results.csv` đã ẩn danh (bỏ họ tên, email, mã học viên).

## 5. Nguồn này đóng góp gì cho bằng chứng pain

- Là **nguồn định lượng chính về hành vi người dùng** (tần suất vào lệnh cảm xúc, tỉ lệ “biết mức thoát nhưng chưa đặt cắt lỗ”) → dùng cho bảng impact ở `spec.md` §2 và cho kết luận “giả thuyết cần điều chỉnh” ở `evidence/hypothesis.md`.
- Là **nguồn thứ hai kiểm lại** nguồn phỏng vấn (P01/P02) và nguồn đào data (review) — xem `evidence/summary.md` §4.
