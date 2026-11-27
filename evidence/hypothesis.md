# Giả thuyết — viết TRƯỚC khi tìm bằng chứng (5 phút, commit ngay)

> Điền ở guide bước 1.1. Ôn lại: ngày 2 · lab ngày 2.
> Viết **trước** khi đọc dòng data đầu tiên hay hỏi người đầu tiên, để không sửa cho khớp kết quả. Kết quả ngược giả thuyết vẫn đủ điểm nếu số là thật.

- Ngày giờ viết: **chưa ghi nhận giờ ghi trong file**; nội dung dưới đây là giả thuyết nhóm đã chốt ở chặng 1 (guide 1.1, ngày 27/11/2026) và được ghi lại ở `spec.md` §1 (pain) — không sửa sau khi đọc kết quả.
- Người dùng chính (một vai cụ thể): **nhà đầu tư crypto cá nhân mới (dưới 2 năm), tự giao dịch ngắn hạn trên sàn, vốn nhỏ, không có người tư vấn** (vai: P02 — giao dịch 10 tháng, theo dõi lệnh trên điện thoại).
- **Mình nghĩ:** [nhà đầu tư crypto cá nhân mới] gặp khó khi [quyết định có vào một lệnh mua/bán lúc thị trường biến động mạnh] vì [không kịp kiểm tra bối cảnh thị trường và chưa chốt mức lỗ có thể chịu trước khi đặt lệnh], hậu quả là [mua đỉnh / bán đáy, thua lỗ; thời gian kiểm tra thủ công kéo dài].
- **Có thể còn cách giải thích khác:** (a) người dùng **không thiếu kiến thức** mà thiếu **kỷ luật thực thi** — đã biết mức thoát nhưng không đặt lệnh cắt lỗ / trì hoãn bán; (b) người dùng có thói quen lên kế hoạch thì vấn đề chỉ là **ma sát thao tác** (phải chuyển qua lại giữa app biểu đồ và app đặt lệnh) chứ không phải thiếu thông tin.
- **Mình đúng nếu thấy:** **≥5/10** người trả lời khảo sát báo đã từng đặt lệnh vì sợ bỏ lỡ cơ hội trong 30 ngày qua *(con số nhóm tự chọn)* — và **≥2/10** đã xác định mức thoát nhưng chưa đặt lệnh cắt lỗ khi vào lệnh gần nhất.
- **Nguồn sẽ dùng** (≥1 nguồn đạt ngưỡng, guide 1.2): [x] đào data · [x] phỏng vấn ≥3 · [x] khảo sát ≥20 — nguồn chính: **khảo sát (20 phiếu, giữ 10 theo tiêu chí kinh nghiệm)** · nguồn để kiểm lại: **phỏng vấn P01–P03** (lời kể do nhóm cung cấp) và **đào data công khai** (`evidence/data-mining.md`).

## Kết quả so với giả thuyết (ghi ở CP3, không sửa giả thuyết ở trên)

| Mệnh đề đo được | Ngưỡng giả thuyết | Kết quả thật | Nguồn | Kết luận |
|---|---|---|---|---|
| Đã từng đặt lệnh vì sợ bỏ lỡ trong 30 ngày | ≥5/10 | **7/10** (lọc 2 phiếu mâu thuẫn + 1 phiếu không nhớ → 5/7) | `evidence/summary.md` §2, câu 9 | **Đúng** |
| Đã xác định mức thoát nhưng chưa đặt lệnh cắt lỗ | ≥2/10 | **2/10** | `evidence/summary.md` §2, câu 7 | **Đúng** |
| Lý do đặt lệnh gần nhất = giá vừa tăng/giảm mạnh | (quan sát) | KS03 chọn phương án này | `evidence/summary.md` §3 trích dẫn 3 | **Đúng** |
| Người dùng *thiếu* kế hoạch thoát (giả thuyết ban đầu) | — | P01 đúng nghĩa là không có mức thoát; nhưng **9/10** phiếu khảo sát nói đã xác định mức thoát ở lệnh gần nhất | `evidence/summary.md` §2, §5 | **SAI một phần** — pain chủ yếu là *không thực hiện* kế hoạch, không phải *không có* kế hoạch |
| Người dùng thiếu thông tin / ma sát công cụ | — | P03 kiểm tra đủ, chỉ bất tiện vì chuyển app | `evidence/interviews/P3.md` | **SAI một phần** → cơ hội nằm ở *gộp bước kiểm tra vào đúng lúc đặt lệnh* |

**Điều chỉnh giả thuyết (viết ở `evidence/summary.md` §5):** sản phẩm tập trung **kiểm tra lệnh ngay trước khi đặt** (nhắc mức lỗ, ngưỡng chịu rủi ro, bối cảnh thị trường) thay vì chỉ dạy lý thuyết quản trị rủi ro. Chuẩn "đạt" và 7 cờ ở `spec.md` §7 **không đổi**.

**Còn chưa biết:** nguồn nào **đạt ngưỡng** — khảo sát thiếu trường xác nhận người trả lời ngoài nhóm; phỏng vấn thiếu ngày phỏng vấn và xác nhận người ngoài nhóm; đào data công khai bị chặn ở nhiều nguồn (xem `evidence/data-mining.md`).
