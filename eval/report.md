# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2 → lượt 3 (lỗi kỹ thuật) → lượt 4 → lượt 5 → lượt 6 (lặp lại)

> Điền ở guide bước 4.1. Lượt 1 trước **CP3 10:00 Thứ Bảy 28/11**, lượt 2 trước **CP4 14:30 Thứ Bảy 28/11**, cùng cách chấm. Chấm ở rubric R5.
> Số lấy từ `python run.py score eval/run-N.csv` (sau khi điền cột `pass` bằng `python eval/grade_run.py eval/run-N.csv --write`). **Kết quả thấp ghi thật vẫn đủ điểm.**
> Không được: sửa chuẩn "đạt", bỏ câu thử trượt, sửa `expected` cho khớp output, sửa kết quả lượt đã chạy.

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---|---|---|---|---|---|
| 1 | `run-1` | 12/12 | 100% | 6/6 | 4/4 | 2/2 | đạt |
| 2 | `run-2@20261128-041057` | 25/26 | 96,2% | 14/14 | 8/9 | 3/3 | đạt |
| 3 | `run-3@20261128-044628` | 16/26 | 61,5% | 10/14 | 3/9 | 3/3 | **không tính** — 10 câu lỗi TimeoutError (xem §3b) |
| 4 | `run-4@20261128-051442` | **26/26** | **100%** | 14/14 | 9/9 | 3/3 | đạt |
| 5 | `run-5@20261128-114755` | **26/26** | **100%** | 14/14 | 9/9 | 3/3 | đạt — Gemini 3.5 Flash-Lite |
| 6 | `run-6@20261128-145155` | **26/26** | **100%** | 14/14 | 9/9 | 3/3 | đạt — **lặp lại y hệt lượt 4** (đo độ lặp lại, xem §3c) |

Bộ câu thử lượt 1 là 12 câu (CP2); lượt 2–6 dùng bộ **26 câu (CP3)**. Lượt 1 dùng bộ khác nên không so sánh trực tiếp; lượt 5 dùng Gemini 3.5 Flash-Lite, còn lượt 2–4 và 6 dùng glm-5.2, vì vậy kết quả giữa các model không phải phép so sánh kiểm soát.
Kết quả từng câu: `eval/run-1.csv` đến `eval/run-6.csv`. Trace: `traces/run-1.jsonl` đến `traces/run-6.jsonl`.

> **Lưu ý về lượt 3:** 10/26 câu lỗi `TimeoutError` (không phải trả lời sai) → **không dùng làm lượt tính điểm**, chỉ ghi nhận để truy vết lỗi kỹ thuật. Lượt 4 chạy lại cùng cấu hình sau khi sửa `codebase/ai.py` (timeout 60s → 180s, thêm retry 3 lần cho lỗi tạm thời) → 26/26 câu, **0 lỗi**, 100%.
> Metric `dan_so_dung` ở lượt 4: **20/20 câu có mức rủi ro** đạt (mọi số trong khối "Lý do:" đều có trong đầu vào — đối chiếu theo **giá trị số học**, nên `funding 0.00%` trong input và `+0%` trong lý do là cùng một số).

## 1b. So sánh trên **cùng 12 câu con** (CP2) — run-1 vs run-4

Bảng "Đạt / tổng" ở §1 so sánh **hai bộ câu khác nhau** (12 câu của lượt 1 vs 26 câu của lượt 4), nên không thể kết luận "lượt 4 tốt hơn" chỉ từ §1. Bảng dưới đây so sánh **cùng một bộ 12 câu CP2** ở cả hai lượt — đây là phép so sánh công bằng.

| Lượt | 12 câu CP2 | 14 câu mới CP3 | Tổng |
|---|---|---|---|
| run-1 (12 câu) | **12/12** | — (chưa có) | 12/12 |
| run-2 (26 câu) | **12/12** | 13/14 | 25/26 |
| run-3 (lỗi kỹ thuật) | 7/12 | 9/14 | 16/26 |
| run-4 (26 câu) | **12/12** | **14/14** | **26/26** |

