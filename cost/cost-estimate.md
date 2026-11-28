# Chi phí khi dùng thật

> Điền ở guide bước 4.2, nộp ở CP4 14:30 Thứ Bảy 28/11. Ôn lại: ngày 13, ngày 1, ngày 14 · lab ngày 13, lab ngày 14. Chấm ở rubric R6.
> Số **không điền tay**: điền `cost/personas.yaml` → `python run.py simulate` → chép bảng trong `cost/simulate-N-summary.md` vào đây.
> Lúc build dùng gói miễn phí vẫn tính theo **giá gói trả phí** — đây là chi phí cho lúc đưa vào dùng thật.

## 1. Đầu vào

- **Persona** (`cost/personas.yaml`): 3 kiểu — `dung_it` 50% · 4 phiên/người/tháng · 1 lượt hỏi/phiên · `dung_vua` 30% · 10 phiên/tháng · 3 lượt hỏi · `dung_nhieu` 20% · 20 phiên/tháng · 5 lượt hỏi. Nguồn: khảo sát (mẫu 26 phản hồi phù hợp trong 36 phiếu, `evidence/survey/README.md` + `evidence/summary.md`) + phỏng vấn P01–P03 (`evidence/interviews/`); phần **chưa có mẫu đo trực tiếp** ghi rõ *(tự ước tính)*.
- **Số người dùng thật** 3 kịch bản: thấp **50.000** · cơ sở **200.000** · cao **1.000.000**. Nguồn quy mô (track E — nhóm nhắm tới là nhà đầu tư crypto cá nhân ở Việt Nam): khảo sát **"Khảo sát nhà đầu tư tài sản mã hóa Việt Nam 2025"** (IVY + VSDC + Chainalysis) qua Vietstock 31/07/2025 — **khoảng 17 triệu người Việt sở hữu tiền mã hóa** (tính đến cuối 2024), link `https://vietstock.vn/2025/07/so-nguoi-choi-tien-ma-hoa-viet-nam-nhieu-gap-doi-nha-dau-tu-chung-khoan-4260-1335601.htm` (xem 28/11/2026). Ba kịch bản = phần nhóm nhắm tới trong quy mô đó, tỉ lệ *(tự ước tính)*: ~0,3% · ~1,2% · ~6%. **Không** dùng số lớp/khoá (guide 4.2 cấm chép cho track B–F).
- **Giá** (USD / 1 triệu token, giá chuẩn từ bảng giá chung K5, xem **25/11/2026**): `gemini-3.5-flash-lite` ($0,30 vào · $2,50 ra) · `gemini-4-hydrogen` ($1,50 vào · $7,50 ra). Nguồn: `de-bai/further-reading/model-prices.md` · `https://ai.google.dev/gemini-api/docs/pricing`.
- **Tỉ lệ đạt dùng để tính:** **26/26 (100%)**, lượt `run-5@20261128-114755`, model `gemini-3.5-flash-lite` (`eval/run-5.csv`). Chọn lượt này để cùng model với mô phỏng. **Sai khác rubric R6:** rubric yêu cầu tỉ lệ đạt của lượt 2 (cùng model), nhưng `run-2` là `glm-5.2`; nhóm chỉ có API key Gemini nên không thể đo cùng model với `run-2`. Không đổi tên hay sửa lịch sử lượt chạy; kết quả dưới đây không đáp ứng điều kiện “lượt 2” theo nghĩa đen.
- Token đo từ API `gemini-3.5-flash-lite`; chi phí tính theo giá trả phí của model này và model so sánh `gemini-4-hydrogen`. Giá model thứ hai là kịch bản so sánh, không phải model đã chạy trong mô phỏng.

## 2. Kết quả mô phỏng

Lượt mô phỏng: `cost/simulate-3.csv` · run ID `simulate-3@20261128-123458` · **50 phiên** · seed **42** · **0/50 phiên lỗi**.

Persona mô phỏng (số phiên / số lượt hỏi / token vào-ra trung bình mỗi phiên):

| Persona | Phiên | Lượt hỏi | Token vào | Token ra |
|---|---:|---:|---:|---:|
| `dung_it` | 23 | 1 | 549 | 153 |
| `dung_vua` | 16 | 3 | 1.576 | 429 |
| `dung_nhieu` | 11 | 5 | 2.578 | 661 |

Tỉ lệ đạt lấy từ `eval/run-5.csv` theo `--rate-from`; output tóm tắt và trace đầy đủ nằm ở `cost/simulate-3-summary.md` và `traces/simulate-3.jsonl`.

| Model | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | / tháng — thấp | / tháng — cơ sở | / tháng — cao | / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `gemini-3.5-flash-lite` ($0,30 vào · $2,50 ra / 1M) | $0,0013 (≈33 ₫) | $0,0013 (≈33 ₫) | $0,00051 (≈13 ₫) | $771,41 (≈19.933.211 ₫) | $3.085,66 (≈79.732.846 ₫) | $15.428,29 (≈398.664.229 ₫) | $0,0154 (≈399 ₫) |
| `gemini-4-hydrogen` ($1,50 vào · $7,50 ra / 1M) | $0,0046 (≈120 ₫) | $0,0046 (≈120 ₫) | $0,0018 (≈47 ₫) | $2.798,39 (≈72.309.929 ₫) | $11.193,57 (≈289.239.715 ₫) | $55.967,83 (≈1.446.198.574 ₫) | $0,0560 (≈1.446 ₫) |

Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt chia thêm cho trung bình 2,5 lượt hỏi/phiên. Tỉ lệ đạt của lượt run-5 tình cờ là 100%; không giả định 100% cho các lượt khác.

## 3. So với impact

- Impact giả định ở `spec.md` §2 là **660 phút / tháng cho 22 người**, tương đương **30 phút / người / tháng** theo giả định 2 lần × 15 phút; đây là thời gian kiểm tra hiện tại ước tính, **không phải thời gian tiết kiệm đã đo**.
- Chi phí / người / tháng ở kịch bản cơ sở: **≈399 ₫** với `gemini-3.5-flash-lite`; **≈1.446 ₫** nếu tính cùng lượng token theo giá `gemini-4-hydrogen`.
- **Kết luận:** chi phí model ước tính thấp so với 30 phút/tháng công kiểm tra giả định, nhưng chưa thể kết luận có lợi về ROI: nhóm chưa đo được Nexus tiết kiệm bao nhiêu thời gian hay giá trị thời gian của người dùng. Cần xác thực bằng thử nghiệm người dùng.

## 4. *(Muốn sâu hơn, không bắt buộc)*

- Bảng độ nhạy: model rẻ hơn · cache · cắt ngữ cảnh · giới hạn bước — mỗi cần gạt đổi chi phí bao nhiêu
- Chi phí ngoài model: hosting, lưu trữ, giờ công người duyệt
- Quy mô nào thì bài toán còn đáng làm
