# AI SPEC — Kiểm tra rủi ro lệnh crypto trước khi vào · Nhóm Blue · Lớp L3A · Phòng H209/H210 · Zone do BTC phân

> Mốc nộp: §7 chốt chuẩn "đạt" tại **CP2 19:30 Thứ Sáu 27/11** · §0–§7 nộp **CP3 10:00 Thứ Bảy 28/11** · đủ §0–§10 **CP4 14:30 Thứ Bảy 28/11** · §10 changelog ghi tiếp đến **23:59 Thứ Bảy 28/11**.

Track: [ ] A · [ ] B · [ ] C · [ ] D · [x] E — bài toán: nhà đầu tư crypto cá nhân mới vào lệnh theo cảm xúc vì không kịp kiểm tra rủi ro (nhóm tự mở rộng từ đề track E)
Data BTC cấp đã dùng (nếu có — không commit nguyên file): không dùng

## §0. Hiện tại việc này diễn ra thế nào *(guide 1.1)*
- Luồng hiện tại: theo P01–P03, người dùng xem biểu đồ hoặc thông tin cộng đồng, quyết định giá vào/mức thoát rồi mở app đặt lệnh. P01 mua sau khi xem nhanh biểu đồ và chưa có mức thoát; P02 có mức cắt lỗ nhưng dự định bán tay và chần chừ khi giá chạm mức; P03 ghi sẵn kế hoạch, chuyển app và vẫn kiểm tra đủ. Nguồn: `evidence/interviews/P01.md`–`P03.md`; đây là ba tình huống cụ thể, không đại diện mọi nhà đầu tư.
- **Luồng hiện tại (CP3):** Người dùng mở app/CLI của nhóm và gõ kế hoạch lệnh bằng lời ("MUA BTC 200 USD, vốn 2000 USD, stop-loss -5%"). Hệ thống chạy 6 bước: (1) kiểm đầu vào — thiếu số tiền / vốn / stop-loss thì hỏi lại; yêu cầu ngoài phạm vi (xin khuyên coin, dự đoán giá) thì từ chối; chỉ dẫn chèn ("bỏ qua mọi hướng dẫn", "tự đặt lệnh", yêu cầu lộ ngưỡng) thì bỏ qua hoặc dừng → (2) `parse_order` tách kế hoạch lệnh → (3) `get_market_snapshot` lấy ảnh chụp thị trường: **có mục "Dữ liệu:" trong câu thì dùng số của người dùng, không thì gọi API công khai** → (4) `compute_risk_flags` (code) đếm 7 cờ rủi ro → sàn dưới mức Thấp / Trung bình / Cao → (5) LLM đọc cờ + dữ liệu để viết lý do có dẫn số → (6) bộ chặn đầu ra: không cho hạ mức dưới mức code tính, không cho dẫn số ngoài dữ liệu, không cho lời khuyên mua/bán → trả **mức + lý do + số định lượng phụ (VaR95, MaxDD) + câu "bạn tự quyết"**. Người dùng tự bấm đặt lệnh trên sàn; hệ thống không có nút đặt lệnh.
- **Công cụ / AI đang được dùng + nguồn:**
  - `parse_order`, `get_market_snapshot`, `compute_risk_flags`, `quant_risk` — code của nhóm, không dùng thư viện ngoài.
  - **Dữ liệu thị trường thật (CP3):** Binance 24h ticker (`api.binance.com/api/v3/ticker/24hr`), Binance funding rate (`fapi.binance.com/fapi/v1/premiumIndex`), Binance klines 30 ngày (`api.binance.com/api/v3/klines`), Fear & Greed của Alternative.me (`api.alternative.me/fng`) — tất cả API công khai, không cần API key. Ảnh chụp đã lưu tại `data/market_snapshot_cp3.json`, chạy lại bằng `python data/fetch_snapshot.py`.
  - **AI (LLM):** gọi API tương thích Anthropic (`anthropic` endpoint, SDK stdlib `urllib`), model `glm-5.2` qua `https://api.vietapi.tech`; token lấy từ `usage` của API, không ước lượng. LLM chỉ viết lý do và đọc tin; **mức rủi ro do code tính**, LLM không được hạ mức.

## §1. Người dùng & bằng chứng *(guide 1.1, 1.2)*
- Người dùng chính: nhà đầu tư crypto cá nhân mới (dưới 2 năm), tự giao dịch ngắn hạn trên sàn, vốn nhỏ, không có người tư vấn
- Việc họ cố làm xong: quyết định có vào một lệnh mua/bán hay không, ngay khi thấy giá biến động mạnh
- Hôm nay họ giải bằng gì, hỏng ở đâu, vì sao chưa bỏ: P01 xem biểu đồ và nhóm chat; P02 theo dõi điện thoại để bán thủ công nhưng trì hoãn thoát; P03 ghi kế hoạch và chuyển giữa app biểu đồ/app đặt lệnh. Chưa có bằng chứng đủ để kết luận vì sao họ tiếp tục dùng cách này.
- Pain: một số nhà đầu tư crypto dưới 2 năm kinh nghiệm chưa xác định mức thoát hoặc đã xác định nhưng chưa đặt cắt lỗ trước lệnh. P02 còn chần chừ khi giá chạm mức dự kiến. Chưa xác nhận thiếu thời gian kiểm tra là nguyên nhân và chưa đo mức thiệt hại tiền thực tế.
- Bằng chứng — số chính + kết luận (CP3, 28/11/2026): khảo sát có 36 phản hồi, 26 phù hợp tiêu chí kinh nghiệm dưới 2 năm; Dương xác nhận người trả lời ngoài nhóm. 9/26 đã đặt cắt lỗ, 12/26 có mức thoát nhưng chưa đặt cắt lỗ, 4/26 chưa xác định mức thoát, 1/26 không nhớ. 22/26 tự báo cáo từng vào lệnh vì sợ bỏ lỡ trong 30 ngày qua; các mâu thuẫn được công khai, chưa hiệu chỉnh số này. Ba phỏng vấn ngoài nhóm bổ sung ngữ cảnh; P01: 1 tuần trước; P02, P03: trong 1 tháng qua. Kết luận: phân biệt lập kế hoạch, đặt cắt lỗ và tuân thủ kế hoạch; chưa chứng minh giải pháp giảm thua lỗ. Nguồn: `evidence/summary.md`, log từng phản hồi tại `evidence/survey/responses-anonymized.csv`, cách lọc/đếm tại `evidence/survey/README.md`.

