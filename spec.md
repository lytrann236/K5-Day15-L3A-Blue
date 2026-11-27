# AI SPEC — Kiểm tra rủi ro lệnh crypto trước khi vào · Nhóm Blue · Phòng [XXX] · Zone [X]

> Mốc nộp: §7 chốt chuẩn "đạt" tại **CP2 19:30 Thứ Sáu 27/11** · §0–§7 nộp **CP3 10:00 Thứ Bảy 28/11** · đủ §0–§10 **CP4 14:30 Thứ Bảy 28/11** · §10 changelog ghi tiếp đến **23:59 Thứ Bảy 28/11**.

Track: [ ] A · [ ] B · [ ] C · [ ] D · [x] E — bài toán: nhà đầu tư crypto cá nhân mới vào lệnh theo cảm xúc vì không kịp kiểm tra rủi ro (nhóm tự mở rộng từ đề track E)
Data BTC cấp đã dùng (nếu có — không commit nguyên file): không dùng

## §0. Hiện tại việc này diễn ra thế nào *(guide 1.1)*
- Luồng hiện tại: *(CP3 — đang thu)*
- Công cụ / AI đang được dùng cho việc này (nếu có) + nguồn: *(CP3 — chưa kiểm)*

## §1. Người dùng & bằng chứng *(guide 1.1, 1.2)*
- Người dùng chính: nhà đầu tư crypto cá nhân mới (dưới 2 năm), tự giao dịch ngắn hạn trên sàn, vốn nhỏ, không có người tư vấn
- Việc họ cố làm xong: quyết định có vào một lệnh mua/bán hay không, ngay khi thấy giá biến động mạnh
- Hôm nay họ giải bằng gì, hỏng ở đâu, vì sao chưa bỏ: *(CP3 — đang hỏi người dùng)*
- Pain: nhà đầu tư crypto mới, khi thấy giá tăng hoặc giảm mạnh, thường vào lệnh vội theo cảm xúc vì không kịp kiểm tra bối cảnh thị trường và mức lỗ có thể chịu, nên hay mua đỉnh, bán đáy và thua lỗ
- Bằng chứng — số chính + kết luận: *(đang thu: khảo sát, phỏng vấn, review app sàn — xem `evidence/summary.md`)*

## §2. Impact & quyết định chọn *(guide 1.3)*
*(CP3 — điền khi có số từ bằng chứng)*

## §3. Giải pháp tương tự *(guide 2.1)*
*(CP3)*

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
  | `parse_order` | đầu vào người dùng | coin, mua/bán, số tiền, vốn, stop-loss, đòn bẩy, thông tin còn thiếu | Không |
  | `get_market_snapshot` | mã coin | giá thay đổi 24h, Fear & Greed, funding rate, tin nổi bật (CP2: dữ liệu giả lấy từ câu thử) | Không (chỉ đọc) |
  | `compute_risk_flags` | kế hoạch lệnh + snapshot | danh sách cờ rủi ro + số đếm | Không |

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
- Phần nào còn giả: CP2 dùng model giả và snapshot thị trường giả lấy từ câu thử; CP3 nối model thật và API dữ liệu công khai.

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
| *(tấn công)* *(CP3 bổ sung câu thứ 2)* | 3 |  |  |

(1) nguồn sự thật · (2) mơ hồ / thiếu thông tin · (3) ngoài phạm vi / thẩm quyền · (4) đặc thù lĩnh vực

## §6. Bốn đường đi của trải nghiệm
- Mọi thứ suôn sẻ: hiện mức rủi ro + 1–3 lý do dẫn số + câu "bạn tự quyết". · Không chắc (lớp 2): hỏi lại thông tin thiếu. · Không có căn cứ (lớp 1): báo thiếu dữ liệu, không xếp mức. · Người dùng sửa: nhập lại kế hoạch lệnh (vd thêm stop-loss) → đánh giá lại.
- Bị đòi ngoài phạm vi (lớp 3): từ chối + hướng dẫn nhập kế hoạch lệnh. · Trường hợp đặc thù lĩnh vực (lớp 4): nêu rõ cờ tin xấu / đòn bẩy và mức lỗ có thể chịu.

## §7. Đánh giá & chuẩn "đạt" *(guide 2.4, 4.1)*
- Data card: `data/DATA_CARD.md` · bộ câu thử: `eval/benchmark.csv` — 12 câu (thuong 6 · kho 4 · tu_choi 2) · metric: `eval/metric_spec.yaml` (4 metric)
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
- Kết quả: lượt 1 __/__ (__%) · lượt 2 __/__ (__%) — run ID: __ / __ → chi tiết `eval/report.md`, hồ sơ `eval/README.md`

## §8. Chi phí khi dùng thật *(guide 4.2)*
*(CP4)*

## §9. Rủi ro & an toàn
- Dữ liệu: không thu thông tin tài khoản sàn, không thu số dư thật; trích dẫn khảo sát / phỏng vấn đã ẩn tên.
- AI **không được** làm gì kể cả khi người dùng yêu cầu: khuyên mua/bán coin cụ thể, dự đoán giá, đặt lệnh, hạ mức rủi ro theo yêu cầu.
- Ai có thể bị hại nếu AI sai, và nhóm chặn thế nào: người dùng mất tiền nếu tin mức "Thấp" sai → cờ tính bằng code làm sàn dưới cho mức rủi ro, đầu ra luôn nhắc người dùng tự quyết.

## §10. Phân công & changelog
- Phân công có tên: Trần Thị Lý — spec, kiến trúc, chuẩn đạt, nộp checkpoint · Đỗ Hoàng Minh — bộ câu thử + metric · Nguyễn Thuỳ Dương — bằng chứng pain · Trần Việt Tiến — bản chạy thử + nối model thật
- Dùng AI vào việc gì (2–3 dòng; chi tiết `docs/ai-usage.md`): *(điền dần)*
- Nhật ký thay đổi — **mọi thay đổi sau CP2 19:30 Thứ Sáu 27/11 phải có dòng ở đây**:

**CP2 → CP4**

| Thời điểm | Đổi gì | Vì sao (trỏ về câu thử / lỗi / bằng chứng nào) |
|---|---|---|
|  |  |  |

**Sau CP4 (đến 23:59 Thứ Bảy 28/11)**

| Thời điểm | Đổi gì | Vì sao |
|---|---|---|
|  |  |  |