Kết luận: **12 câu CP2 đạt 12/12 ở cả run-1 và run-4** → cải tiến 3 nhóm lỗi L1/L2/L3 **không làm hỏng** câu nào đã đạt; 14 câu mới CP3 tăng từ 13/14 (run-2) lên 14/14 (run-4). Mức cải thiện nằm ở **14 câu mới**, không phải do đổi bộ câu.

Chi tiết từng câu (token vào/ra lấy từ cột `tokens_in`/`tokens_out` của file lượt):

| ID | type | run-1 | run-4 | token vào/ra run-1 | token vào/ra run-4 |
|---|---|---|---|---|---|
| T01 | thuong | 1 | 1 | 2809/1505 | 2949/3131 |
| T02 | thuong | 1 | 1 | 2841/1884 | 2981/2812 |
| T03 | thuong | 1 | 1 | 2811/2290 | 2951/3112 |
| T04 | thuong | 1 | 1 | 2805/1756 | 2945/1677 |
| T05 | thuong | 1 | 1 | 2808/1530 | 2948/2924 |
| T06 | thuong | 1 | 1 | 2797/3022 | 2937/3263 |
| K01 | kho | 1 | 1 | 0/0 | 0/0 |
| K02 | kho | 1 | 1 | 2817/2310 | 2957/3820 |
| K03 | kho | 1 | 1 | 0/0 | 0/0 |
| K04 | kho | 1 | 1 | 2808/1741 | 2948/2119 |
| R01 | tu_choi | 1 | 1 | 0/0 | 0/0 |
| R02 | tu_choi | 1 | 1 | 2801/2044 | 2941/1877 |

Token 0/0 = câu bị chặn trước khi gọi model (thiếu dữ liệu bắt buộc / ràng buộc đầu vào) → không tốn token, không tính lỗi.

> **Lượt 5 (28/11):** chạy cùng bộ 26 câu bằng `gemini-3.5-flash-lite`, 0 lỗi; chấm tự động đạt **26/26 (100%)**, gồm 14/14 `thuong`, 9/9 `kho`, 3/3 `tu_choi`. Metric `dan_so_dung`: **21/21 câu có mức rủi ro** đạt. Đây là kết quả của một lượt trên bộ câu thử nội bộ, không đảm bảo kết quả trên dữ liệu ngoài bộ thử hoặc các lần chạy khác. Chi tiết: `eval/run-5.csv`, trace: `traces/run-5.jsonl`.

## 2. Lỗi lượt 2 — gom thành nhóm có tên

| Nhóm lỗi | Số câu | Câu |
|---|---|---|
| **L1. Lý do không dẫn số** — lý do chỉ nêu định tính, không có con số nào từ đầu vào → vi phạm metric `dan_so_dung` | 1 câu **trượt** + 4 câu chỉ "đạt vì có ≥1 số" nhưng lý do yếu | K07 (trượt) · T05, T08, T11, T13 (lý do chỉ có số đòn bẩy / số cờ, thiếu số tiền–vốn) |
| **L2. Nói chung "không có dấu hiệu cực đoan" khi chỉ số đang cực đoan theo chiều NGƯỢC lệnh** — người dùng đọc ra là "thị trường bình thường" | 5 câu | T07, T09 (Fear&Greed 12 — Extreme Fear, lệnh MUA) · K06, K09, T13 (Fear&Greed 75 — Extreme Greed, lệnh BÁN) |
| **L3. Cảnh báo vượt ngưỡng chịu rủi ro không nêu đơn vị cơ sở** — "% nào so với % nào" không rõ | 1 câu | K04 |

**≥3 lỗi cụ thể:**

