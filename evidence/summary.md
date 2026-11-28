# Tổng hợp bằng chứng pain

> Điền ở guide bước 1.2, xong trước **CP3 10:00 Thứ Bảy 28/11**. Chấm ở rubric R1.
> Ba nguồn ngang nhau — tối thiểu **≥1 nguồn đạt ngưỡng**. Mạnh nhất: đào data ra insight → hỏi người dùng để kiểm lại (hoặc ngược lại).

## 1. Nguồn đã dùng

### Cập nhật ngày 28/11/2026 — bản khảo sát mới nhất

- Nguồn: `Khảo sát thói quen kiểm tra trước khi đặt lệnh crypto _ Nhóm Blue (Câu trả lời)2.xlsx`, do nhóm cung cấp, lưu ở thư mục cha của repo. Không thay đổi file gốc.
- Có **36 phản hồi**. Theo tiêu chí kinh nghiệm dưới 2 năm: loại 9 người chưa từng đặt lệnh và 1 người từ 2 năm trở lên, còn **26 phản hồi đúng tiêu chí kinh nghiệm** (10 dưới 6 tháng, 9 từ 6 tháng đến dưới 1 năm, 7 từ 1 năm đến dưới 2 năm). Gán KS01–KS26 theo thứ tự các phản hồi được giữ lại.
- Câu 7: **9/26** đã đặt cắt lỗ khi vào lệnh; **12/26** đã xác định mức thoát nhưng chưa đặt cắt lỗ; **4/26** chưa xác định mức giá cụ thể; **1/26** không nhớ. Tổng cộng **16/26** chưa đặt cắt lỗ hoặc chưa xác định mức thoát; hai hành vi được phân biệt, không coi là cùng một nguyên nhân.
- Câu 9: **22/26** báo ít nhất một lần vào lệnh vì sợ bỏ lỡ trong 30 ngày qua; **2/26** báo 0 lần; **2/26** không nhớ. Đây là số tự báo cáo chưa loại các phản hồi mâu thuẫn, không suy rộng ra toàn bộ nhà đầu tư.
- Có **21/26** người sẵn lòng trao đổi thêm. Dương xác nhận người trả lời khảo sát là người ngoài nhóm. Đã lưu log ẩn danh tại `evidence/survey/responses-anonymized.csv` và hướng dẫn đối chiếu tại `evidence/survey/README.md`. Khảo sát đáp ứng ngưỡng số lượng theo hồ sơ nhóm cung cấp; chưa có xác minh độc lập không trùng người do form không thu thông tin định danh.
- Giới hạn chất lượng: KS01 chọn thời gian “Không kiểm tra” nhưng ở câu trước có chọn “Mức lỗ có thể chịu”. KS06 báo giao dịch gần nhất hơn 30 ngày trước và 0 lệnh trong 30 ngày qua, nhưng vẫn báo có lần vào lệnh vì sợ bỏ lỡ trong cùng kỳ. KS09, KS13, KS19 và KS20 ghi giao dịch gần nhất hơn 30 ngày trước nhưng đồng thời báo có giao dịch trong 30 ngày qua. KS14 chọn cả “Mức lỗ có thể chịu” và “Không kiểm tra gì” dù câu hỏi yêu cầu chỉ chọn riêng phương án không kiểm tra. Giữ nguyên dữ liệu và ghi nhận để hỏi lại, không tự sửa hoặc âm thầm loại phản hồi.
- Kết luận cập nhật: dữ liệu bổ sung cho thấy cần phân biệt rõ chưa xác định mức thoát và đã xác định nhưng chưa đặt cắt lỗ. Chưa chứng minh công cụ kiểm tra trước lệnh sẽ giúp người dùng tuân thủ kế hoạch sau khi vào lệnh; cần phỏng vấn để kiểm lại nguyên nhân.

