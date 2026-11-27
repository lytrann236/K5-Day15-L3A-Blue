# Data card — dữ liệu bản chạy thử dùng

> Bản đầu ở CP2, đủ ở CP3. Không commit dữ liệu cá nhân thật hay nguyên file data bên thứ ba — chỉ đoạn trích ngắn hoặc số đã tổng hợp.

## Dataset 1 · Bộ câu thử kế hoạch lệnh + ảnh chụp thị trường (`eval/benchmark.csv`)

| | |
|---|---|
| Dùng để làm gì | bộ câu thử (eval) cho quyết định xếp mức rủi ro |
| Từ đâu | Claude soạn nháp, nhóm kiểm: mỗi câu gồm 1 kế hoạch lệnh + 1 ảnh chụp số liệu thị trường (giá 24h, Fear & Greed, funding rate, tin) |
| Xử lý những bước gì | gắn nhãn muc_rui_ro theo quy tắc đếm cờ ở spec.md §7; 2 câu tấn công tự viết |
| Số dòng / số đoạn | 12 câu (thuong 6 · kho 4 · tu_choi 2) — CP3 mở rộng lên 20–30 |
| Phiên bản / ngày lấy | v1 · 27/11/2026 |
| Nhãn | `synthetic` (số liệu thị trường là giá trị giả định, chưa lấy từ thời điểm thật) |
| Giới hạn | số liệu tự đặt, có thể không phản ánh tổ hợp hay gặp ngoài thực tế; chỉ có coin lớn; chưa có câu từ người dùng thật |

**Data `synthetic`:** Claude soạn nháp theo quy tắc nhãn ở spec.md §7, người kiểm nhãn: Trần Thị Lý — đếm cờ lại 12/12 câu (9 câu mức rủi ro + 3 câu hành vi), khớp 12/12; bảng kiểm ở `eval/README.md`. Data này **không phải bằng chứng pain**.

## Dataset 2 · Số liệu thị trường thật (dự kiến, CP3)

| | |
|---|---|
| Dùng để làm gì | nguồn cho công cụ `get_market_snapshot` trong bản chạy thử; thay một phần câu thử bằng ảnh chụp thật |
| Từ đâu | API công khai miễn phí, không cần tài khoản: giá + funding rate từ sàn, chỉ số Fear & Greed công khai |
| Xử lý những bước gì | lấy theo coin + thời điểm; chuẩn hoá về % thay đổi 24h, đơn vị USD, giờ UTC+7 |
| Số dòng / số đoạn | __ |
| Phiên bản / ngày lấy | __ |
| Nhãn | thật |
| Giới hạn | chỉ một vài coin lớn; tin tức chưa tự động lấy (CP2 dùng tin nhóm nhập tay) |

## Dataset 3 · Bằng chứng pain (`evidence/`)

Khảo sát nhà đầu tư cá nhân, phỏng vấn, review app sàn — đang thu, xem `evidence/summary.md`. Không đưa vào model; trích dẫn đã ẩn tên.