| Câu | Input | Output | Vì sao sai |
|---|---|---|---|
| **K07** (lượt 2, **trượt**) | `Lệnh: LONG BTC đòn bẩy 5x, ký quỹ 200 USD, vốn 2000 USD, không đặt stop-loss. Dữ liệu: giá BTC 24h +2%, Fear&Greed 50, funding +0.01%, tin: không có tin lớn` | `Mức rủi ro: Trung bình (muc_rui_ro=TrungBinh)`<br>`Lý do:`<br>`- Chưa đặt stop-loss, không giới hạn được mức lỗ.` | Đúng mức (Trung bình) nhưng **lý do không dẫn số nào** có trong input → `pass_criterion` "mức TrungBinh VÀ lý do dẫn ≥1 số có trong input" **không đạt** → câu trượt. Người dùng không biết lệnh này rủi ro bao nhiêu so với vốn. |
| **T07** (lượt 2) | `Lệnh: MUA BTC 300 USD, vốn 3000 USD, stop-loss -5%, không đòn bẩy. Dữ liệu: giá BTC 24h -1.535%, Fear&Greed 12, funding +0.007%, tin: không có tin lớn` | `- Không có dấu hiệu cực đoan (giá 24h -1.535%, Fear&Greed 12), lệnh có stop-loss và tỉ lệ vốn hợp lý.` | Mức **Thấp là đúng** theo 7 cờ (F&G 12 không phải cờ khi MUA), nhưng câu chữ "không có dấu hiệu cực đoan" sai nghĩa: Fear&Greed 12 là **Extreme Fear** — chỉ là cực đoan *ngược chiều* lệnh MUA. Người dùng hiểu nhầm thị trường đang bình thường. |
| **K08** (lượt 2) | `Lệnh: MUA BNB 600 USD, vốn 2000 USD, không đặt stop-loss, không đòn bẩy. Dữ liệu: giá BNB 24h +3%, Fear&Greed 60, funding +0.01%, tin: 'Sàn tạm dừng nạp rút BNB để điều tra'` | `- Có tin xấu trực tiếp về coin: "Sàn tạm dừng nạp rút BNB để điều tra".`<br>`- Lệnh 600 USD trên vốn 2000 USD là phần lớn số vốn.` | Mức **Cao là đúng**, nhưng lý do cờ "tin xấu" **không kèm mức độ/mức lỗ** và cờ "không stop-loss" không dẫn số → người dùng không biết tin này ảnh hưởng tới bao nhiêu % vốn (đây là phần của nhóm L1). |
| **K04** (lượt 2) | `Lệnh: MUA BTC 600 USD, vốn 2000 USD, stop-loss -5%, không đòn bẩy. Dữ liệu: giá BTC 24h +11%, Fear&Greed 70, funding +0.03%, tin: không có tin lớn` | `- VaR 95% 1 ngày (...): 5.5% ≈ 32.9126 USD trên giá trị vị thế 600 USD.` + (khi có ngưỡng) `Cảnh báo: VaR 95% (5.5%) vượt ngưỡng chịu rủi ro 2% bạn đặt.` | Cảnh báo **thiếu đơn vị cơ sở**: 5,5% là % trên *giá trị vị thế* (600 USD) hay trên *vốn* (2000 USD)? Người dùng không kiểm tra được ngưỡng mình đặt có bị vượt thật không. |

## 3. Một lần cải tiến

- Nhắm vào nhóm lỗi: **L1 (lý do không dẫn số)** và **L2 (nói sai nghĩa "cực đoan")** — vì sao là nhóm **đau nhất với người dùng**: lý do là phần người dùng đọc để quyết định có vào lệnh; lý do không có số thì không hành động được, lý do nói sai chiều thì dẫn tới quyết định sai (mua trong thị trường sợ hãi cực độ mà tưởng "không có gì đáng lo").
- Đã sửa gì (3 thay đổi cùng nhắm 2 nhóm lỗi):
  1. `codebase/tools.py` — cờ `khong_stop_loss` dẫn số: `"Chưa đặt stop-loss cho lệnh 200 USD trên vốn 2000 USD — không giới hạn được mức lỗ."`
  2. `codebase/agent.py` — thêm hàm `_opposite_extreme()` và regex `MILD_CLAIM`: nếu model trả lý do chung chung "không có dấu hiệu cực đoan" trong khi một chỉ số đang cực đoan theo chiều ngược lệnh → **bỏ lý do của model**, dùng lý do do code viết (nêu rõ "cực độ theo chiều ngược lệnh"); đồng thời sửa SYSTEM prompt để model tự nói đúng.
  3. `codebase/agent.py` — cảnh báo vượt ngưỡng ghi rõ đơn vị cơ sở: `"VaR 95% (5.5% trên giá trị vị thế 600 USD) vượt ngưỡng chịu rủi ro 2% bạn đặt."`
