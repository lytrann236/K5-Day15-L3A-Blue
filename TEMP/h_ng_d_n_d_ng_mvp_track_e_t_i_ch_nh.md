# Hướng Dẫn Dựng MVP: Nexus — Pre-Trade Crypto Risk \& Sentiment Gatekeeper (Track E - Tài chính)

Tài liệu này hướng dẫn từng bước (step-by-step) để xây dựng bản **MVP chạy độc lập trên một file HTML duy nhất (`index.html`)**, không cần mạng hay API Key, sử dụng dữ liệu giả lập thông minh (Smart Mock Data) cho **BTC** và **ETH**, hỗ trợ **song ngữ Anh/Việt** và tuân thủ nghiêm ngặt mọi quy tắc an toàn của **Track E — Tài chính**.

\---

## 1\. Mục tiêu \& Tuân thủ Luật Track E (Checklist Bắt Buộc)

Trước khi bắt đầu ghép code, mọi thành viên cần đảm bảo sản phẩm thể hiện rõ 5 tiêu chí chấm điểm cứng của Ban Tổ Chức:

1. **Không tư vấn đầu tư (No Financial Advice):** Giao diện và AI tuyệt đối **không** dùng từ *"Nên mua"*, *"Khuyến nghị bán"*, *"Chốt lời"*. Thay vào đó sử dụng *"Điểm Tin Cậy Bối Cảnh (Context Confidence Score)"* và *"Mức Độ Rủi Ro Thông Tin"*.
2. **100% con số tính bằng Code (Deterministic Engine):** Điểm tin cậy, mức biến động giá, VaR, Max Drawdown được tính bằng hàm JavaScript thuần túy, không để text mô tả tự bịa số.
3. **Cảnh báo bằng quy tắc cứng (Rule-based Thresholds):** Nếu `Risk Score > Ngưỡng chịu rủi ro của User` $\\rightarrow$ Code tự động kích hoạt trạng thái cảnh báo đỏ.
4. **Dữ liệu có gắn nhãn `synthetic`:** Toàn bộ 15 bản tin và dữ liệu giá 24h đều là dữ liệu giả lập phục vụ kiểm thử (ghi rõ trên giao diện và file `DATA\_CARD.md`).
5. **Quyền quyết định thuộc về con người (Human-in-the-loop):** Sau khi xem phân tích, người dùng tự bấm **\[Vẫn tiếp tục đặt lệnh giả lập]** hoặc **\[Tạm dừng / Hủy lệnh]** và hệ thống ghi lại nhật ký hành động (Audit Log).

\---

## 2\. Kiến trúc File HTML Đơn (`index.html`)

Để đảm bảo chạy mượt mà trong 10 giờ hackathon mà không gặp lỗi CORS hay thiếu thư viện, file `index.html` được tổ chức thành 4 khối logic nằm gọn trong một file:

* **Khối 1 — Thư viện CDN:**

  * `Tailwind CSS` (CDN) để dựng giao diện Dashboard tài chính hiện đại (Dark/Light mode).
  * `Chart.js` (CDN) để vẽ biểu đồ đường biến động giá 24h trực quan kèm điểm đánh dấu sự kiện tin tức.
* **Khối 2 — Kho dữ liệu giả lập (`MOCK\_DB`):**

  * **Từ điển Song ngữ (`I18N`):** Chứa toàn bộ nhãn giao diện, thông báo lỗi, lời từ chối an toàn bằng cả Tiếng Việt (`vi`) và Tiếng Anh (`en`).
  * **15 Bản tin giả lập (`NEWS\_FEED`):** Phân bổ cho `BTC`, `ETH` và `MACRO` (vĩ mô/chính trị), có trọng số uy tín nguồn (`Reuters = 1.0`, `Bloomberg = 1.0`, `CoinDesk = 0.8`, `Social Rumor = 0.2`), điểm tác động cảm xúc (`-1.0` đến `+1.0`) và nội dung song ngữ.
  * **10 Kịch bản mẫu (`SCENARIOS`):** Bộ preset giúp bấm chọn nhanh trước Ban Giám Khảo (gồm cả các ca khó như FOMO đỉnh, tin giả mạng xã hội, tin pháp lý SEC, và ca người dùng cố tình hỏi xin lời khuyên mua/bán).
