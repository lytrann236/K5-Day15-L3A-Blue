  # Tổng hợp bằng chứng pain

> Điền ở guide bước 1.2, xong trước **CP3 10:00 Thứ Bảy 28/11**. Chấm ở rubric R1.
> Ba nguồn ngang nhau — tối thiểu **≥1 nguồn đạt ngưỡng**. Mạnh nhất: đào data ra insight → hỏi người dùng để kiểm lại (hoặc ngược lại).

## 1. Nguồn đã dùng

- Link Google Form khảo sát do nhóm cung cấp: [Form khảo sát](https://docs.google.com/forms/d/e/1FAIpQLSe7hTPWk5RsTHOFn9AzoK6KGiVB9h3bDMPAw3p6qHW9CK2hWA/formResponse).
- Bản xuất kết quả do nhóm cung cấp: `Khảo sát thói quen kiểm tra trước khi đặt lệnh crypto _ Nhóm Blue (Câu trả lời).xlsx` (nằm tại thư mục cha của repo). Đã đọc và đối chiếu ngày 27/11/2026: 20 phản hồi, 11 cột. File gốc được giữ nguyên ngoài repo; log những gì đã xác nhận được nằm ở `evidence/survey/log.md` (chưa có `results.csv` đầy đủ vì bản xuất không có trong working copy — ghi rõ trong log).
- Cách chọn mẫu phân tích: giữ người có kinh nghiệm từ dưới 6 tháng đến dưới 2 năm, theo thứ tự dòng trong file; loại 9 người chưa từng đặt lệnh và 1 người từ 2 năm trở lên. Còn 10 phản hồi, gán KS01–KS10. Chưa có trường xác nhận người trả lời ngoài nhóm.
- Đối chiếu file gốc: câu 7 có 7/10 đã đặt cắt lỗ, 2/10 xác định mức thoát nhưng chưa đặt cắt lỗ, 1/10 không nhớ; câu 9 có 7/10 báo ít nhất một lần sợ bỏ lỡ, 2/10 không lần nào, 1/10 không nhớ. Có 5/10 người sẵn lòng trao đổi thêm. Các số này khớp phần tổng hợp bên dưới.
- Kiểm tra chất lượng bổ sung: KS01 chọn thời gian “Không kiểm tra” nhưng ở câu trước có chọn “Mức lỗ có thể chịu”; KS09 ghi lệnh gần nhất hơn 30 ngày trước nhưng báo 1–3 lệnh trong 30 ngày qua. Giữ nguyên phản hồi gốc và ghi nhận mâu thuẫn, không tự sửa câu trả lời.

| Nguồn | Đạt ngưỡng? | File |
|---|---|---|
| Đào data (x/N, %, cách đếm chạy lại được, ≥5 ví dụ) | ☑ — đủ x/N + %, script trong repo, 10 ví dụ có nguồn. **Tín hiệu pain trong review yếu** (P1–P4 chỉ 4/903); nguồn định lượng chính về hành vi người dùng là khảo sát | `evidence/data-mining.md` + `evidence/count_reviews.py` + `evidence/count_market.py` |
| Phỏng vấn (≥3 người ngoài nhóm, đúng người dùng) | ☐ — có 3 lời kể nhưng **chưa có ngày phỏng vấn, chưa xác nhận người ngoài nhóm, chưa xác nhận sự kiện trong 1 tháng qua** | `evidence/interviews/P1.md`… |
| Khảo sát (≥20 người ngoài nhóm, đúng người dùng) | ☐ — có 20 phiếu nhưng **chưa xác nhận người ngoài nhóm**, chỉ giữ 10 phiếu đúng đối tượng và **chưa có log ẩn danh trong `evidence/survey/`** | `evidence/survey/` |

## 2. Số chính

- Đào data: 2 tập công khai, đều chạy lại được bằng script trong repo (`evidence/count_reviews.py`, `evidence/count_market.py`). **D1 — review Google Play: 46 app, 912 review thô → N = 903 review** (loại 1 boilerplate + 8 review template trùng giữa nhiều app). Nhãn: P1 FOMO 2/903 (0,22%) · P2 không stop-loss 2/903 (0,22%) · P3 bán thảm họa 0/903 · P4 không kế hoạch 0/903 · S1 có nhắc stop-loss 22/903 (2,44%) · S2 đuổi giá 2/903 (0,22%) · S3 nhắc lỗ/mất tiền 48/903 (5,32%) · S4 tự nhận là người mới 62/903 (6,87%) · S5 đòn bẩy/margin 20/903 (2,21%). **D2 — số liệu thị trường (ghim 2026-11-27T00:00Z):** cờ biến động >10% 18/529 cặp (3,40%) · Fear & Greed cực đoan 14/30 ngày (46,67%, toàn bộ là Extreme Fear) · |funding| > 0,05% 3.712/86.059 sự kiện (4,31%) = 233/522 hợp đồng từng chạm ngưỡng (44,64%). Chi tiết, cách chọn mẫu và 10 ví dụ có nguồn: `evidence/data-mining.md`.
- Phỏng vấn: Có 3 lời kể P01–P03 do nhóm cung cấp. P01 chưa xác định mức thoát khi mua; P02 đã nghĩ mức cắt lỗ nhưng chưa đặt lệnh và trì hoãn bán khi giá chạm mức đó; P03 lên kế hoạch và kiểm tra đủ. Có 2/3 người kể tình huống thiếu kế hoạch thoát hoặc chưa thực hiện đúng mức thoát; không suy rộng ra toàn bộ nhà đầu tư.
- Khảo sát: Thu 20 phiếu, giữ 10 phiếu theo tiêu chí kinh nghiệm giao dịch. Ở câu 7, 7/10 người cho biết đã đặt lệnh cắt lỗ khi vào lệnh gần nhất, 2/10 đã xác định mức thoát nhưng chưa đặt lệnh cắt lỗ, và 1/10 không nhớ. Không có phiếu nào chọn “Chưa xác định mức giá cụ thể”.
- Ở câu 9, 7/10 người tự báo cáo từng đặt lệnh vì sợ bỏ lỡ cơ hội trong 30 ngày qua, 2/10 chọn 0 lần và 1/10 không nhớ. Có 2 phiếu báo đã vào lệnh vì sợ bỏ lỡ trong 30 ngày qua nhưng lại ghi lệnh gần nhất cách hơn 30 ngày. Nếu loại 2 phiếu mâu thuẫn và 1 phiếu không nhớ ở chỉ số này, còn 5/7 người báo có hành vi đó.


Phỏng vấn nhiều vai thì đếm theo từng vai, không cộng chung.

| | Vai | Gặp pain? | Số lần / 1 tháng qua | Lần gần nhất mất | Đang xoay xở bằng |
|---|---|---|---|---|---|
| P01 | Giao dịch 4 tháng, thường xem giá trên điện thoại | Có: mua vì sợ bỏ lỡ, chưa xác định mức thoát | Chưa cung cấp | Chưa cung cấp | Xem nhanh biểu đồ và tham khảo nhóm chat |
| P02 | Giao dịch 10 tháng, chủ yếu tự theo dõi lệnh | Có: chưa đặt cắt lỗ, trì hoãn bán khi chạm mức dự kiến | Chưa cung cấp | Chưa cung cấp | Theo dõi điện thoại, dự định bán thủ công |
| P03 | Giao dịch 1 năm rưỡi, có thói quen lên kế hoạch | Bất tiện khi chuyển app; vẫn kiểm tra đủ | Chưa cung cấp | Vài phút lên kế hoạch; chưa rõ thời gian chuyển app | Ghi giá vào và mức thoát trước khi mở app đặt lệnh |

## 3. ≥5 trích dẫn hoặc ví dụ nguyên văn (có nguồn, bỏ tên)

Trích dẫn nguyên văn từ câu hỏi mở:

1. “mình cần có trợ lý để hỗ trợ ra quyết định” — phiếu KS10, câu 8.

Ví dụ nguyên văn từ các lựa chọn trong khảo sát:

2. “Đã có kế hoạch từ trước” — phiếu KS02, câu 4 về lý do đặt lệnh gần nhất.
3. “Giá vừa tăng hoặc giảm mạnh” — phiếu KS03, câu 4.
4. “Có, đã xác định mức giá nhưng chưa đặt lệnh cắt lỗ khi vào lệnh” — phiếu KS05, câu 7.
5. “Trên 15 phút” — phiếu KS08, câu 6 về thời gian kiểm tra trước khi đặt lệnh.

Mã KS01–KS10 được gán theo thứ tự 10 phiếu giữ lại trong bảng phản hồi. Bốn ví dụ cuối là phương án người tham gia đã chọn trong form.

### Phỏng vấn bổ sung do nhóm cung cấp

### P01 — Giao dịch 4 tháng, thường xem giá trên điện thoại

> “Hôm đó mình thấy giá tăng nhanh, trong nhóm chat cũng có mấy người bảo vừa mua. Mình mở biểu đồ xem qua rồi đặt lệnh luôn vì sợ chờ thêm thì giá lên tiếp. Lúc bấm mua mình chưa tính nếu giá quay đầu thì sẽ thoát ở đâu.”

### P02 — Giao dịch 10 tháng, chủ yếu tự theo dõi lệnh

> “Trước khi mua mình đã nghĩ đến một mức giá để cắt lỗ. Nhưng lúc đó mình chưa đặt lệnh cắt lỗ vì nghĩ cứ để điện thoại cạnh mình, giá xuống thì bán tay. Đến lúc giá chạm mức đó mình lại chờ thêm, vì nghĩ có thể giá sẽ hồi.”

### P03 — Giao dịch 1 năm rưỡi, có thói quen lên kế hoạch trước

> “Lệnh gần nhất mình xem biểu đồ, ghi sẵn giá vào và mức thoát rồi mới mở app đặt lệnh. Mình làm quen rồi nên chỉ mất vài phút. Cái hơi bất tiện là phải chuyển qua lại giữa app xem biểu đồ và app đặt lệnh, nhưng lần đó mình vẫn kiểm tra đủ.”

Nguồn: lời kể P01–P03 do nhóm cung cấp. Chưa có ngày phỏng vấn, xác nhận người ngoài nhóm và thời điểm giao dịch trong 1 tháng qua; chưa đánh dấu nguồn phỏng vấn đạt ngưỡng.

## 4. Các nguồn có khớp nhau không

Khảo sát ghi nhận hành vi sợ bỏ lỡ cơ hội và trường hợp đã xác định mức thoát nhưng chưa đặt cắt lỗ; P01 và P02 mô tả cụ thể các tình huống này. P03 cho thấy người có thói quen lên kế hoạch vẫn kiểm tra đủ dù phải chuyển app. P01 chưa xác định mức thoát, trong khi không phiếu khảo sát nào chọn phương án này. Chưa biết ba người có thuộc mẫu khảo sát hay không, nên không gộp số đếm giữa hai nguồn.

**Đào data dùng để kiểm lại 2 nguồn trên:**

- **Khớp:** corpus review Google Play có 62/903 dòng tự nhận là người mới (6,87%) và 48/903 dòng nhắc lỗ/mất tiền (5,32%) — tỉ lệ người mới lớn trong cả corpus lẫn mẫu khảo sát giữ lại (đều là người dưới 2 năm). D1 cũng xác nhận pain "thiếu stop-loss" có thật trong lời văn thật (2/903 dòng: bot không có stop-loss; không đặt được mức cắt lỗ ngoài 0,3 USDT) — đúng với P02.
- **Lệch, và đã giải thích:** khảo sát cho thấy 7/10 người **đã đặt lệnh cắt lỗ** ở lệnh gần nhất, còn corpus review chỉ có 22/903 dòng có chữ "stop-loss". → Review phản ánh **nỗ lực tìm/đặt stop-loss** (và phần lớn là khen tính năng của sàn), không phản ánh việc đặt lệnh thành công; mẫu review là **mẫu tự chọn của người đang bực**, lệch về phía phàn nàn. Số "x người" không suy ra được từ số review.
- **Không kiểm được:** tần suất "bán thảm họa" và "không có kế hoạch" — 0/903 dòng; đây là hai pain mà dữ liệu công khai không đo được, phải dựa vào phỏng vấn/khảo sát.
- **Bổ sung cho phía "giải pháp":** D2 đo được tần suất thật của 3 cờ thị trường (18/529 cặp biến động >10%; 14/30 ngày F&G cực đoan; 233/522 hợp đồng từng chạm ngưỡng funding) — đây là cơ sở định lượng cho ngưỡng cảnh báo trong `spec.md` §7, không phải bằng chứng pain của người dùng.

## 5. Kết luận

Giả thuyết ở `evidence/hypothesis.md`: **cần điều chỉnh**. Khảo sát ban đầu ghi nhận hành vi vào lệnh vì sợ bỏ lỡ cơ hội, nhưng 9/10 người nói đã xác định mức thoát ở lệnh gần nhất. Trong số đó, 2 người đã xác định mức thoát nhưng chưa đặt lệnh cắt lỗ khi vào lệnh.

Điều vẫn chưa biết: Khi giá biến động nhanh, người dùng khó nhất ở bước xác định mức thoát, đặt lệnh cắt lỗ hay thực hiện đúng kế hoạch đã đặt ra? Mẫu hiện có 10/20 phản hồi đúng đối tượng theo mục tiêu nhóm đặt ra.

## Lịch hẹn (dùng cho CP2 — chỉ ghi vai và giờ, không tên)

| Vai | Giờ hẹn | Đã xong? |
| :-- | :-- | :-- |
| Người tự giao dịch crypto dưới 2 năm | 5 người chọn sẵn lòng trao đổi, chưa có giờ hẹn xác nhận | Chưa |