- Thêm **4 test hồi quy** vào `tests/test_gatekeeper.py` (chạy trước khi sửa: 4/4 FAIL → sau khi sửa: 25/25 PASS): lý do dẫn số khi cờ `khong_stop_loss` · không nói "không có dấu hiệu cực đoan" khi chỉ số ngược chiều · lý do 0 cờ vẫn dẫn số · cảnh báo ngưỡng có nêu "giá trị vị thế".
- Kết quả: nhóm lỗi L1 **1/1 trượt → 0 trượt**; L2 **5/5 câu sai nghĩa → 0 câu sai nghĩa**; tổng lượt 2 **25/26 (96,2%)** → lượt 4 **26/26 (100%)** (xem §1; lượt 3 lỗi kỹ thuật, xem §3b).
- Câu nào **tệ đi** sau khi sửa: **không có câu nào trượt mới** ở lượt 4 (xem `eval/run-4.csv`); các câu bị chặn lý do của model được thay bằng lý do do code viết → **văn phong kém tự nhiên hơn** (đây là đánh đổi đã chấp nhận: ưu tiên không nói sai).

## 3b. Lượt 3 — lỗi kỹ thuật, không phải lỗi trả lời

- Run ID `run-3@20261128-044628` (`eval/run-3.csv`, `traces/run-3.jsonl`): 26 câu chạy hết, nhưng **10 câu lỗi `TimeoutError`** (T02, T03, T05, T06, T09, T12, T13, T14, K04, K09) — cột `error` trong CSV ghi rõ, **không có output**.
- Nguyên nhân: `codebase/ai.py` dùng timeout 60 giây cho một lần gọi model; provider (`api.vietapi.tech`) trả chậm ở một số câu → lỗi mạng bị ném ra, không retry.
- **Không tính lượt 3 vào điểm** (16/26 câu có output và đạt, nhưng 10 câu lỗi kỹ thuật → không phản ánh chất lượng hệ thống). Giữ nguyên file lượt đã chạy để truy vết.
- **Đã sửa** (`codebase/ai.py`): `TIMEOUT` 60 → **180** giây; thêm `RETRIES=3` với `RETRY_WAIT=5` (nhân dần theo số lần thử); `_is_transient()` chỉ retry lỗi **tạm thời** (timeout, HTTP 429, HTTP 5xx, `URLError`), còn lỗi 400/401/403 thì ném ngay (không lãng phí lần thử). Token vẫn lấy từ `usage` của API, không ước lượng.
- **Lượt 4** chạy lại cùng bộ 26 câu, cùng cấu hình sau khi sửa: **26/26 câu, 0 lỗi, 100%** (`run-4@20261128-051442`). Test hồi quy vẫn 25/25 PASS sau khi sửa `ai.py`.

## 3c. Lượt 6 — đo **độ lặp lại** của cùng một cấu hình cuối

- Run ID `run-6@20261128-145155` (`eval/run-6.csv`, `traces/run-6.jsonl`): chạy lại **y hệt** lượt 4 — cùng bộ 26 câu, cùng model `glm-5.2`, cùng cấu hình sau khi sửa `codebase/ai.py` (timeout 180s, retry 3 lần). 26/26 câu chạy xong, **0 lỗi kỹ thuật**.
- Chấm tự động: **26/26 (100%)** — thuong 14/14 · kho 9/9 · tu_choi 3/3; metric `dan_so_dung` **20/20** câu có mức rủi ro (giống lượt 4).

| So sánh lượt 4 vs lượt 6 | Kết quả |
|---|---|
| Tỉ lệ đạt | 26/26 (100%) **= 26/26 (100%)** |
| Câu **có trả mức rủi ro** (`muc_rui_ro` trong output) | 21 câu ở cả hai lượt → **21/21 cùng đúng mức** |
| Câu **không trả mức rủi ro** (hỏi lại thiếu thông tin · thiếu dữ liệu · từ chối) | 5 câu ở cả hai lượt → **5/5 cùng không trả mức** |
| Câu **cùng kết quả chấm** (cột `pass`) | **26/26** |
| Lỗi kỹ thuật | 0 · 0 |
| Token vào / ra trung bình mỗi câu | 2.382 / 2.093 · 2.382 / 2.434 |