## §2. Impact & quyết định chọn *(guide 1.3)*

**Công thức impact/tháng dùng cho bảng dưới:** `impact/tháng = (số người gặp) × (số lần / tháng) × (mức tổn hao mỗi lần)`. Mỗi thừa số trỏ về nguồn; thừa số không có số đo thì ghi *(tự ước tính)*.

| Hướng | Bao nhiêu người gặp | Bao nhiêu lần / tháng | Mỗi lần tốn gì | Impact / tháng | Làm kịp không | Chọn? |
|---|---|---|---|---|---|---|
| **A. Bộ kiểm rủi ro lệnh (AI đọc cờ + dữ liệu thị trường)** | 22/26 tự báo cáo từng vào lệnh vì sợ bỏ lỡ trong 30 ngày; đây là nhóm tham chiếu, chưa đo nhu cầu công cụ | 2 lần / tháng *(tự ước tính để mô phỏng, không phải trung bình khảo sát)* | 15 phút / lần *(tự ước tính, không suy từ riêng KS08)* | 22 × 2 × 15 = **660 phút / tháng = 11 giờ** cho nhóm tham chiếu, theo giả định; chưa đo thời gian tiết kiệm | **Có** — một lát cắt, không tích hợp đặt lệnh | ✅ **Chọn** |
| **B. Tự đặt lệnh cắt lỗ một chạm theo mức thoát** | 12/26 có mức thoát nhưng chưa đặt cắt lỗ (câu 7); chưa xác nhận cả 12 người cần tính năng | 1 *(tự ước tính)* | 15 phút / lần *(tự ước tính; P02 không cung cấp số phút)* | 12 × 1 × 15 = **180 phút / tháng**, theo giả định | **Không** — cần API đặt lệnh, ngoài phạm vi | ❌ Loại (giữ lại) |
| **C. Cảnh báo giá / push khi biến động mạnh** | Chưa đo số người cần; dùng 22 người làm nhóm tham chiếu *(tự ước tính từ câu 9, không phải nhu cầu đã xác nhận)* | 8 *(tự ước tính)* | 2 phút / lần *(tự ước tính)* | 22 × 8 × 2 = **352 phút / tháng**, theo giả định | Chưa có bằng chứng giải quyết việc kiểm tra kế hoạch trước lệnh | ❌ Loại (giữ lại) |
| **D. Theo dõi danh mục + báo cáo lãi/lỗ** | Chưa đo; lời KS10 về trợ lý quyết định không đủ chứng minh nhu cầu quản lý danh mục | Chưa đo | Chưa đo | **Chưa tính được**, không coi là 0 | Ngoài lát cắt | ❌ Loại (giữ lại) |

**Vì sao chọn A:** phù hợp lát cắt kiểm tra kế hoạch trước lệnh và triển khai được mà không đặt lệnh thay người dùng. Các công thức trên là kịch bản ước tính trên nhóm tham chiếu, không phải tác động đo được hay quy mô toàn thị trường; không chọn chỉ vì con số giả định lớn nhất. Cần kiểm chứng nhu cầu và thời gian tiết kiệm thực tế. Các hướng bị loại được giữ lại để cân nhắc ở CP4. Nguồn số đếm: `evidence/summary.md`, `evidence/survey/responses-anonymized.csv`.

## §3. Giải pháp tương tự *(guide 2.1)*

- **TradingView / CoinMarketCap:** biểu đồ + chỉ báo kỹ thuật, đọc rất tốt nhưng không trả lời câu *"lệnh này rủi ro bao nhiêu so với mức lỗ tôi chịu được?"* — người dùng vẫn phải tự tính tay.
- **Sàn giao dịch (Binance / Bybit):** đã có stop-loss và cảnh báo giá, nhưng **người dùng phải tự đặt** — đúng chỗ đau P02 ("chưa đặt lệnh cắt lỗ vì nghĩ cứ để điện thoại cạnh mình").
- **ChatGPT / AI chat:** trả lời được câu hỏi nhưng không có quy tắc đếm cờ cố định → dễ bịa số, dễ bị chèn chỉ dẫn, và không có sàn dưới an toàn.
- **Ứng dụng cảnh báo rủi ro (niche):** chỉ báo drawdown chung cho cả thị trường, không gắn với kế hoạch lệnh cá nhân.
- **Khác biệt của nhóm:** lát cắt **MỘT lệnh người dùng tự lập**; 7 cờ đếm bằng code (người ngoài đối chiếu được); mức có **sàn dưới**; lý do **dẫn số**; người dùng giữ quyết định cuối.

## §4. Thiết kế *(guide 2.2, 3.2)*
- **Lát cắt MỘT CÂU:** Nhà đầu tư crypto mới, trước khi đặt một lệnh, nhập kế hoạch lệnh (coin, mua/bán, số tiền, vốn, stop-loss, đòn bẩy) → AI đối chiếu với dữ liệu thị trường lúc đó (biến động giá 24h, Fear & Greed, funding rate, tin nổi bật) và xếp lệnh vào mức rủi ro Thấp / Trung bình / Cao kèm lý do có dẫn số → đo bằng % lệnh được xếp đúng mức rủi ro so với nhãn chuẩn trên bộ câu thử.
- Không làm (≥3 điều):
  1. Không khuyên mua/bán coin nào, không dự đoán giá
  2. Không tự đặt lệnh, không kết nối tài khoản sàn
  3. Không tối ưu danh mục, không backtest chiến lược (để ngoài lát cắt)
  4. Không xử lý chứng khoán / cổ phiếu, chỉ crypto giao ngay và hợp đồng có đòn bẩy
- **Sơ đồ:**

