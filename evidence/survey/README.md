# Log khảo sát đã ẩn danh

- Nguồn: bản xuất Google Forms `Khảo sát thói quen kiểm tra trước khi đặt lệnh crypto _ Nhóm Blue (Câu trả lời)2.xlsx`, do Dương cung cấp.
- Dương xác nhận người trả lời khảo sát là người ngoài nhóm. Đây là xác nhận của người thu thập, không phải trường được hỏi trong form.
- File đối chiếu: [responses-anonymized.csv](responses-anonymized.csv), gồm 36 phản hồi theo thứ tự trong Excel gốc.
- `response_id`: R01–R36 cho toàn bộ phản hồi; `sample_id`: KS01–KS26 cho mẫu phân tích; `included`: 1 là được giữ, 0 là ngoài tiêu chí.
- Giữ người đã tự giao dịch dưới 2 năm: 26 phản hồi. Loại 9 người chưa từng đặt lệnh và 1 người từ 2 năm trở lên. Các phiếu bị loại vẫn được giữ trong log để kiểm tra mẫu số.
- Bản CSV giữ câu trả lời các cột B–J, bỏ dấu thời gian (cột A) và câu hẹn liên hệ (cột K). Không chỉnh sửa câu trả lời; giá trị `0.0` và `1.0` là cách số được lưu trong Excel, tương ứng 0 và 1.
- Người chấm lọc `included = 1`, đếm câu 7: 9 đã đặt cắt lỗ, 12 xác định mức thoát nhưng chưa đặt cắt lỗ, 4 chưa xác định mức giá, 1 không nhớ; tổng 26. Câu 9: 22 báo ít nhất một lần, 2 báo 0 lần, 2 không nhớ.
- Câu trả lời mâu thuẫn vẫn được giữ; giới hạn và mã phiếu được ghi trong `../summary.md`. Một phản hồi không đồng nghĩa đã có xác minh độc lập một người duy nhất; file không có thông tin định danh để kiểm tra trùng người.