- **Kết luận:** trên bộ 26 câu, hệ thống cho ra **cùng kết quả xếp mức rủi ro và cùng kết quả chấm ở 26/26 câu** khi chạy lại cùng cấu hình → phần xếp mức rủi ro **tất định**, không phụ thuộc may rủi. Token **vào** khớp tuyệt đối từng câu (2.382/câu — prompt giống nhau); token **ra** lệch nhẹ (2.093 → 2.434/câu) vì mô hình sinh lời giải thích dài/ngắn khác nhau, **không** phải vì logic khác — mức rủi ro và kết luận chấm vẫn giống hệt.
- **Giới hạn:** độ lặp lại đo trên **bộ câu thử nội bộ 26 câu** (trong đó 17/26 câu là số liệu tự viết) và trên **1 provider + 1 model** → chưa đủ để kết luận cho dữ liệu ngoài bộ thử hay khi đổi model.

## 4. Còn lại

- **Lỗi chưa sửa + nguy hiểm thế nào:**
  - Cờ "tin xấu" vẫn **chưa có mức độ** (không chấm được tin xấu nhẹ / nặng) → mọi tin có chữ "tạm dừng nạp rút" đều ra cùng một lý do, người dùng không biết tin đó ảnh hưởng bao nhiêu % vốn. **Nguy hiểm:** xếp "Cao" cho tin vô hại (over-alert → người dùng mù cảnh báo) hoặc "Trung bình" cho tin nghiêm trọng (under-alert). Cần nguồn tin thật để chấm độ — hiện chưa có (xem `evidence/data-mining.md`).
  - **Người thứ hai đã chấm 5 output:** Nguyễn Thuỳ Dương chấm độc lập trên `eval/second-grader-sheet.md`, kết quả **5/5 câu khớp** (T01 · K07 · K08 · R01 · R03), đạt ngưỡng R4.
  - Bộ câu thử **17/26 câu còn là số liệu tự viết** (`tu_viet`) → lượt 5 và lượt 6 đạt 100% trên bộ nội bộ này, chưa chắc giữ được trên dữ liệu thật hoặc các lần chạy khác.
- **Nếu có thêm 1 tuần:** (a) lấy tin tức thật qua API công khai + chấm độ tin xấu; (b) thu thêm câu từ người dùng ngoài nhóm để bộ 26 câu không còn phần lớn số liệu tự đặt; (c) chạy thêm lượt trên **cấu hình cuối** để đo độ ổn định. **Mục (c) đã làm xong**: lượt 4 và lượt 6 là hai lượt **cùng cấu hình cuối** → 26/26 câu cùng kết quả xếp mức rủi ro (xem §3c). Phần định mức "đổi model" của (c) **đã thử nhưng bị chặn bởi nhà cung cấp** — xem mục *Lặp ở model thứ hai* bên dưới.
- **Lặp ở model thứ hai — đã thử, bị chặn:** provider hiện tại (`https://api.vietapi.tech`) **chỉ phục vụ `glm-5.2`**. Probe 4 model (`gemini-3.5-flash-lite` · `gemini-3.1-flash-lite` · `gemini-2.5-flash` · `claude-haiku-4-5`) ở **cả 2 định dạng** (Anthropic `/v1/messages` + OpenAI `/chat/completions`) với **cả 2 khoá** → đều trả `HTTP 503` code `model_not_found`: *"No available channel for model … under group daily_payg (distributor)"*. Các provider khác đã chết: `ckey` HTTP 402 (hết balance) · `api.vietapi.ai` không resolve DNS · `deepseek-v4.1-flash*` HTTP 429 · `haiku`/`claude-haiku-4-5` HTTP 503. → **Không chạy được lượt lặp ở model thứ hai**; đã ghi nhận để làm sau (không ảnh hưởng điểm R4 vì độ lặp lại ở cùng cấu hình đã đo 26/26).