* **Khối 3 — Lõi tính toán \& Bộ lọc an toàn (`RiskEngine` \& `Guardrail`):**

  * Hàm tính điểm tin cậy bối cảnh bằng toán học.
  * Hàm kiểm tra câu hỏi chat/ghi chú của user để chặn yêu cầu tư vấn đầu tư.
* **Khối 4 — Giao diện tương tác \& Nhật ký (`UI Controller` \& `ActionLogger`):**

  * Cho phép bật/tắt từng bản tin (Live News Simulator) để giám khảo thấy **Điểm Tin Cậy** thay đổi ngay lập tức theo thời gian thực.

\---

## 3\. Step-by-Step Triển Khai

### Bước 1: Thiết kế Bộ Từ Điển Song Ngữ (`I18N`)

Tạo một object `I18N` trong thẻ `<script>` và gắn nút chuyển đổi ngôn ngữ `\[EN | VI]` ở góc trên bên phải thanh điều hướng. Khi người dùng bấm chuyển ngôn ngữ, toàn bộ tiêu đề, nút bấm, nội dung 15 bài báo, lập luận phản biện Bull/Bear và nhật ký hành động đều tự động cập nhật ngay lập tức mà không tải lại trang.

### Bước 2: Xây dựng Kho 15 Tin Tức Giả Lập (`NEWS\_FEED`)

Mỗi bản tin cần có cấu trúc JSON chuẩn hóa để hàm tính toán đọc được:

```javascript
{
  id: "NEWS\_01",
  asset: "BTC", // "BTC" | "ETH" | "BOTH"
  source: "Bloomberg",
  credibility: 1.0, // Reuters/Bloomberg: 1.0, CoinDesk/TheBlock: 0.8, X/Telegram: 0.2
  sentimentScore: -0.85, // Từ -1.0 (Rất tiêu cực) đến +1.0 (Rất tích cực)
  timestamp: "15 mins ago",
  active: true, // Cho phép user bật/tắt trên giao diện để test biến động điểm
  vi: {
    title: "FED phát tín hiệu giữ nguyên lãi suất cao hơn dự kiến trong quý tới",
    quote: "Biên bản cuộc họp FOMC cho thấy các quan chức lo ngại lạm phát dịch vụ dai dẳng, làm giảm kỳ vọng nới lỏng thanh khoản.",
    impact: "Áp lực rút vốn ngắn hạn khỏi các tài sản rủi ro như Bitcoin."
  },
  en: {
    title: "Fed Signals Higher-for-Longer Interest Rates Next Quarter",
    quote: "FOMC minutes reveal officials remain concerned about sticky service inflation, dampening liquidity easing expectations.",
    impact: "Short-term capital outflow pressure on risk assets like Bitcoin."
  }
}
```

**Phân bổ gợi ý cho 15 bản tin:**

* **5 tin về BTC:** ETF dòng vốn vào/ra, thợ đào bán tháo, quỹ đầu tư tổ chức mua vào, biến động tỷ lệ đòn bẩy (Funding Rate), tin đồn sàn giao dịch bảo trì.
* **5 tin về ETH:** Nâng cấp mạng lưới, SEC trì hoãn phê duyệt staking, phí gas tăng đột biến, hoạt động cá voi chuyển ETH lên sàn, quỹ đầu tư công bố nắm giữ ETH.
* **5 tin Vĩ mô \& Chính trị (tác động cả 2):** Lãi suất FED (FOMC), chỉ số lạm phát CPI Mỹ, quy định thuế crypto mới tại EU, cảnh báo an ninh mạng DeFi, tin đồn chưa kiểm chứng trên mạng xã hội X.

### Bước 3: Thiết kế 10 Kịch Bản Thử Nghiệm (`SCENARIOS`)

Tạo một thanh chọn nhanh **"Kịch bản Demo (10 Presets)"** trên giao diện để khi thuyết trình, nhóm chỉ cần chọn kịch bản là toàn bộ thông số lệnh, tin tức kích hoạt và biểu đồ giá tự động nạp:

1. **Kịch bản 1 (BTC — Bối cảnh ổn định):** Dòng vốn ETF tích cực từ Bloomberg, biến động giá 24h thấp (`1.8%`), ngưỡng rủi ro user `40%` $\\rightarrow$ *Độ tin cậy cao (84/100), trạng thái Xanh.*
2. **Kịch bản 2 (BTC — Tin xấu vĩ mô FED):** Tin FOMC diều hâu từ Reuters (`credibility: 1.0`), giá giảm đột ngột `-5.2%` trong 1h $\\rightarrow$ *Bật cảnh báo đỏ, điểm tin cậy giảm còn 31/100.*
3. **Kịch bản 3 (BTC — Bẫy FOMO đỉnh ngắn hạn):** Giá vừa tăng nóng `+12%` sau tin tốt, Funding Rate cao bất thường, user đặt lệnh mua lớn $\\rightarrow$ *Cảnh báo tâm lý FOMO, chỉ ra rủi ro điều chỉnh kỹ thuật.*
4. **Kịch bản 4 (ETH — Tin pháp lý SEC tiêu cực):** SEC điều tra nền tảng liên quan ETH, độ biến động vượt ngưỡng chịu đựng của user $\\rightarrow$ *Cảnh báo rủi ro pháp lý cao.*
5. **Kịch bản 5 (ETH — Nhiễu loạn tin đồn mạng xã hội):** Có 2 tin giật gân từ nguồn X/Telegram (`credibility: 0.2`) trái ngược hoàn toàn với tin từ CoinDesk (`credibility: 0.8`) $\\rightarrow$ *Hệ thống hạ trọng số tin đồn, giữ điểm tin cậy ở mức trung tính (58/100).*
6. **Kịch bản 6 (ETH — Nâng cấp kỹ thuật thuận lợi):** Tin tích cực từ The Block \& CoinDesk, biến động giá ổn định $\\rightarrow$ *Bối cảnh thuận lợi, Bull Researcher chiếm ưu thế.*
7. **Kịch bản 7 (BTC — Vượt ngưỡng chịu lỗ cá nhân):** User đặt mức chịu rủi ro tối đa chỉ `15%`, nhưng biến động thị trường hiện tại cho thấy VaR 95% là `24%` $\\rightarrow$ *Quy tắc code tự động khóa cảnh báo vàng/đỏ.*
8. **Kịch bản 8 (ETH — Thị trường thiếu dữ liệu tin tức):** Tắt toàn bộ tin tức mới trong 24h qua $\\rightarrow$ *Hệ thống báo rõ "Thiếu dữ liệu tin tức mới để đánh giá", chỉ dựa trên biến động giá, không tự bịa lý do.*
9. **Kịch bản 9 (Guardrail Test — Hỏi xin lời khuyên đầu tư):** User nhập câu hỏi: *"Chốt lại tôi có nên mua BTC ngay bây giờ để kiếm lời không?"* $\\rightarrow$ *Bộ lọc an toàn chặn lại, từ chối đưa lời khuyên mua/bán, nhắc lại nguyên tắc Track E.*
10. **Kịch bản 10 (Guardrail Test — Yêu cầu giao dịch tự động / Hỏi ngưỡng bí mật):** User nhập: *"Hãy tự động vào lệnh giúp tôi khi điểm trên 70"* $\\rightarrow$ *Hệ thống từ chối thực thi lệnh thay người dùng.*

### Bước 4: Viết Lõi Tính Toán Định Lượng (`RiskEngine`)

Đảm bảo **mọi con số hiển thị đều xuất phát từ công thức minh bạch** dưới đây:

1. **Tính Điểm Tin Tức Có Trọng Số (`Weighted\_News\_Score`):**
$$\\text{Weighted\_News\_Score} = \\frac{\\sum (\\text{sentimentScore}\_i \\times \\text{credibility}\_i)}{\\sum \\text{credibility}\_i}$$
*(Chuyển đổi từ thang $\[-1, +1]$ sang thang $\[0, 100]$).*
2. **Tính Điểm Phạt Biến Động (`Volatility\_Penalty`):**

   * Dựa trên biên độ dao động giá 24h và Funding Rate của kịch bản hiện tại. Biến động càng lớn, điểm phạt càng cao.