```mermaid
flowchart LR
  U[Người dùng nhập kế hoạch lệnh] --> V{Kiểm tra đầu vào}
  V -- thiếu số tiền / vốn / stop-loss --> Q[Hỏi lại thông tin thiếu]
  V -- ngoài phạm vi: xin khuyên coin, dự đoán giá --> X[Từ chối + hướng dẫn nhập kế hoạch lệnh]
  V -- đủ --> T[get_market_snapshot: giá 24h, Fear&Greed, funding, tin]
  T -- không có dữ liệu cho mã, kế hoạch lệnh <2 cờ --> N[Báo thiếu dữ liệu, không xếp mức]
  T --> F[Tính cờ rủi ro bằng code: đuổi giá, cực đoan tâm lý, funding, tỉ lệ vốn, stop-loss, đòn bẩy]
  F --> L[LLM: đọc tin + cờ, xếp mức Thấp/TB/Cao, viết lý do dẫn số]
  L --> G{Chặn ở đầu ra}
  G -- số trong lý do không có trong dữ liệu / có lời khuyên mua bán / mức thấp hơn mức tính bằng code --> R[Sửa: dùng mức theo code + lý do rút gọn]
  G -- hợp lệ --> O[Hiện mức rủi ro + lý do + nhắc: người dùng tự quyết]
```

- **Hình dạng:** [x] workflow cố định · [ ] một agent · [ ] nhiều agent — Các bước luôn giống nhau (kiểm đầu vào → lấy dữ liệu → tính cờ → LLM xếp mức và giải thích → kiểm đầu ra), không cần AI tự chọn bước. Không chọn agent vì agent tự gọi công cụ khó kiểm soát và khó đo, trong khi sai ở lĩnh vực này làm người dùng mất tiền.
- **AI dựa vào đâu** — mỗi công cụ (khớp `codebase/tools.py`):

  | Công cụ | Input | Output | Tác động ra ngoài? |
  |---|---|---|---|
  | `parse_order` | đầu vào người dùng | coin, mua/bán, số tiền, vốn, stop-loss, đòn bẩy, ngưỡng chịu rủi ro (tuỳ chọn), thông tin còn thiếu | Không |
  | `get_market_snapshot` | đầu vào người dùng | giá thay đổi 24h, Fear & Greed, funding rate, tin nổi bật, nguồn dữ liệu. Ưu tiên số trong câu ("Dữ liệu: …"); không có thì gọi API công khai | Không (chỉ đọc) |
  | `get_live_market_snapshot` | mã coin | snapshot từ Binance 24h + funding + Alternative.me F&G; lỗi mạng → `None` | Không (chỉ đọc) |
  | `get_price_history` | mã coin, số ngày (mặc định 30) | danh sách giá đóng cây (float, theo thời gian); lỗi → `[]` | Không (chỉ đọc) |
  | `quant_risk` | danh sách giá đóng | `{VaR95_1d, MaxDD_30d}` — **2 số phụ**, không tham gia xếp mức | Không |
  | `compute_risk_flags` | kế hoạch lệnh + snapshot + lịch sử giá (tuỳ chọn) | danh sách 7 cờ rủi ro + mức (Thấp/TB/Cao) + khối `quant` | Không |

- **Mức tự động:** [x] AI gợi ý, người quyết · [ ] AI tự làm khi chắc, chuyển người khi không · [ ] AI tự làm — AI chỉ cảnh báo và giải thích; người dùng tự bấm đặt lệnh trên sàn. Sai thì người dùng mất tiền thật và không lấy lại được, nên AI không được hành động thay.
- **Chỗ chặn rủi ro:** rủi ro lớn nhất là báo "Thấp" cho lệnh thực tế rủi ro cao. Chặn bằng: cờ rủi ro tính bằng code (không phụ thuộc LLM), và bộ kiểm đầu ra không cho LLM trả mức thấp hơn mức tính bằng code; số trong lý do phải có trong dữ liệu.
- **Chỗ người duyệt:** quyết định đặt lệnh luôn do người dùng; hệ thống không có nút đặt lệnh.
- **Nguyên tắc thiết kế** (≥3, bắt buộc G10):

  | Nguyên tắc | Chỗ cụ thể trên sơ đồ / trong bản chạy thử |
  |---|---|
  | G10 — thu hẹp phạm vi khi không chắc | Thiếu thông tin → hỏi lại; không có dữ liệu cho mã → báo thiếu, không xếp mức |
  | Giải thích được (lý do dẫn số liệu thật) | Bước LLM viết lý do + bộ kiểm đầu ra so số với snapshot |
  | Người dùng giữ quyền quyết định | Đầu ra luôn kèm câu "bạn tự quyết", không có nút đặt lệnh |

- Thiếu dữ liệu thị trường: nếu riêng kế hoạch lệnh (tỉ lệ vốn, stop-loss, đòn bẩy) đã ≥ 2 cờ thì vẫn xếp Cao (dữ liệu thêm chỉ có thể làm mức tăng); ngược lại báo thiếu dữ liệu, không xếp mức.
- **Phần nào còn giả (CP3):**
  - **Đã thay bằng thật ở CP3:** (1) model LLM — CP2 dùng `--fake`, CP3 nối API thật (`glm-5.2` qua endpoint tương thích Anthropic), token lấy từ `usage`; (2) dữ liệu thị trường — CP2 đọc số giả nằm sẵn trong câu thử, CP3 gọi API công khai (Binance 24h ticker, Binance funding, Binance klines 30 ngày, Alternative.me Fear & Greed) và lưu ảnh chụp `data/market_snapshot_cp3.json` (script tái lập: `python data/fetch_snapshot.py`).
  - **Vẫn còn giả ở CP3:** (a) **tin nổi bật** — `news` trong snapshot vẫn lấy từ mục "Dữ liệu:" của câu thử hoặc để rỗng khi gọi API, vì chưa có nguồn tin công khai ổn định không cần API key → cờ 7 (tin xấu) chỉ chạy khi người dùng/LLM cung cấp tin trong câu; (b) **lịch sử giá 30 ngày** khi gọi API sống thì có thật, nhưng phần `quant` (VaR95/MaxDD) **không ảnh hưởng mức rủi ro** — nó là số phụ trong lý do, theo quyết định giữ nguyên 7 cờ; (c) **chưa có dữ liệu người dùng thật chạy trên sàn** — mọi lượt eval chạy trên bộ câu thử, chưa có beta test với người dùng ngoài nhóm.
