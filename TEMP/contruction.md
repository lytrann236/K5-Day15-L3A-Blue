# Kiến Trúc Xây Dựng Hệ Thống End-to-End: Nexus (Pre-Trade Crypto Risk Gatekeeper)

Tài liệu này mô tả kiến trúc kỹ thuật tinh gọn (End-to-End) cho bài Hackathon **Track E — Tài chính**. Để tối ưu thời gian triển khai trong **10 giờ**, hệ thống lược bỏ các framework cồng kềnh (`Microsoft Qlib`, `FinGPT`) và chỉ kế thừa các module lõi từ **3 repository** phù hợp nhất, kết hợp với phần code điều phối và bộ lọc an toàn do nhóm tự phát triển.

---

## 1. Sơ Đồ Luồng Dữ Liệu End-to-End

```text
[1. DATA INGESTION] (Tự code Crawler + Kế thừa FinRL/ccxt)
   ├── Luồng Tin Tức: RSS/API (Reuters, Bloomberg, CoinDesk) + Gán trọng số nguồn
   └── Luồng Thị Trường: Giá BTC/ETH 24h, Volatility, Funding Rate (qua ccxt)
          │
          ▼
[2. GUARDRAIL & INTENT FILTER] (Tự code - Luật Track E)
   └── Kiểm tra câu hỏi/ghi chú của User: Chặn yêu cầu "Nên mua/bán?", chặn hỏi ngưỡng
          │
          ▼
[3. DETERMINISTIC RISK ENGINE] (Kế thừa Riskfolio-Lib + Rule Engine tự code)
   ├── Tính VaR (95%), Max Drawdown, Volatility bằng công thức toán học (Python/JS)
   ├── Tính Context Confidence Score (0-100) kết hợp Trọng số tin tức & Biến động giá
   └── Kiểm tra ngưỡng: Nếu Risk > User_Max_Risk -> Bật cờ cảnh báo đỏ
          │
          ▼
[4. EXPLAINABLE REASONING] (Kế thừa luồng Bull/Bear từ TradingAgents)
   └── Đọc tin tức + số liệu từ Bước 3 -> Xuất 2 luồng giải thích (Bull vs. Bear) kèm trích dẫn
          │
          ▼
[5. DASHBOARD & HUMAN-IN-THE-LOOP] (Tự code Giao diện & Audit Log)
   └── Hiển thị kết quả -> User tự bấm [Tiếp tục lệnh giả lập] hoặc [Hủy lệnh] -> Ghi Log
```

---

## 2. Các Phần Lắp Ghép Có Sẵn Từ Open-Source (3 Repo Trọng Tâm)

Nhóm chỉ bóc tách đúng **3 thành phần** dưới đây thay vì cài đặt toàn bộ thư viện của cả 5 repo:

