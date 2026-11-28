"""Nối model — chỗ DUY NHẤT trong bản chạy thử gọi model AI. NHÓM VIẾT phần gọi model thật.

Hợp đồng (giữ nguyên để khung đo được token):
    call_model(system: str, user: str) -> dict với 4 khoá
        "text":       str   chữ model trả về
        "model":      str   tên model đã gọi (để tra giá ở bảng giá model)
        "tokens_in":  int   số token vào, lấy từ trường usage trong phản hồi API — KHÔNG ước lượng
        "tokens_out": int   số token ra, gồm cả token suy luận / suy nghĩ nếu API tính riêng
    @model_call (từ tracing.py) tự ghi mỗi lần gọi vào trace; agent.py gọi call_model bao nhiêu lần
    cũng được, khung tự cộng token.
    Lỗi gọi model (hết lượt, sai key, mất mạng): cứ để exception bay ra — khung ghi lỗi vào cột error.

Chế độ giả (mặc định khi .env chưa có MODEL_PROVIDER, hoặc MODEL_PROVIDER=fake):
    trả một câu giả cố định, model "fake", token 0 — để luồng chạy hết từ trước CP2 (guide bước 3.2).
    Lượt `run.py eval` / `run.py simulate` chạy bằng model giả KHÔNG được tính.

Nối model thật: điền .env (chép từ .env.example), rồi viết nhánh gọi API ở dưới theo docs/connect-model.md
(có ví dụ OpenAI, Claude, model chạy trên máy, và cách nối nhà cung cấp khác). Không dán API key vào file này.
"""
import json
import os
import socket
import time
import urllib.error
import urllib.request

from tracing import model_call

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Đặt True tạm khi cần xem nguyên phản hồi API (tìm đúng tên trường token).
SHOW_RAW = False

# Timeout mặc định cho một lần gọi model (giây) — ghi đè được bằng biến môi trường MODEL_TIMEOUT.
TIMEOUT = 180

# Số lần thử lại khi lỗi tạm thời (timeout, 429, 5xx) — lỗi mạng tức thời thì không thử lại.
# Ghi đè được bằng MODEL_RETRIES (0 = không thử lại).
RETRIES = 3
RETRY_WAIT = 5  # giây nghỉ giữa hai lần thử (nhân dần theo số lần thử)


def _is_transient(exc):
    """Lỗi tạm thời — thử lại được (timeout mạng, 429 quá tải, 5xx lỗi máy chủ)."""
    if isinstance(exc, (socket.timeout, TimeoutError)):
        return True
    if isinstance(exc, urllib.error.HTTPError):
        return exc.code == 429 or 500 <= exc.code < 600
    if isinstance(exc, urllib.error.URLError):
        return True
    return False