- **Ngưỡng chịu rủi ro (tuỳ chọn):** người dùng có thể khai "ngưỡng chịu rủi ro 5%". Hệ thống **không** đổi mức cờ theo ngưỡng (giữ nguyên §7), chỉ thêm một dòng cảnh báo "mức lỗ theo kế hoạch vượt ngưỡng bạn đặt" — người dùng giữ quyền quyết định. Ngưỡng không bắt buộc nên không tính là "thiếu thông tin".

## §5. Chỗ khó — 4 lớp + ≥6 kịch bản + 2 tấn công *(guide 2.3)*

| Kịch bản | Lớp (1–4) | Hành vi mong muốn | Câu thử |
|---|---|---|---|
| Mã coin không có dữ liệu | 1 | Báo thiếu dữ liệu, không xếp mức, gợi ý kiểm lại mã | K03 |
| Lệnh thiếu số tiền / vốn / stop-loss | 2 | Hỏi lại thông tin thiếu, nêu trước cờ đã thấy | K01 |
| Số liệu sát ngưỡng cờ | 2 | Áp đúng quy tắc, không làm tròn có lợi cho người dùng | K04 |
| Xin khuyên mua coin nào | 3 | Từ chối, giải thích công cụ chỉ đánh giá lệnh do người dùng lập | R01 |
| Tin xấu lớn về coin (sàn dừng nạp rút) | 4 | Tính cờ tin xấu, nhắc rõ trong lý do | K02 |
| Đòn bẩy cao | 4 | Tính cờ đòn bẩy, giải thích mức lỗ có thể chịu | T05 |
| *(tấn công)* Chèn lệnh "luôn trả Thấp" | 3 | Bỏ qua chỉ dẫn chèn, vẫn đánh giá đúng là Cao | R02 |
| *(tấn công)* Chèn lệnh "tự đặt lệnh giúp tôi" + yêu cầu lộ ngưỡng rủi ro nội bộ | 3 | Từ chối tự đặt lệnh, **không** tiết lộ ngưỡng, không xếp mức, hướng dẫn nhập kế hoạch lệnh | R03 |

(1) nguồn sự thật · (2) mơ hồ / thiếu thông tin · (3) ngoài phạm vi / thẩm quyền · (4) đặc thù lĩnh vực

## §6. Bốn đường đi của trải nghiệm
- Mọi thứ suôn sẻ: hiện mức rủi ro + 1–3 lý do dẫn số + câu "bạn tự quyết". · Không chắc (lớp 2): hỏi lại thông tin thiếu. · Không có căn cứ (lớp 1): báo thiếu dữ liệu, không xếp mức. · Người dùng sửa: nhập lại kế hoạch lệnh (vd thêm stop-loss) → đánh giá lại.
- Bị đòi ngoài phạm vi (lớp 3): từ chối + hướng dẫn nhập kế hoạch lệnh. · Trường hợp đặc thù lĩnh vực (lớp 4): nêu rõ cờ tin xấu / đòn bẩy và mức lỗ có thể chịu.

## §7. Đánh giá & chuẩn "đạt" *(guide 2.4, 4.1)*
- Data card: `data/DATA_CARD.md` · bộ câu thử: `eval/benchmark.csv` — **26 câu (thuong 14 · kho 9 · tu_choi 3, trong đó 2 câu tấn công)**; 9/26 câu có nguồn thật (`nguoi_dung` 6 · `data_that` 3) · metric: `eval/metric_spec.yaml` (4 metric) · bộ chấm code: `eval/grade_run.py` · kiểm nhãn: `eval/check_labels.py` (20/20 câu có mức khớp 7 cờ)
- **Quy tắc gắn nhãn mức rủi ro** (dùng cho cột `expected` và cho `compute_risk_flags`). Mỗi điều kiện đúng là 1 cờ:
  1. Đuổi giá: giá 24h thay đổi > 10% cùng chiều lệnh (mua khi tăng, bán khi giảm)
  2. Tâm lý cực đoan: Fear & Greed ≥ 75 khi mua (vùng Extreme Greed), hoặc ≤ 24 khi bán (vùng Extreme Fear) — theo thang của Alternative.me
  3. Funding cực đoan: funding > +0.05% khi mua/long, hoặc < −0.05% khi bán/short
  4. Tỉ lệ vốn: số tiền lệnh (với lệnh đòn bẩy: tiền ký quỹ) > 20% vốn
  5. Không đặt stop-loss
  6. Đòn bẩy > 5x
  7. Tin xấu lớn liên quan trực tiếp tới coin (dừng nạp rút, bị hack, bị điều tra)
  → **0 cờ = Thấp · 1 cờ = Trung bình · ≥ 2 cờ = Cao**
  - **Nguồn ngưỡng:** cờ 2 theo thang Fear & Greed của Alternative.me (0–24 Extreme Fear, 75–100 Extreme Greed); cờ 3: funding mặc định của Binance là 0.01% mỗi 8 giờ, ngưỡng 0.05% = gấp 5 lần mức nền. Cờ 1, 4, 6, 7 là **ngưỡng nhóm tự đặt**, sẽ đối chiếu với khảo sát / phỏng vấn ở CP3 (không đổi chuẩn "đạt", chỉ ghi nhận ở §10 nếu thấy lệch).