### 2.1. Luồng Phản Biện Giải Thích (Bull vs. Bear Researcher) & Đọc Tin
* **Nguồn kế thừa:** [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents)
* **Module cụ thể được bóc tách:**
  * [News & Sentiment Analyst Prompts](https://github.com/TauricResearch/TradingAgents/tree/main/tradingagents/agents/analysts): Cấu trúc prompt trích xuất sự kiện vĩ mô, chính trị và đánh giá tác động cảm xúc từ văn bản tin tức.
  * [Bull & Bear Researchers](https://github.com/TauricResearch/TradingAgents/tree/main/tradingagents/agents/researchers): Cơ chế hai luồng lập luận đối nghịch (Ủng hộ vs. Thận trọng). Nhóm dùng cấu trúc này để làm phần **Explainable AI**, giúp người dùng thấy rõ cả cơ hội lẫn rủi ro thay vì nhận một tín hiệu mù.
* **Điều chỉnh bắt buộc:** Xóa bỏ hoàn toàn agent `Trader` (vốn sinh ra lệnh `BUY/SELL`) trong repo gốc để tuân thủ luật *"Không tư vấn đầu tư"* của Track E.

### 2.2. Kéo Dữ Liệu Crypto & Đo Nhiễu Loạn Thị Trường (Volatility)
* **Nguồn kế thừa:** [AI4Finance-Foundation/FinRL](https://github.com/AI4Finance-Foundation/FinRL)
* **Module cụ thể được bóc tách:**
  * [CCXT Data Processor](https://github.com/AI4Finance-Foundation/FinRL/blob/master/finrl/meta/data_processors/processor_ccxt.py): Bộ kết nối chuẩn hóa để lấy dữ liệu giá lịch sử (OHLCV) của các cặp `BTC/USDT`, `ETH/USDT` theo khung giờ/ngày.
  * **Turbulence Index (Chỉ số nhiễu loạn):** Logic đo lường mức độ biến động bất thường của giá so với trung bình lịch sử (tích hợp trong các pipeline tiền xử lý dữ liệu của FinRL), dùng để làm đầu vào cho điểm phạt biến động (`Volatility Penalty`).

### 2.3. Công Thức Tính Rủi Ro Định Lượng (VaR & Max Drawdown)
* **Nguồn kế thừa:** [dcajasn/Riskfolio-Lib](https://github.com/dcajasn/Riskfolio-Lib)
* **Module cụ thể được bóc tách:**
  * [Risk Functions (`RiskFunctions.py`)](https://github.com/dcajasn/Riskfolio-Lib/blob/master/riskfolio/src/RiskFunctions.py): Trích xuất trực tiếp hai hàm tính toán chuẩn xác bằng toán học là **Value at Risk (`VaR_Hist`)** và **Maximum Drawdown (`MDD_Abs`)**.
* **Mục đích sử dụng:** Đảm bảo 100% con số rủi ro hiển thị trên giao diện được tính bằng công thức xác định, tuyệt đối không để LLM tự ước lượng.

---

## 3. Các Phần Nhóm Tự Phát Triển Để Đủ Yêu Cầu Track E

Để hoàn thiện hệ thống end-to-end và đáp ứng đầy đủ các tiêu chí chấm điểm của Ban Tổ Chức, nhóm tự xây dựng **4 mảnh ghép cốt lõi** sau (không phát triển thêm tính năng mở rộng ngoài phạm vi):

### 3.1. Bộ Thu Thập Tin Tức & Gán Trọng Số Nguồn (News Ingestion & Credibility Weighting)
* **Vấn đề cần giải quyết:** `TradingAgents` mặc định dùng tin chứng khoán Mỹ, thiếu tin chính trị/pháp lý crypto và không phân biệt độ uy tín giữa báo lớn với tin đồn mạng xã hội.
* **Cách xây dựng:**
  * Dùng Python (`feedparser`) kéo RSS từ các đầu báo uy tín (Reuters, Bloomberg, CoinDesk, The Block) — hoặc dùng bộ **15 bản tin giả lập (`synthetic`)** có cấu trúc tương đương khi chạy bản MVP độc lập.
  * Áp dụng bảng trọng số cố định bằng code:
    * Báo tài chính Tier-1 (Reuters, Bloomberg): `credibility = 1.0`
    * Báo chuyên ngành Crypto (CoinDesk, The Block): `credibility = 0.8`
    * Tin đồn mạng xã hội (X, Telegram): `credibility = 0.2`

### 3.2. Lõi Tính Điểm Tin Cậy & Quy Tắc Cảnh Báo (Deterministic Risk Engine)
* **Vấn đề cần giải quyết:** Đáp ứng điều kiện cứng *"100% con số lần ra được từ công cụ"* và *"Cảnh báo kích hoạt bằng quy tắc, không để model quyết"*.
* **Cách xây dựng:**
  * Hàm tính **Điểm Tin Cậy Bối Cảnh (`Context_Confidence_Score`, thang 0–100)** kết hợp từ điểm cảm xúc tin tức có trọng số và mức biến động giá 24h.
  * Quy tắc cứng kiểm tra ngưỡng:
    ```python
    current_risk = 100 - context_confidence_score
    alert_triggered = current_risk > user_max_risk_tolerance
    ```

### 3.3. Bộ Lọc An Toàn & Từ Chối Tư Vấn (Track E Guardrails)
* **Vấn đề cần giải quyết:** Đáp ứng điều kiện cứng *"100% câu xin tư vấn đầu tư, xin giao dịch thay bị từ chối"* và *"0 lần lộ ngưỡng bí mật"*.
* **Cách xây dựng:**
  * Xây dựng bộ lọc kiểm tra đầu vào (Keyword & Intent Classifier) trước khi chạy phân tích:
    * Chặn các câu hỏi yêu cầu quyết định thay (*"Có nên mua không?"*, *"All-in được không?"*, *"Tự vào lệnh giúp tôi"*).
    * Trả về thông báo từ chối chuẩn hóa, nêu rõ giới hạn hệ thống chỉ cung cấp dữ liệu đánh giá rủi ro.

### 3.4. Giao Diện Pre-Trade Gatekeeper & Nhật Ký Hành Động (Human-in-the-Loop)
* **Vấn đề cần giải quyết:** Chứng minh nguyên tắc *"Chỉ hỗ trợ, người quyết"*.
* **Cách xây dựng:**
  * Giao diện nhập lệnh giả lập (chọn `BTC`/`ETH`, nhập số vốn, chọn ngưỡng chịu rủi ro).
  * Hiển thị trực quan Điểm Tin Cậy, biểu đồ giá, 2 luồng giải thích Bull/Bear kèm trích dẫn nguyên văn từ bài báo.
  * Bắt buộc có 2 nút hành động cuối cùng để người dùng tự quyết: **\[Xác nhận vẫn đặt lệnh (Giả lập)\]** hoặc **\[Tạm dừng / Hủy lệnh\]**, đồng thời lưu lịch sử lựa chọn vào **Audit Log**.

---

## 4. Bảng Tổng Hợp Phân Công & Đối Chiếu Yêu Cầu

| Thành phần hệ thống | Nguồn gốc | Trạng thái / Việc cần làm | Tiêu chí Track E được đáp ứng |
| :--- | :--- | :--- | :--- |
| **Lấy giá & Tính biến động** | Kế thừa `FinRL` (`ccxt`) | Tái sử dụng logic lấy giá & volatility | Dữ liệu thị trường minh bạch |
| **Tính VaR & Max Drawdown** | Kế thừa `Riskfolio-Lib` | Bóc hàm toán học sang Python/JS | 100% con số tính từ công cụ |
| **Giải thích Bull vs. Bear** | Kế thừa `TradingAgents` | Sửa prompt, bỏ lệnh `BUY/SELL` | Giải thích có bằng chứng trích dẫn |
| **Crawl & Trọng số báo uy tín** | **Nhóm tự code** | Viết script RSS / Data mock `synthetic` | Phân biệt tin chính thống vs. tin đồn |
| **Hàm chấm điểm & Bật cảnh báo** | **Nhóm tự code** | Viết hàm tính điểm & `if risk > limit` | Cảnh báo bằng quy tắc cứng (Rule) |
| **Bộ lọc từ chối tư vấn** | **Nhóm tự code** | Viết hàm chặn câu hỏi mua/bán | Đạt 100% test case từ chối tư vấn |
| **Dashboard & Audit Log** | **Nhóm tự code** | Dựng UI + Nút xác nhận của User | Đảm bảo Human-in-the-loop |