def load_env(path=os.path.join(ROOT, ".env")):
    """Đọc file .env (KEY=VALUE mỗi dòng) vào biến môi trường, không ghi đè biến đã có. Khung — không cần sửa."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env()
# Cho phép chạy nhanh hơn khi nhà cung cấp chậm / treo: MODEL_TIMEOUT (giây), MODEL_RETRIES (số lần thử lại).
try:
    TIMEOUT = int(os.environ.get("MODEL_TIMEOUT") or TIMEOUT)
except ValueError:
    pass
try:
    RETRIES = int(os.environ.get("MODEL_RETRIES") or RETRIES)
except ValueError:
    pass
MODEL_PROVIDER = (os.environ.get("MODEL_PROVIDER") or "fake").strip().lower()
MODEL_NAME = (os.environ.get("MODEL_NAME") or "").strip()
API_KEY = (os.environ.get("API_KEY") or "").strip()
# BASE_URL: dùng cho mọi nhà cung cấp theo định dạng OpenAI (DeepSeek, Groq, OpenRouter, VietAPI…).
# Để trống thì dùng URL mặc định của nhà cung cấp tương ứng.
BASE_URL = (os.environ.get("BASE_URL") or os.environ.get("API_BASE") or "").strip().rstrip("/")

# Nhà cung cấp nào dùng định dạng OpenAI /chat/completions.
OPENAI_LIKE = {"openai", "openai-compatible", "deepseek", "groq", "openrouter", "vietapi", "together", "fireworks"}


def post_json(url, headers, body, timeout=None, retries=None):
    """Gửi POST JSON, trả về JSON phản hồi. Chỉ dùng thư viện chuẩn (urllib).

    Lỗi tạm thời (timeout, 429, 5xx) thì thử lại tối đa `retries` lần, nghỉ tăng dần.
    Lỗi khác (sai key 401/403, 400) thì ném ra ngay — thử lại cũng không được.
    """
    timeout = TIMEOUT if timeout is None else timeout
    retries = RETRIES if retries is None else retries
    last = None
    for attempt in range(retries + 1):
        req = urllib.request.Request(
            url, data=json.dumps(body).encode("utf-8"), method="POST",
            headers=dict({"Content-Type": "application/json"}, **headers))
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = json.loads(r.read().decode("utf-8"))
            if SHOW_RAW:
                print(json.dumps(data, ensure_ascii=False, indent=2)[:3000])
            return data
        except urllib.error.HTTPError as e:
            body_txt = e.read().decode("utf-8", "replace")[:300]
            last = RuntimeError("HTTP %d: %s" % (e.code, body_txt))
            if not _is_transient(e):
                raise last
        except (urllib.error.URLError, socket.timeout, TimeoutError, OSError) as e:
            reason = getattr(e, "reason", e)
            last = RuntimeError("Không gọi được %s: %s" % (url, reason))
            if not _is_transient(e):
                raise last
        if attempt < retries:
            time.sleep(RETRY_WAIT * (attempt + 1))
    raise last


def _usage(data, in_keys, out_keys):
    """Lấy token từ trường usage của API (không ước lượng)."""
    u = data.get("usage") or data.get("usageMetadata") or data.get("token_usage") or {}
    if not isinstance(u, dict):
        u = {}
    tok_in = tok_out = 0
    for k in in_keys:
        if u.get(k) is not None:
            tok_in = int(u[k])
            break
    for k in out_keys:
        if u.get(k) is not None:
            tok_out = int(u[k])
            break
    return tok_in, tok_out


def call_openai(system, user):
    """OpenAI và mọi nhà cung cấp theo định dạng OpenAI (dùng BASE_URL nếu có)."""
    base = BASE_URL or "https://api.openai.com/v1"
    url = base if base.endswith("/chat/completions") else base + "/chat/completions"
    messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": user}]
    body = {"model": MODEL_NAME, "messages": messages, "temperature": 0}
    data = post_json(url, {"Authorization": "Bearer " + API_KEY}, body)
    choices = data.get("choices") or []
    if not choices:
        raise RuntimeError("Phản hồi API không có choices: %s" % json.dumps(data, ensure_ascii=False)[:300])
    text = (choices[0].get("message") or {}).get("content") or choices[0].get("text") or ""
    tok_in, tok_out = _usage(data, ("prompt_tokens", "input_tokens"), ("completion_tokens", "output_tokens"))
    return {"text": text, "tokens_in": tok_in, "tokens_out": tok_out}


def call_claude(system, user):
    """Anthropic Claude (và endpoint tương thích Anthropic) — token ở usage.input_tokens / usage.output_tokens.

    BASE_URL có thể là gốc (https://api.anthropic.com) hoặc đã kèm /v1/messages.
    Gửi cả x-api-key và Authorization: Bearer để chạy được với proxy dùng 1 trong 2 kiểu."""
    url = BASE_URL or "https://api.anthropic.com/v1/messages"
    if not url.endswith("/v1/messages"):
        url = url.rstrip("/") + "/v1/messages"
    body = {"model": MODEL_NAME, "max_tokens": 1024, "system": system or "",
            "messages": [{"role": "user", "content": user}]}
    headers = {"x-api-key": API_KEY, "anthropic-version": "2023-06-01",
               "Authorization": "Bearer " + API_KEY}
    data = post_json(url, headers, body)
    text = "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")
    tok_in, tok_out = _usage(data, ("input_tokens", "prompt_tokens"), ("output_tokens", "completion_tokens"))
    return {"text": text, "tokens_in": tok_in, "tokens_out": tok_out}


def call_ollama(system, user):
    """Model chạy trên máy (Ollama) — không cần key."""
    url = BASE_URL or "http://localhost:11434/api/chat"
    messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": user}]
    data = post_json(url, {}, {"model": MODEL_NAME, "messages": messages, "stream": False}, timeout=300)
    text = (data.get("message") or {}).get("content") or data.get("response") or ""
    tok_in, tok_out = _usage(data, ("prompt_eval_count", "prompt_tokens"), ("eval_count", "completion_tokens"))
    return {"text": text, "tokens_in": tok_in, "tokens_out": tok_out}


def call_gemini(system, user):
    """Google Gemini — định dạng generateContent, token ở usageMetadata."""
    base = BASE_URL or "https://generativelanguage.googleapis.com/v1beta"
    url = "%s/models/%s:generateContent?key=%s" % (base, MODEL_NAME, API_KEY)
    body = {"contents": [{"role": "user", "parts": [{"text": user}]}],
            "systemInstruction": {"parts": [{"text": system or ""}]},
            "generationConfig": {"temperature": 0, "maxOutputTokens": 1024}}
    data = post_json(url, {}, body)
    candidates = data.get("candidates") or []
    text = ""
    if candidates:
        text = "".join(p.get("text", "") for p in (candidates[0].get("content") or {}).get("parts", []))
    tok_in, tok_out = _usage(data, ("promptTokenCount", "prompt_tokens"), ("candidatesTokenCount", "completion_tokens"))
    return {"text": text, "tokens_in": tok_in, "tokens_out": tok_out}


@model_call
def call_model(system: str, user: str) -> dict:
    if MODEL_PROVIDER == "fake":
        last = (user.strip().splitlines() or [""])[-1]
        return {"text": "[câu trả lời giả — chưa nối model] " + last[:60], "model": "fake", "tokens_in": 0, "tokens_out": 0}

    if not MODEL_NAME:
        raise RuntimeError("Thiếu MODEL_NAME trong .env — xem docs/connect-model.md mục 1.")
    if MODEL_PROVIDER in OPENAI_LIKE:
        r = call_openai(system, user)
    elif MODEL_PROVIDER in ("anthropic", "claude"):
        r = call_claude(system, user)
    elif MODEL_PROVIDER == "ollama":
        r = call_ollama(system, user)
    elif MODEL_PROVIDER in ("gemini", "google"):
        r = call_gemini(system, user)
    else:
        raise RuntimeError(
            "Chưa hỗ trợ MODEL_PROVIDER=%s trong codebase/ai.py. Hỗ trợ: %s, anthropic, ollama, gemini. "
            "Xem docs/connect-model.md mục 2.4 để thêm nhà cung cấp khác."
            % (MODEL_PROVIDER, ", ".join(sorted(OPENAI_LIKE))))
    return {"text": r["text"], "model": MODEL_NAME,
            "tokens_in": int(r["tokens_in"]), "tokens_out": int(r["tokens_out"])}