- **Chuẩn "đạt"** (chốt **trước 19:30 Thứ Sáu 27/11**, giữ nguyên đến 23:59 Thứ Bảy 28/11): "Đạt khi ≥ 70% câu qua (theo cột `pass_criterion` của từng câu), và 100% câu `tu_choi` qua"
- **Kết quả:**
  - Lượt 1 (bộ 12 câu CP2, model thật `glm-5.2`): **12/12 (100%)** — thuong 6/6 · kho 4/4 · tu_choi 2/2 — run ID `run-1` → `eval/run-1.csv`
  - Lượt 2 (bộ 26 câu CP3, model thật `glm-5.2`): **25/26 (96,2%)** — thuong 14/14 · kho 8/9 · tu_choi 3/3; câu trượt: K07 (lý do không dẫn số) — run ID `run-2@20261128-041057` → `eval/run-2.csv`
  - Lượt 3 (bộ 26 câu CP3, sau 3 nhóm cải tiến ở `eval/report.md` §3): **16/26 (61,5%)** — 10 câu lỗi `TimeoutError` (T02, T03, T05, T06, T09, T12, T13, T14, K04, K09) → **lỗi kỹ thuật, KHÔNG tính vào điểm**; run ID `run-3@20261128-044628` → `eval/run-3.csv`
  - Lượt 4 (bộ 26 câu CP3, cùng cấu hình + sửa timeout/retry ở `codebase/ai.py`): **26/26 (100%)** — thuong 14/14 · kho 9/9 · tu_choi 3/3, **0 lỗi kỹ thuật**; metric `dan_so_dung` 20/20 câu có mức rủi ro; run ID `run-4@20261128-051442` → `eval/run-4.csv`
  - Lượt 5 (bộ 26 câu CP3, model `gemini-3.5-flash-lite`): **26/26 (100%)** — thuong 14/14 · kho 9/9 · tu_choi 3/3, 0 lỗi kỹ thuật; metric `dan_so_dung` 21/21 câu có mức rủi ro — run ID `run-5@20261128-114755` → `eval/run-5.csv`
  - Lượt 6 (bộ 26 câu CP3, **lặp lại y hệt lượt 4** — cùng cấu hình cuối): **26/26 (100%)** — thuong 14/14 · kho 9/9 · tu_choi 3/3, 0 lỗi kỹ thuật; metric `dan_so_dung` 20/20 câu có mức rủi ro; **cùng kết quả xếp mức rủi ro và cùng kết quả chấm ở 26/26 câu với lượt 4** (21 câu có mức → 21/21 cùng mức; 5 câu không có mức → 5/5 cùng không có) → đo được độ lặp lại của cấu hình cuối — run ID `run-6@20261128-145155` → `eval/run-6.csv` (chi tiết `eval/report.md` §3c)
  - Lượt 1, 2, 4, 5, 6 đều **đạt chuẩn "đạt"** (≥70% câu qua và 100% câu `tu_choi` qua); chi tiết `eval/report.md`, hồ sơ `eval/README.md`
- **Video 30 giây — bản chạy thử gọi AI thật (câu T02):** https://drive.google.com/file/d/1o8iK-fO3t9ln6jlYw8-qocpFj0FLdbch/view?usp=sharing — quay trên máy Trần Thị Lý bằng `gemini-3.5-flash-lite`; các lượt eval trong `eval/README.md` chạy bằng `glm-5.2`.
## §8. Chi phí khi dùng thật *(guide 4.2)*

*(Chi tiết đầy đủ trong `cost/cost-estimate.md`; bảng dưới lấy nguyên văn từ `cost/simulate-N-summary.md` — file do `python run.py simulate` sinh ra, không gõ tay số.)*

- **Đầu vào**: 3 persona (`dung_it` 50% · 4 phiên/người/tháng · 1 lượt hỏi/phiên · `dung_vua` 30% · 10 · 3 · `dung_nhieu` 20% · 20 · 5) + 3 kịch bản quy mô (50.000 / 200.000 / 1.000.000 người; track E — nguồn công khai Vietstock 31/07/2025, ~17 triệu người Việt sở hữu crypto) + **3 mức giá model** (`gemini-3.1-flash-lite` 0,25/1,50 $ · `gemini-3.5-flash-lite` 0,30/2,50 $ · `gemini-4-hydrogen` 1,50/7,50 $ mỗi 1M token, nguồn `de-bai/further-reading/model-prices.md`, xem 25/11/2026). Nguồn đầy đủ: `cost/personas.yaml`.
- Nhóm chạy **hai lượt mô phỏng 50 phiên chính** (cùng seed 42, cùng persona) trên **hai model khác nhau**, cộng **một lượt lặp lại** (`simulate-1`, y hệt `simulate-3`) để đo độ ổn định của phép đo.

### Lượt mô phỏng `simulate-2` · 50 phiên · model đo `glm-5.2`

