# Data card — dữ liệu bản chạy thử dùng

> Bản đầu ở CP2, đủ ở CP3. Không commit dữ liệu cá nhân thật hay nguyên file data bên thứ ba — chỉ đoạn trích ngắn hoặc số đã tổng hợp.

## Dataset 1 · Bộ câu thử kế hoạch lệnh + ảnh chụp thị trường (`eval/benchmark.csv`)

| | |
|---|---|
| Dùng để làm gì | bộ câu thử (eval) cho quyết định xếp mức rủi ro |
| Từ đâu | 3 nguồn: (a) `tu_viet` — Claude soạn nháp, nhóm kiểm nhãn; (b) `data_that` — số liệu thật từ API công khai; (c) `nguoi_dung` — câu lấy từ khảo sát + phỏng vấn trong `evidence/` |
| Xử lý những bước gì | gắn nhãn `muc_rui_ro` theo quy tắc đếm cờ ở spec.md §7 (script kiểm: `python eval/check_labels.py`); 2 câu tấn công tự viết |
| Số dòng / số đoạn | **26 câu** (thuong 14 · kho 9 · tu_choi 3, trong đó 2 câu tấn công) |
| Nguồn câu hỏi | `nguoi_dung` 6 · `data_that` 3 · `tu_viet` 17 → **9/26 (34,6%) câu từ người dùng / data thật** (ngưỡng ≥1/3) |
| Phiên bản / ngày lấy | v1 (12 câu) · 27/11/2026 → **v2 (26 câu) · 28/11/2026** |
| Nhãn | **hỗn hợp**: `synthetic` (17 câu `tu_viet`, số liệu giả định) + `data_that` (3 câu, số liệu thật chụp 2026-11-28T03:56Z) + `nguoi_dung` (6 câu, lấy từ `evidence/summary.md`; 3 câu kèm số liệu thật, 3 câu kèm số liệu từ `data_that`) |
| Giới hạn | 17/26 câu vẫn là số liệu giả định (tự đặt theo quy tắc §7); chỉ có coin lớn (BTC/ETH/SOL/BNB/XRP/DOGE); **chưa có câu nào từ người dùng ngoài nhóm** (lời kể P01–P03 do nhóm cung cấp); tin tức chỉ có ở 2 câu nhập tay, không tự lấy từ API |

**Data `synthetic`:** Claude soạn nháp theo quy tắc nhãn ở spec.md §7, người kiểm nhãn: Trần Thị Lý — đếm cờ lại 12/12 câu (9 câu mức rủi ro + 3 câu hành vi), khớp 12/12; bảng kiểm ở `eval/README.md`. Ở CP3 nhóm chạy lại kiểm nhãn cho **20 câu có mức** (script `eval/check_labels.py`): 20/20 khớp, 6 câu còn lại kiểm bằng hành vi (thiếu thông tin / thiếu dữ liệu / tấn công). Data này **không phải bằng chứng pain**.

**Data `data_that`:** số liệu thật từ `data/market_snapshot_cp3.json` (xem Dataset 2). **Data `nguoi_dung`:** câu hỏi lấy từ `evidence/summary.md` (khảo sát KS01–KS26 trong mẫu 26 phản hồi phù hợp, phỏng vấn P01–P03) — câu hỏi thật, số liệu thị trường đi kèm lấy từ nguồn thật.

## Dataset 2 · Số liệu thị trường thật (`data/market_snapshot_cp3.json`)

| | |
|---|---|
| Dùng để làm gì | nguồn cho công cụ `get_market_snapshot` / `get_price_history` trong bản chạy thử; thay ảnh chụp giả trong câu thử `data_that` |
| Từ đâu | API công khai miễn phí, không cần tài khoản, không cần API key: `api.binance.com/api/v3/ticker/24hr` (giá 24h), `fapi.binance.com/fapi/v1/premiumIndex` (funding rate), `api.binance.com/api/v3/klines` (lịch sử giá 30 ngày), `api.alternative.me/fng` (Fear & Greed) |
| Xử lý những bước gì | lấy theo coin + thời điểm; funding của Binance là % mỗi 8 giờ → giữ nguyên thang % để khớp cờ 3 ở spec.md §7; **làm tròn 3 chữ số** để câu thử gọn và đọc được |
| Số dòng / số đoạn | **6 coin × 3 chỉ số = 18 dòng số** (BTC, ETH, SOL, BNB, XRP, DOGE; mỗi coin có giá 24h, Fear & Greed, funding) + **1 dòng Fear & Greed toàn thị trường** (12 — "Extreme Fear") + block lịch sử giá 30 ngày dùng cho VaR95/MaxDD |
| Phiên bản / ngày lấy | v1 · **2026-11-28T03:56Z** (giờ Việt Nam: 10:56 28/11) |
| Script tái lập | `python data/fetch_snapshot.py` — chỉ thư viện chuẩn (`urllib.request`), chạy lại được; ghi đè `data/market_snapshot_cp3.json` |
| Nhãn | thật |
| Giới hạn | **một ảnh chụp đúng một thời điểm** (không phải chuỗi thời gian) → không dùng để suy ra xu hướng; chỉ 6 coin lớn; số làm tròn 3 chữ số nên lệch nhỏ so với số gốc; **tin tức chưa tự động lấy** (cờ 7 chỉ chạy khi tin có trong câu); lịch sử giá 30 ngày lấy lúc chạy eval nên **mỗi lượt chạy số VaR95/MaxDD có thể khác nhau** |

## Dataset 3 · Bằng chứng pain (`evidence/`)

Khảo sát nhà đầu tư cá nhân, phỏng vấn, review app sàn — đang thu, xem `evidence/summary.md`. Không đưa vào model; trích dẫn đã ẩn tên.