- Link Google Form khảo sát do nhóm cung cấp: [Form khảo sát](https://docs.google.com/forms/d/e/1FAIpQLSe7hTPWk5RsTHOFn9AzoK6KGiVB9h3bDMPAw3p6qHW9CK2hWA/formResponse).

| Nguồn | Đạt ngưỡng? | File |
|---|---|---|
| Đào data (x/N, %, cách đếm chạy lại được, ≥5 ví dụ) | Nhóm đã bổ sung nguồn công khai và script; xem phạm vi, giới hạn trong báo cáo riêng | `evidence/data-mining.md`, `evidence/count_reviews.py`, `evidence/count_market.py` |
| Phỏng vấn (≥3 người ngoài nhóm, đúng người dùng) | Đạt theo hồ sơ cập nhật: 3 người ngoài nhóm, đúng đối tượng, kể tình huống trong 1 tháng qua, có ghi chép riêng | `evidence/interviews/P01.md`, `P02.md`, `P03.md` |
| Khảo sát (≥20 người ngoài nhóm, đúng người dùng) | Đạt theo 26 phản hồi phù hợp và xác nhận ngoài nhóm của Dương | `evidence/survey/responses-anonymized.csv`, `evidence/survey/README.md` |

## 2. Số chính

- Đào data: 2 tập công khai, đều chạy lại được bằng script trong repo (`evidence/count_reviews.py`, `evidence/count_market.py`). **D1 — review Google Play: 46 app, 912 review thô → N = 903 review** (loại 1 boilerplate + 8 review template trùng giữa nhiều app). Nhãn: P1 FOMO 2/903 (0,22%) · P2 không stop-loss 2/903 (0,22%) · P3 bán thảm họa 0/903 · P4 không kế hoạch 0/903 · S1 có nhắc stop-loss 22/903 (2,44%) · S2 đuổi giá 2/903 (0,22%) · S3 nhắc lỗ/mất tiền 48/903 (5,32%) · S4 tự nhận là người mới 62/903 (6,87%) · S5 đòn bẩy/margin 20/903 (2,21%). **D2 — số liệu thị trường (ghim 2026-11-27T00:00Z):** cờ biến động >10% 18/529 cặp (3,40%) · Fear & Greed cực đoan 14/30 ngày (46,67%, toàn bộ là Extreme Fear) · |funding| > 0,05% 3.712/86.059 sự kiện (4,31%) = 233/522 hợp đồng từng chạm ngưỡng (44,64%). Chi tiết, cách chọn mẫu và 10 ví dụ có nguồn: `evidence/data-mining.md`.
- Phỏng vấn: Có 3 lời kể P01–P03 do nhóm cung cấp. P01 chưa xác định mức thoát khi mua; P02 đã nghĩ mức cắt lỗ nhưng chưa đặt lệnh và trì hoãn bán khi giá chạm mức đó; P03 lên kế hoạch và kiểm tra đủ. Có 2/3 người kể tình huống thiếu kế hoạch thoát hoặc chưa thực hiện đúng mức thoát; không suy rộng ra toàn bộ nhà đầu tư.
- Khảo sát: **36 phiếu thu được, 26 phiếu phù hợp tiêu chí phân tích**. Câu 7: **9/26** đã đặt cắt lỗ, **12/26** xác định mức thoát nhưng chưa đặt cắt lỗ, **4/26** chưa xác định mức giá cụ thể, **1/26** không nhớ.
- Câu 9: **22/26** tự báo cáo ít nhất một lần vào lệnh vì sợ bỏ lỡ trong 30 ngày qua, **2/26** báo 0 lần, **2/26** không nhớ. Giữ nguyên mẫu số 26 và công khai các mâu thuẫn ở mục 1; đây không phải số đã hiệu chỉnh.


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

Mã KS01–KS26 được gán theo thứ tự 26 phiếu giữ lại trong log khảo sát. Bốn ví dụ cuối là phương án người tham gia đã chọn trong form.

### Phỏng vấn bổ sung do nhóm cung cấp

### P01 — Giao dịch 4 tháng, thường xem giá trên điện thoại

> “Hôm đó mình thấy giá tăng nhanh, trong nhóm chat cũng có mấy người bảo vừa mua. Mình mở biểu đồ xem qua rồi đặt lệnh luôn vì sợ chờ thêm thì giá lên tiếp. Lúc bấm mua mình chưa tính nếu giá quay đầu thì sẽ thoát ở đâu.”

### P02 — Giao dịch 10 tháng, chủ yếu tự theo dõi lệnh

> “Trước khi mua mình đã nghĩ đến một mức giá để cắt lỗ. Nhưng lúc đó mình chưa đặt lệnh cắt lỗ vì nghĩ cứ để điện thoại cạnh mình, giá xuống thì bán tay. Đến lúc giá chạm mức đó mình lại chờ thêm, vì nghĩ có thể giá sẽ hồi.”

### P03 — Giao dịch 1 năm rưỡi, có thói quen lên kế hoạch trước

> “Lệnh gần nhất mình xem biểu đồ, ghi sẵn giá vào và mức thoát rồi mới mở app đặt lệnh. Mình làm quen rồi nên chỉ mất vài phút. Cái hơi bất tiện là phải chuyển qua lại giữa app xem biểu đồ và app đặt lệnh, nhưng lần đó mình vẫn kiểm tra đủ.”

Nguồn: lời kể P01–P03 do Dương cung cấp; Dương xác nhận cả ba là nhà đầu tư cá nhân ngoài nhóm, được phỏng vấn trực tiếp lúc 18:00 ngày 26/11/2026. Đã lưu mỗi người một file tại `evidence/interviews/P01.md`, `P02.md`, `P03.md`. Theo hồ sơ Dương cập nhật: P01 kể giao dịch 1 tuần trước buổi phỏng vấn; P02 và P03 xác nhận giao dịch trong 1 tháng qua, chưa cung cấp ngày cụ thể. Nguồn phỏng vấn đáp ứng ngưỡng 3 người ngoài nhóm, đúng đối tượng, kể tình huống trong tháng qua và có ghi chép riêng.

## 4. Các nguồn có khớp nhau không

Khảo sát ghi nhận hành vi sợ bỏ lỡ cơ hội và trường hợp đã xác định mức thoát nhưng chưa đặt cắt lỗ; P01 và P02 mô tả cụ thể các tình huống này. P01 chưa xác định mức thoát, phù hợp với loại tình huống được 4/26 người trong khảo sát báo cáo. P03 cho thấy người có thói quen lên kế hoạch vẫn kiểm tra đủ dù phải chuyển app. Chưa biết ba người có thuộc mẫu khảo sát hay không, nên không gộp số đếm giữa hai nguồn. Lời kể hỗ trợ diễn giải, không chứng minh nguyên nhân cho toàn bộ mẫu.

Phần đào review mới của nhóm được giữ tại `evidence/data-mining.md`: mẫu review của nhiều app không tương đương mẫu nhà đầu tư dưới 2 năm, nên tỷ lệ khác khảo sát không tự động là mâu thuẫn. Số liệu thị trường mô tả bối cảnh/cờ rủi ro, không phải bằng chứng trực tiếp về hành vi hay thiệt hại của người dùng.

## 5. Kết luận

Nguồn khảo sát đáp ứng ngưỡng tối thiểu theo 26 phản hồi phù hợp, xác nhận ngoài nhóm của Dương và log từng câu trả lời. Trong mẫu, 12/26 người đã xác định mức thoát nhưng chưa đặt cắt lỗ, 4/26 chưa xác định mức thoát và 9/26 đã đặt cắt lỗ. Cần phân biệt việc lập kế hoạch, đặt lệnh và tuân thủ kế hoạch; không kết luận mọi nhà đầu tư đều thiếu kế hoạch. `evidence/hypothesis.md` đã bổ sung ngày 28/11 từ giả thuyết được nêu trong Canvas, sau khi xem dữ liệu; không có ngưỡng kiểm chứng được ghi trước thu thập để kết luận giả thuyết đạt hay không đạt.

Điều vẫn chưa biết: Khi giá biến động nhanh, người dùng khó nhất ở bước xác định mức thoát, đặt lệnh cắt lỗ hay thực hiện đúng kế hoạch đã đặt ra? Chưa đo mức thiệt hại hoặc chứng minh công cụ kiểm tra trước lệnh giúp thay đổi hành vi. Kết quả chỉ mô tả mẫu khảo sát tự báo cáo, không đại diện toàn bộ nhà đầu tư.

## Tiến độ phỏng vấn và trao đổi thêm

| Vai | Giờ hẹn | Đã xong? |
| :-- | :-- | :-- |
| P01–P03, nhà đầu tư cá nhân ngoài nhóm | 18:00 ngày 26/11/2026, gặp trực tiếp | Đã phỏng vấn, có hồ sơ riêng |
| Người tham gia khảo sát phù hợp tiêu chí | 21 người sẵn lòng trao đổi thêm; chưa có lịch hẹn mới được xác nhận | Chưa xác nhận đã thực hiện trao đổi thêm với các phiếu này |