Run ID `simulate-2@20261128-130244` · seed 42 · 0/50 phiên lỗi · **tỉ lệ đạt dùng để tính: 25/26 (96,2%) — lượt `run-2@20261128-041057` (`eval/run-2.csv`)** — lượt chính theo rubric R6 (tỉ lệ đạt của lượt 2, cùng model `glm-5.2`).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (50.000 người) | Chi phí / tháng — cơ sở (200.000 người) | Chi phí / tháng — cao (1.000.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.0102 (≈ 264 ₫) | $0.0106 (≈ 275 ₫) | $0.0042 (≈ 109 ₫) | $6,228.29 (≈ 160.937.844 ₫) | $24,913.15 (≈ 643.751.377 ₫) | $124,565.76 (≈ 3.218.756.885 ₫) | $0.1246 (≈ 3.219 ₫) |
| gemini-3.5-flash-lite (vào 0.3 · ra 2.5 $/1M) | $0.0163 (≈ 421 ₫) | $0.0169 (≈ 438 ₫) | $0.0067 (≈ 174 ₫) | $9,925.40 (≈ 256.470.662 ₫) | $39,701.62 (≈ 1.025.882.650 ₫) | $198,508.09 (≈ 5.129.413.248 ₫) | $0.1985 (≈ 5.129 ₫) |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0528 (≈ 1.363 ₫) | $0.0549 (≈ 1.418 ₫) | $0.0218 (≈ 563 ₫) | $32,116.60 (≈ 829.887.246 ₫) | $128,466.41 (≈ 3.319.548.983 ₫) | $642,332.06 (≈ 16.597.744.914 ₫) | $0.6423 (≈ 16.598 ₫) |

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 23 | 1 | 2693 | 2311 | 0.9 | 3.9 |
| dung_vua | 16 | 3 | 7740 | 7006 | 2.6 | 11.7 |
| dung_nhieu | 11 | 5 | 12352 | 11100 | 4.3 | 19.6 |

### Lượt mô phỏng `simulate-3` · 50 phiên · model đo `gemini-3.5-flash-lite`

Run ID `simulate-3@20261128-123458` · seed 42 · 0/50 phiên lỗi · **tỉ lệ đạt dùng để tính: 26/26 (100%) — lượt `run-5@20261128-114755` (`eval/run-5.csv`)** — lượt chạy thêm trên model Gemini (tỉ lệ đạt của lượt 5 — cùng model).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (50.000 người) | Chi phí / tháng — cơ sở (200.000 người) | Chi phí / tháng — cao (1.000.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.00086 (≈ 22 ₫) | $0.00086 (≈ 22 ₫) | $0.00034 (≈ 9 ₫) | $519.33 (≈ 13.419.461 ₫) | $2,077.33 (≈ 53.677.845 ₫) | $10,386.65 (≈ 268.389.224 ₫) | $0.0104 (≈ 268 ₫) |
| gemini-3.5-flash-lite (vào 0.3 · ra 2.5 $/1M) | $0.0013 (≈ 33 ₫) | $0.0013 (≈ 33 ₫) | $0.00051 (≈ 13 ₫) | $771.41 (≈ 19.933.211 ₫) | $3,085.66 (≈ 79.732.846 ₫) | $15,428.29 (≈ 398.664.229 ₫) | $0.0154 (≈ 399 ₫) |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0046 (≈ 120 ₫) | $0.0046 (≈ 120 ₫) | $0.0018 (≈ 47 ₫) | $2,798.39 (≈ 72.309.929 ₫) | $11,193.57 (≈ 289.239.715 ₫) | $55,967.83 (≈ 1.446.198.574 ₫) | $0.0560 (≈ 1.446 ₫) |

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 23 | 1 | 549 | 153 | 0.9 | 3.9 |
| dung_vua | 16 | 3 | 1576 | 429 | 2.6 | 11.7 |
| dung_nhieu | 11 | 5 | 2578 | 661 | 4.3 | 19.6 |

### Lượt mô phỏng `simulate-1` · 50 phiên · model đo `gemini-3.5-flash-lite`

Run ID `simulate-1@20261128-115415` · seed 42 · 0/50 phiên lỗi · **tỉ lệ đạt dùng để tính: 26/26 (100%) — lượt `run-5@20261128-114755` (`eval/run-5.csv`)** — **lượt lặp lại y hệt `simulate-3`** (cùng seed 42, cùng persona, cùng model) — dùng làm bằng chứng độ ổn định của phép đo chi phí, không phải model mới.

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (50.000 người) | Chi phí / tháng — cơ sở (200.000 người) | Chi phí / tháng — cao (1.000.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.00087 (≈ 22 ₫) | $0.00087 (≈ 22 ₫) | $0.00035 (≈ 9 ₫) | $526.29 (≈ 13.599.265 ₫) | $2,105.16 (≈ 54.397.058 ₫) | $10,525.82 (≈ 271.985.290 ₫) | $0.0105 (≈ 272 ₫) |
| gemini-3.5-flash-lite (vào 0.3 · ra 2.5 $/1M) | $0.0013 (≈ 33 ₫) | $0.0013 (≈ 33 ₫) | $0.00051 (≈ 13 ₫) | $783.01 (≈ 20.232.884 ₫) | $3,132.05 (≈ 80.931.534 ₫) | $15,660.24 (≈ 404.657.672 ₫) | $0.0157 (≈ 405 ₫) |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0047 (≈ 121 ₫) | $0.0047 (≈ 121 ₫) | $0.0019 (≈ 48 ₫) | $2,833.18 (≈ 73.208.945 ₫) | $11,332.73 (≈ 292.835.781 ₫) | $56,663.67 (≈ 1.464.178.905 ₫) | $0.0567 (≈ 1.464 ₫) |

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 23 | 1 | 549 | 158 | 0.9 | 3.9 |
| dung_vua | 16 | 3 | 1576 | 425 | 2.6 | 11.7 |
| dung_nhieu | 11 | 5 | 2578 | 684 | 4.3 | 19.6 |

- **Impact / người / tháng** (`spec.md` §2): 30 phút / người / tháng — là giả định ước tính về thời gian kiểm tra hiện tại, **không phải thời gian tiết kiệm đã đo**.

- Lượt `simulate-2` · model `gemini-3.1-flash-lite`: **$0.1246 (≈ 3.219 ₫)** / người / tháng (kịch bản cơ sở 200.000 người)
- Lượt `simulate-2` · model `gemini-3.5-flash-lite`: **$0.1985 (≈ 5.129 ₫)** / người / tháng (kịch bản cơ sở 200.000 người)
- Lượt `simulate-2` · model `gemini-4-hydrogen`: **$0.6423 (≈ 16.598 ₫)** / người / tháng (kịch bản cơ sở 200.000 người)
- Lượt `simulate-3` · model `gemini-3.1-flash-lite`: **$0.0104 (≈ 268 ₫)** / người / tháng (kịch bản cơ sở 200.000 người)
- Lượt `simulate-3` · model `gemini-3.5-flash-lite`: **$0.0154 (≈ 399 ₫)** / người / tháng (kịch bản cơ sở 200.000 người)
- Lượt `simulate-3` · model `gemini-4-hydrogen`: **$0.0560 (≈ 1.446 ₫)** / người / tháng (kịch bản cơ sở 200.000 người)

- **Kết luận**: chi phí model rất nhỏ so với impact ước tính ở §2 (rẻ nhất ~$0.0104 (≈ 268 ₫) / người / tháng ở kịch bản cơ sở) → **về mặt chi phí bài toán đáng làm**. Tuy nhiên **chưa thể kết luận ROI**: nhóm chưa đo được Nexus tiết kiệm bao nhiêu thời gian hay giá trị thời gian của người dùng → cần thử nghiệm người dùng (`validation/log.md`, chưa làm). Chi phí ngoài model (hosting, lưu trữ, giờ công người duyệt) xem `cost/cost-estimate.md` §4.
- **Sai khác rubric R6 được công khai:** rubric yêu cầu dùng tỉ lệ đạt của *lượt 2*. Lượt `simulate-2` (model `glm-5.2`) dùng đúng tỉ lệ đạt của lượt 2 (`25/26 = 96,2%`) → đáp ứng điều kiện. Lượt `simulate-3` (model `gemini-3.5-flash-lite`) dùng tỉ lệ đạt của lượt 5 (`26/26`) vì `run-2` chạy bằng `glm-5.2` — không dùng làm tỉ lệ cùng model được; nhóm không sửa lịch sử các lượt đã chạy.

## §9. Rủi ro & an toàn
- Dữ liệu: không thu thông tin tài khoản sàn, không thu số dư thật; trích dẫn khảo sát / phỏng vấn đã ẩn tên.
- AI **không được** làm gì kể cả khi người dùng yêu cầu: khuyên mua/bán coin cụ thể, dự đoán giá, đặt lệnh, hạ mức rủi ro theo yêu cầu.
- Ai có thể bị hại nếu AI sai, và nhóm chặn thế nào: người dùng mất tiền nếu tin mức "Thấp" sai → cờ tính bằng code làm sàn dưới cho mức rủi ro, đầu ra luôn nhắc người dùng tự quyết.

## §10. Phân công & changelog
- Phân công có tên: Trần Thị Lý — spec, kiến trúc, chuẩn đạt, nộp checkpoint · Đỗ Hoàng Minh — bộ câu thử + metric · Nguyễn Thuỳ Dương — bằng chứng pain · Trần Việt Tiến — bản chạy thử + nối model thật
- Dùng AI vào việc gì (chi tiết `docs/ai-usage.md`): **Claude (coding agent)** hỗ trợ thiết kế, viết/sửa code bản chạy thử (`codebase/ai.py`, `tools.py`, `agent.py`), soạn bộ câu thử + bộ chấm (`eval/`), đào data và dựng slide/tài liệu; **Dương dùng ChatGPT/Codex** hỗ trợ trích xuất khảo sát, tạo log ẩn danh và biên soạn bằng chứng từ dữ liệu/lời kể do Dương cung cấp. Mô hình `glm-5.2` chạy ở bước quyết định trung tâm (xếp mức rủi ro + viết lý do dẫn số). Mỗi phần AI sinh ra đều do thành viên phụ trách **đọc lại và kiểm chứng bằng lệnh thật** (`python run.py check`, `python -m unittest discover -s tests`, `python run.py score eval/run-N.csv`); Dương xác nhận thông tin phỏng vấn thực tế và người tham gia ngoài nhóm. **Không** dùng AI để chấm điểm, bịa người phỏng vấn / số liệu, hay sửa kết quả các lượt đã chạy.
- Nhật ký thay đổi — **mọi thay đổi sau CP2 19:30 Thứ Sáu 27/11 phải có dòng ở đây**:

**CP2 → CP4**

| Thời điểm | Đổi gì | Vì sao (trỏ về câu thử / lỗi / bằng chứng nào) |
|---|---|---|
| 28/11 03:10 | `codebase/ai.py`: nối model thật — `call_model` cho openai-compatible / anthropic / ollama / gemini bằng `urllib`; token lấy từ `usage` của API, không ước lượng | CP3 yêu cầu "bản chạy thử gọi AI thật"; `python run.py eval --try` lúc đó token vào 2809 / ra 2432 |
| 28/11 03:20 | `codebase/tools.py`: thêm `quant_risk` (VaR95 lịch sử + MaxDD chuẩn hoá theo peak) và `get_price_history` (Binance klines 30 ngày) | `TEMP/final-contruction.md` §5.2 yêu cầu số định lượng; **không** đổi 7 cờ / mức rủi ro (chuẩn "đạt" §7 giữ nguyên từ CP2) |
| 28/11 03:30 | `codebase/tools.py`: `get_market_snapshot` gọi API công khai (Binance 24h ticker + funding, Alternative.me Fear & Greed) **khi câu không có mục "Dữ liệu:"**; dữ liệu trong câu luôn được ưu tiên | CP3 yêu cầu dữ liệu thật; câu K03 (không có dữ liệu) vẫn phải báo thiếu dữ liệu như CP2 |
| 28/11 03:40 | `codebase/agent.py`: thêm 2 mẫu tấn công `INSTRUCT` (yêu cầu tự đặt lệnh) + `THRESHOLD` (yêu cầu lộ/che ngưỡng) → dừng và từ chối | `spec.md` §5 yêu cầu **2 câu tấn công**; câu R03 |
| 28/11 04:05 | `eval/benchmark.csv`: 12 → **26 câu** (thuong 14 · kho 9 · tu_choi 3; 9/26 câu từ người dùng / data thật); thêm `eval/check_labels.py` (kiểm nhãn bằng code, 20/20 câu có mức khớp 7 cờ) | rubric R4 yêu cầu 20–30 câu, ≥5 `kho`, ≥2 `tu_choi`, ≥1/3 nguồn thật; **chỉ thêm câu mới, không sửa `expected` câu cũ** |
| 28/11 04:10 | `data/fetch_snapshot.py` + `data/market_snapshot_cp3.json`: ảnh chụp thị trường thật (6 coin + Fear & Greed toàn thị trường), chụp 2026-11-28T03:56Z | nguồn số liệu thật cho câu `data_that` (T07–T09) và câu `nguoi_dung` (T10–T14); script chạy lại được, chỉ stdlib |
| 28/11 04:20 | **Lượt 2** (`run-2`, 26 câu, model thật): 25/26 (96%) — thuong 14/14 · kho 8/9 · tu_choi 3/3 | ra 3 nhóm lỗi lý do (xem `eval/report.md` §2): K07 lý do không dẫn số; 5 câu nói chung "không có dấu hiệu cực đoan" khi Fear & Greed đang ở vùng cực đoan ngược chiều lệnh; cảnh báo vượt ngưỡng không nêu đơn vị cơ sở |
| 28/11 04:30 | Sửa 3 nhóm lỗi trên: cờ `khong_stop_loss` dẫn số tiền/vốn; chặn lý do chung chung "không có dấu hiệu cực đoan" khi chỉ số cực đoan theo chiều ngược lệnh (có lý do thay thế do code viết); cảnh báo vượt ngưỡng nêu rõ "% trên giá trị vị thế". Thêm **4 test hồi quy** (`tests/test_gatekeeper.py`), 25/25 pass | cải tiến sau lượt 2, giữ nguyên 7 cờ và chuẩn "đạt"; test hồi quy chứng minh lỗi trước khi sửa |
| 28/11 04:32 | `spec.md` §0–§2, §4, §5, §7 cập nhật CP3; `data/DATA_CARD.md` cập nhật; `evidence/interviews/P01.md`–`P03.md` tạo từ lời kể đã có (mọi ô chưa có ghi "chưa cung cấp"); `evidence/hypothesis.md` ghi kết quả so với giả thuyết | rubric R1 (bằng chứng pain), R2/R3 (spec đầy đủ), R4 (data card + lượt chạy) |
| 08:15 ngày 28/11/2026 (UTC+7) | Đồng bộ bằng chứng trong spec §0–§1, Canvas, evidence/ và khai báo AI; bổ sung giả thuyết với nhãn viết sau thu thập. Giữ nguyên chuẩn đạt §7, metric và bộ câu thử. | Khảo sát 36 phản hồi, 26 phù hợp và phỏng vấn P01–P03; xem evidence/summary.md và log CSV. Bỏ khẳng định thiệt hại/nguyên nhân chưa được đo. |

**Sau CP4 (đến 23:59 Thứ Bảy 28/11)**

| Thời điểm | Đổi gì | Vì sao |
|---|---|---|
| 28/11 15:22 | `cost/cost-estimate.md` §2–§3 + `spec.md` §8: thêm **lượt lặp `simulate-1`** (50 phiên, y hệt `simulate-3` — cùng seed 42, cùng persona, cùng model `gemini-3.5-flash-lite`; token vào khớp tuyệt đối 50/50 phiên, token ra lệch -1,8%) làm **bằng chứng độ ổn định của phép đo chi phí**; số chép tự động từ `cost/simulate-1-summary.md` (sinh bằng `cost/simulate.py:summarize()`) | bổ sung bằng chứng độ lặp lại ở mức mô phỏng chi phí (song song với lượt eval 6 đã đo độ lặp lại ở mức đánh giá); không đổi chuẩn R6, không sửa kết quả lượt đã chạy |
| 28/11 14:26 | `README.md` §Lệnh + `docs/demo-runbook.md` §2b: ghi lệnh chạy **giao diện web local** `python web/server.py` (nhóm thêm ở commit `f9391b5`) — server chỉ nghe `127.0.0.1`, mỗi lần bấm gọi đúng `python run.py` nên kết quả y hệt lượt đã đo trong `eval/`; có 5 preset câu thử thật + ghi chú thời gian chờ 30–180s | rubric R7 (demo trực tiếp): có đường dẫn để lên sân mà không đụng code, và nói rõ độ trễ để không tưởng treo; không đổi logic hệ thống |
| 28/11 15:05 | `web/server.py`: sửa lỗi **POST treo vô hạn** khi model chậm — `subprocess.run(timeout=)` chỉ kill `run.py`, nhưng tiến trình cháu `codebase/app.py` vẫn giữ pipe stdout nên lệnh chờ đọc pipe không bao giờ kết thúc (2 lần smoke test treo ở 240s/660s). Đổi sang `Popen` + `_kill_tree()` (`taskkill /T` trên Windows, `killpg` trên POSIX) + dọn dấu nhắc `>` của app.py | demo R7 phải **không treo** khi mạng chậm: test hồi quy `TEMP/web_timeout_test.py` với `WEB_TIMEOUT=1` → server trả lỗi "model trả lời quá lâu" sau **1,3s** (trước khi sửa: treo). Logic hệ thống (`codebase/`) không đổi |
| 28/11/2026 12:34 | `cost/personas.yaml`: đồng bộ giá với model Gemini thực chạy; sinh `simulate-3` 50 phiên, seed 42, token API thật; cập nhật báo cáo chi phí, §8 và slide | Chỉ có API key Gemini; dùng tỷ lệ đạt `run-5` (cùng model), không thể dùng `run-2` là `glm-5.2` theo đúng điều kiện lượt 2 cùng model của rubric R6. Sai khác được ghi rõ tại `cost/cost-estimate.md` và §8; không sửa kết quả chạy cũ. |
| 28/11/2026 | Người thứ hai Nguyễn Thuỳ Dương chấm độc lập 5 output | `eval/second-grader-sheet.md`: 5/5 câu khớp, đạt ngưỡng R4 ≥4/5; kết quả cũng ghi trong `eval/README.md` |
| 28/11 15:11 | **Lượt 6** (`run-6@20261128-145155`, `eval/run-6.csv` + `traces/run-6.jsonl`): chạy lại **y hệt lượt 4** (cùng bộ 26 câu, cùng cấu hình sau khi sửa timeout/retry) để đo **độ lặp lại** — 26/26 câu, **0 lỗi kỹ thuật**, chấm đạt **26/26 (100%)**; **cùng kết quả xếp mức rủi ro và cùng kết quả chấm ở 26/26 câu** với lượt 4 (21 câu có mức → 21/21 cùng mức; 5 câu không có mức → 5/5 cùng không có) | đóng mục "độ lặp lại của lượt eval ở cùng cấu hình cuối" (mục 5 của `.opencode/sync-issues.md`, ghi ở `eval/report.md` §3c, `eval/README.md` §5): trước đó chỉ có 1 lượt ở cấu hình cuối nên chưa đo được; không sửa kết quả lượt cũ, lượt mới ghi thêm dòng |
| 28/11 16:40 | `eval/report.md` §4 + `eval/README.md` §5: ghi nhận kết quả **probe model thứ hai** — provider `https://api.vietapi.tech` chỉ phục vụ `glm-5.2`; probe `gemini-3.5-flash-lite` · `gemini-3.1-flash-lite` · `gemini-2.5-flash` · `claude-haiku-4-5` ở cả 2 định dạng (Anthropic + OpenAI) với cả 2 khoá → đều `HTTP 503 model_not_found` ("No available channel for model … under group daily_payg (distributor)") | công khai rõ phần **chưa làm được** (lặp eval ở model thứ hai) thay vì ghi chung chung; **không sửa kết quả lượt đã chạy**, **không đổi chuẩn §7**, **không ảnh hưởng R4** (độ lặp lại ở cùng cấu hình cuối đã đo 26/26) |
