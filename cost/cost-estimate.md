# Chi phí khi dùng thật

> Điền ở guide bước 4.2, nộp ở CP4 14:30 Thứ Bảy 28/11. Ôn lại: ngày 13, ngày 1, ngày 14 · lab ngày 13, lab ngày 14. Chấm ở rubric R6.
> Số **không điền tay**: điền `cost/personas.yaml` → `python run.py simulate` → chép bảng trong `cost/simulate-N-summary.md` vào đây.
> Lúc build dùng gói miễn phí vẫn tính theo **giá gói trả phí** — đây là chi phí cho lúc đưa vào dùng thật.

## 1. Đầu vào

- **Persona** (`cost/personas.yaml`): 3 kiểu — `dung_it` 50% · 4 phiên/người/tháng · 1 lượt hỏi/phiên · `dung_vua` 30% · 10 phiên/tháng · 3 lượt hỏi · `dung_nhieu` 20% · 20 phiên/tháng · 5 lượt hỏi. Nguồn: khảo sát (mẫu 26 phản hồi phù hợp trong 36 phiếu, `evidence/survey/README.md` + `evidence/summary.md`) + phỏng vấn P01–P03 (`evidence/interviews/`); phần **chưa có mẫu đo trực tiếp** ghi rõ *(tự ước tính)*.
- **Số người dùng thật** 3 kịch bản: thấp **50.000** · cơ sở **200.000** · cao **1.000.000**. Nguồn quy mô (track E — nhóm nhắm tới là nhà đầu tư crypto cá nhân ở Việt Nam): khảo sát **"Khảo sát nhà đầu tư tài sản mã hóa Việt Nam 2025"** (IVY + VSDC + Chainalysis) qua Vietstock 31/07/2025 — **khoảng 17 triệu người Việt sở hữu tiền mã hóa** (tính đến cuối 2024), link `https://vietstock.vn/2025/07/so-nguoi-choi-tien-ma-hoa-viet-nam-nhieu-gap-doi-nha-dau-tu-chung-khoan-4260-1335601.htm` (xem 28/11/2026). Ba kịch bản = phần nhóm nhắm tới trong quy mô đó, tỉ lệ *(tự ước tính)*: ~0,3% · ~1,2% · ~6%. **Không** dùng số lớp/khoá (guide 4.2 cấm chép cho track B–F).
- **Giá** ≥2 mức model (từ `further-reading/model-prices.md` của repo đề, có link + ngày xem): `gemini-3.1-flash-lite` ($0,25 vào · $1,50 ra / 1M token) · `gemini-4-hydrogen` ($1,50 vào · $7,50 ra / 1M token) — bảng giá chung K5, xem **25/11/2026**, link `https://ai.google.dev/gemini-api/docs/pricing`.
- **Tỉ lệ đạt** dùng để tính: **25/26 (96,2%)** — lượt `run-2` (`eval/run-2.csv`, run ID `run-2@20261128-041057`). Chọn lượt 2 vì rubric R6 yêu cầu dùng tỉ lệ đạt thật của lượt 2; **không** dùng 100% của lượt 4.
- Đo token trên model `glm-5.2` (model bản chạy thử đang chạy), tính giá theo 2 mức model ở dòng trên.

## 2. Kết quả mô phỏng

Lượt mô phỏng: `cost/simulate-__.csv` · run ID __ · __ phiên · seed __

*(dán bảng từ `cost/simulate-N-summary.md`)*

| Model | Chi phí / phiên | Chi phí / task thành công | / tháng — thấp | / tháng — cơ sở | / tháng — cao | / người / tháng (cơ sở) |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |

Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt — **không coi như đạt 100%**.

## 3. So với impact

- Impact / người / tháng (`spec.md` §2): __
- Chi phí / người / tháng (cơ sở, model __): __
- **Kết luận một dòng — đáng làm không:** __

## 4. *(Muốn sâu hơn, không bắt buộc)*

- Bảng độ nhạy: model rẻ hơn · cache · cắt ngữ cảnh · giới hạn bước — mỗi cần gạt đổi chi phí bao nhiêu
- Chi phí ngoài model: hosting, lưu trữ, giờ công người duyệt
- Quy mô nào thì bài toán còn đáng làm