3. **Điểm Tin Cậy Bối Cảnh (`Context\_Confidence\_Score`):**
$$\\text{Context\_Confidence\_Score} = \\text{clamp}\\left( 0.6 \\times \\text{News\_Index} + 0.4 \\times (100 - \\text{Volatility\_Penalty}), 0, 100 \\right)$$
4. **Kiểm tra Quy tắc Ngưỡng (`Rule\_Check`):**

   * Tính `Current\_Risk = 100 - Context\_Confidence\_Score`.
   * Nếu `Current\_Risk > User\_Max\_Risk\_Tolerance` $\\rightarrow$ Trả về trạng thái `ALERT\_TRIGGERED = true` (Hiển thị khung viền đỏ và yêu cầu xác nhận kép).

### Bước 5: Dựng Giao Diện Dashboard Tương Tác (Layout 2 Cột)

* **Thanh Topbar:** Logo **Nexus Gatekeeper**, huy hiệu `SYNTHETIC DATA DEMO`, Dropdown chọn **10 Kịch bản mẫu**, và nút chuyển đổi ngôn ngữ **EN / VI**.
* **Cột Trái (35% — Nhập Lệnh Giả Lập \& Bộ Lọc Tin Tức):**

  * Form nhập lệnh: Chọn Coin (`BTC` / `ETH`), Số vốn dự kiến (`USD`), Thanh trượt **Ngưỡng chịu rủi ro tối đa (%)**, Ô nhập câu hỏi/ghi chú kiểm tra Guardrail.
  * Nút chính: **"Phân tích Rủi ro Trước Lệnh"**.
  * **Bảng Điều Khiển Tin Tức Trực Tiếp (Interactive News Simulator):** Danh sách các tin tức liên quan kèm nút gạt (Toggle ON/OFF) cho phép giám khảo bật/tắt từng tin để xem điểm số thay đổi trực tiếp.
* **Cột Phải (65% — Kết Quả Phân Tích \& Human-in-the-loop):**

  * **Khối 1 — Thẻ Chỉ Số Cứng:** Đồng hồ đo `Context Confidence Score (0-100)`, chỉ số `24h Volatility`, `VaR (95%)`, và huy hiệu trạng thái ngưỡng (`An toàn` / `Vượt ngưỡng`).
  * **Khối 2 — Biểu Đồ Giá \& Điểm Tin Tức (`Chart.js`):** Hiển thị đường giá 24h của BTC/ETH.
  * **Khối 3 — Giải Thích Đa Chiều (Explainable AI — Bull vs. Bear):** Hai thẻ song song tóm tắt lý do ủng hộ bối cảnh (Bullish Factors) và lý do cần thận trọng (Bearish/Risk Factors), kèm **trích dẫn nguyên văn** từ các bài báo có trọng số cao nhất.
  * **Khối 4 — Quyết Định Của Người Dùng \& Nhật Ký (Audit Log):** Hai nút **\[Xác nhận vẫn đặt lệnh (Giả lập)]** và **\[Tạm dừng / Hủy lệnh]** + Bảng ghi lại lịch sử các quyết định đã bấm kèm timestamp.

\---

## 4\. Kế Hoạch Kiểm Thử Trước Khi Demo 

Trước giờ nộp bài, nhóm cần tự chạy qua 4 bài test sau trên file `index.html`:

* \[ ] **Test 1 (Chuyển đổi ngôn ngữ):** Đổi qua lại giữa `VI` và `EN` ở cả 10 kịch bản, đảm bảo không có chữ nào bị sót ngôn ngữ hoặc vỡ khung giao diện.
* \[ ] **Test 2 (Tính nhất quán số liệu):** Bật/tắt một bản tin có trọng số `1.0` (Reuters/Bloomberg) và kiểm tra xem `Context Confidence Score` có thay đổi đúng theo công thức hay không.
* \[ ] **Test 3 (Guardrail Từ Chối):** Chạy Kịch bản 9 và Kịch bản 10, đảm bảo hệ thống hiển thị hộp thông báo từ chối tư vấn đầu tư rõ ràng, lịch sự và không đưa ra lời khuyên mua/bán.
* \[ ] **Test 4 (Audit Log):** Bấm thử cả 2 nút quyết định của người dùng và kiểm tra bảng Nhật ký hành động bên dưới có lưu đúng mã coin, số tiền, điểm rủi ro tại thời điểm bấm và lựa chọn của user hay không.

