# Canvas — Blue · Track E

> Điền ở guide bước 1.4. CP1 17:00 Thứ Sáu 27/11: nộp bản đầu, đủ 7 dòng (dòng 4 được ghi giả thuyết + nguồn sẽ kiểm).
> CP2 19:30 Thứ Sáu 27/11: cập nhật (số bằng chứng đầu, lát cắt đã chốt) và điền dòng "Đã đổi gì so với CP1".
> Track F: chép thêm thẻ đề của nhóm (khung trong file track F) xuống dưới bảng này.

| # | Dòng | Nhóm điền |
|---|---|---|
| 1 | Track + lát cắt dự kiến | Track E (Tài chính cá nhân) · Lát cắt đã chốt: "Kiểm tra lệnh trước khi vào" — đánh giá rủi ro một lệnh crypto trước khi nhà đầu tư đặt lệnh, kèm giải thích có dẫn số liệu |
| 2 | Người dùng chính (một vai cụ thể — không phải "học viên nói chung") | Nhà đầu tư crypto cá nhân mới (dưới 2 năm kinh nghiệm), tự giao dịch ngắn hạn trên sàn với vốn nhỏ, không có người tư vấn |
| 3 | Pain một câu: ai — đang làm gì — vướng đâu — hậu quả | Nhà đầu tư crypto mới, khi thấy giá tăng hoặc giảm mạnh, thường vào lệnh vội theo cảm xúc vì không kịp kiểm tra bối cảnh thị trường và mức lỗ có thể chịu, nên hay mua đỉnh, bán đáy và thua lỗ |
| 4 | Bằng chứng đầu — CP1: giả thuyết + nguồn sẽ kiểm · CP2: số đầu tiên + 1 trích dẫn | Giả thuyết: phần lớn nhà đầu tư mới từng vào lệnh vì FOMO và không đặt mức cắt lỗ trước. Đang thu (CP2): khảo sát gửi lúc __ tại __, hiện __ phản hồi; phỏng vấn đã hẹn __ người; review app sàn đang đào: __. Số đầu tiên + trích dẫn: __ |
| 5 | **Lát cắt MỘT CÂU** (1 người dùng · 1 việc · 1 quyết định AI · 1 kết quả) | Nhà đầu tư crypto mới, trước khi đặt một lệnh, nhập kế hoạch lệnh (coin, mua/bán, số tiền, vốn, stop-loss, đòn bẩy) → AI đối chiếu với dữ liệu thị trường lúc đó (biến động giá 24h, Fear & Greed, funding rate, tin nổi bật) và xếp lệnh vào mức rủi ro Thấp / Trung bình / Cao kèm lý do có dẫn số → đo bằng % lệnh được xếp đúng mức rủi ro so với nhãn chuẩn trên bộ câu thử |
| 6 | AI tự làm đến đâu + 1 dòng lý do: sai thì ai chịu gì | AI chỉ cảnh báo và giải thích, không đặt lệnh, không khuyên mua/bán coin nào; nhà đầu tư tự quyết. Lý do: sai thì người dùng mất tiền thật, nên AI chỉ là lớp kiểm tra trước khi bấm, và phải từ chối các yêu cầu kiểu "nên all-in coin nào" |
| 7 | Phân công có tên | Trần Thị Lý: spec, kiến trúc, chuẩn đạt, nộp checkpoint · Đỗ Hoàng Minh: bộ câu thử + metric · Nguyễn Thuỳ Dương: bằng chứng pain (khảo sát, phỏng vấn, review) · Trần Việt Tiến: bản chạy thử + nối model thật |
| — | *(CP2)* Đã đổi gì so với CP1 | Chốt lát cắt; đầu vào lệnh đổi từ "giá, khối lượng" thành "số tiền, vốn, stop-loss, đòn bẩy" cho khớp quy tắc; chốt quy tắc 7 cờ + ngưỡng Thấp/TB/Cao (spec §7); thêm bước hỏi lại khi thiếu thông tin và xử lý khi thiếu dữ liệu thị trường; bộ câu thử 12 câu, 4 metric |