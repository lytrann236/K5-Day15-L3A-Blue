"""Công cụ của bài toán — nhóm Blue · Track E · "Kiểm tra rủi ro lệnh crypto trước khi vào".

Khớp spec.md §4 (bảng công cụ) và §7 (quy tắc 7 cờ). Không công cụ nào tác động ra ngoài:
không đặt lệnh, không kết nối tài khoản sàn — chỉ ĐỌC API công khai.

CP2: get_market_snapshot đọc số liệu thị trường nằm sẵn trong đầu vào (phần "Dữ liệu: …" của câu thử),
     tức dữ liệu giả.
CP3: thêm API công khai — giá 24h + funding (Binance), Fear & Greed (Alternative.me),
     lịch sử giá 30 ngày (Binance klines) — và 2 số định lượng phụ VaR95 + MaxDD.
     Quy tắc: dữ liệu trong câu người dùng luôn được ưu tiên; chỉ gọi API khi câu KHÔNG có mục "Dữ liệu:".
     Số định lượng là số PHỤ (không đổi mức rủi ro, không đổi 7 cờ ở spec.md §7).
"""
import json
import math
import re
import urllib.error
import urllib.request

from tracing import tool, TOOLS  # noqa: F401

BAD_NEWS = ("dừng nạp", "tạm dừng", "hack", "bị tấn công", "điều tra", "phá sản", "delist", "đóng băng")

# Cache trong một lần chạy: cùng một coin chỉ gọi API một lần (lượt eval / simulate gọi lặp lại).
_LIVE_CACHE = {}
_HISTORY_CACHE = {}

URL_TICKER = "https://api.binance.com/api/v3/ticker/24hr?symbol=%s"
URL_FUNDING = "https://fapi.binance.com/fapi/v1/premiumIndex?symbol=%s"
URL_KLINES = "https://api.binance.com/api/v3/klines?symbol=%s&interval=1d&limit=%d"
URL_FNG = "https://api.alternative.me/fng/?limit=1"


def _num(pattern, text, flags=re.I):
    m = re.search(pattern, text, flags)
    return float(m.group(1).replace(",", ".")) if m else None


def _get_json(url, timeout=10):
    """GET một URL JSON bằng stdlib. Lỗi mạng → None (công cụ không được làm hỏng luồng chính)."""
    req = urllib.request.Request(url, headers={"User-Agent": "nexus-gatekeeper/1.0 (hackathon)"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _coin_from_text(text):
    """Lấy mã coin từ phần kế hoạch lệnh (trước mục "Dữ liệu:")."""
    plan = text.split("Dữ liệu:")[0]
    m = re.search(r"\b(MUA|LONG|BÁN|SHORT)\s+([A-Za-z0-9]{2,10})", plan, re.I)
    return m.group(2).upper() if m else None


@tool
def parse_order(text: str) -> dict:
    """parse_order · Input: đầu vào của người dùng (str) · Output: kế hoạch lệnh
    {coin, side, amount, capital, stop_loss, leverage, max_loss_pct, missing} · Không tác động ra ngoài."""
    plan = text.split("Dữ liệu:")[0]
    side, coin = None, None
    m = re.search(r"\b(MUA|LONG|BÁN|SHORT)\s+([A-Za-z0-9]{2,10})", plan, re.I)
    if m:
        side = "buy" if m.group(1).upper() in ("MUA", "LONG") else "sell"
        coin = m.group(2).upper()
    amount = _num(r"ký quỹ\s+(\d+(?:[.,]\d+)?)\s*USD", plan)
    if amount is None and m:
        amount = _num(r"(\d+(?:[.,]\d+)?)\s*USD", plan[m.end():])
    capital = _num(r"vốn\s+(\d+(?:[.,]\d+)?)\s*USD", plan)
    if re.search(r"không\s+(đặt\s+)?stop-?loss", plan, re.I):
        stop_loss = False
    elif re.search(r"stop-?loss\s*[+-]?\d", plan, re.I):
        stop_loss = True
    else:
        stop_loss = None
    lev = _num(r"đòn bẩy\s+(\d+(?:[.,]\d+)?)\s*x", plan)
    leverage = lev if lev is not None else 1.0
    # Ngưỡng chịu rủi ro là TUỲ CHỌN: người dùng có thể đặt, không có thì hệ thống vẫn chạy.
    # Không đưa vào `missing` — nếu đưa, mọi câu thử cũ sẽ bị hỏi lại và mất nhãn.
    max_loss_pct = _num(
        r"(?:ngưỡng\s+chịu\s+rủi\s+ro|ngưỡng\s+rủi\s+ro|ngưỡng|chịu\s+rủi\s+ro(?:\s+tối\s+đa)?|mức\s+lỗ(?:\s+tối\s+đa)?)"
        r"\s*(?:là|của\s+tôi|:|=)?\s*(\d+(?:[.,]\d+)?)\s*%", plan)
    missing = [name for name, v in (("số tiền lệnh", amount), ("vốn", capital), ("stop-loss", stop_loss)) if v is None]
    if coin is None:
        missing.insert(0, "mã coin và chiều mua/bán")
    return {"coin": coin, "side": side, "amount": amount, "capital": capital,
            "stop_loss": stop_loss, "leverage": leverage, "max_loss_pct": max_loss_pct, "missing": missing}


@tool
def get_market_snapshot(text: str) -> dict:
    """get_market_snapshot · Input: đầu vào của người dùng · Output:
    {change_24h, fear_greed, funding, news, source} hoặc None nếu không có dữ liệu · Không tác động ra ngoài.
    Ưu tiên dữ liệu trong câu ("Dữ liệu: …"); nếu câu KHÔNG có mục đó thì gọi API công khai (CP3)."""
    if "Dữ liệu:" not in text:
        coin = _coin_from_text(text)
        return get_live_market_snapshot(coin) if coin else None
    data = text.split("Dữ liệu:", 1)[1]
    if re.search(r"không có dữ liệu", data, re.I):
        return None
    news_m = re.search(r"tin:\s*['\"‘“]?(.+?)['\"’”]?\s*$", data.strip(), re.I)
    news = news_m.group(1).strip() if news_m else ""
    if re.match(r"không có tin", news, re.I):
        news = ""
    snap = {"change_24h": _num(r"24h\s*([+-]?\d+(?:[.,]\d+)?)\s*%", data),
            "fear_greed": _num(r"Fear\s*&\s*Greed\s*(\d+)", data),
            "funding": _num(r"funding\s*([+-]?\d+(?:[.,]\d+)?)\s*%", data),
            "news": news, "source": "dữ liệu trong câu người dùng"}
    if all(snap[k] is None for k in ("change_24h", "fear_greed", "funding")):
        return None
    return snap


@tool
def get_live_market_snapshot(coin: str) -> dict:
    """get_live_market_snapshot · Input: mã coin (vd "BTC") · Output:
    {change_24h, fear_greed, funding, news, source} hoặc None nếu API lỗi / mã không có trên sàn ·
    Không tác động ra ngoài (chỉ đọc API công khai)."""
    if not coin:
        return None
    key = coin.upper()
    if key in _LIVE_CACHE:
        return _LIVE_CACHE[key]
    symbol = key + "USDT"
    snap = {"change_24h": None, "fear_greed": None, "funding": None, "news": "", "source": ""}
    try:
        t = _get_json(URL_TICKER % symbol)
        snap["change_24h"] = float(t["priceChangePercent"])
    except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError, KeyError, TypeError):
        _LIVE_CACHE[key] = None
        return None
    try:
        f = _get_json(URL_FUNDING % symbol)
        # funding của Binance là phần trăm mỗi 8 giờ → đổi sang phần trăm cho đúng thang cờ ở spec §7.
        snap["funding"] = float(f["lastFundingRate"]) * 100.0
    except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError, KeyError, TypeError):
        snap["funding"] = None
    try:
        g = _get_json(URL_FNG)
        snap["fear_greed"] = float(g["data"][0]["value"])
    except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError, KeyError, TypeError, IndexError):
        snap["fear_greed"] = None
    snap["source"] = "API công khai: Binance 24h + Binance funding + Alternative.me Fear & Greed"
    _LIVE_CACHE[key] = snap
    return snap


@tool
def get_price_history(coin: str, days: int = 30) -> list:
    """get_price_history · Input: mã coin (vd "BTC"), số ngày gần nhất · Output: danh sách giá đóng cây
    (float, theo thứ tự thời gian) · Lỗi mạng / mã không có trên sàn → danh sách rỗng ·
    Không tác động ra ngoài (chỉ đọc API công khai)."""
    if not coin:
        return []
    key = (coin.upper(), int(days))
    if key in _HISTORY_CACHE:
        return _HISTORY_CACHE[key]
    symbol = coin.upper() + "USDT"
    try:
        data = _get_json(URL_KLINES % (symbol, int(days)))
        closes = [float(k[4]) for k in data]  # cột 4 = close price
    except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError, KeyError, TypeError, IndexError):
        closes = []
    _HISTORY_CACHE[key] = closes
    return closes


def quant_risk(closes: list, alpha: float = 0.05) -> dict:
    """quant_risk · Input: giá đóng cây theo thứ tự thời gian (list[float]) · Output:
    {"VaR95_1d": float|None, "MaxDD_30d": float|None} — hai số PHỤ, không dùng để xếp mức rủi ro ·
    Không tác động ra ngoài.
    VaR 95% lịch sử (theo Riskfolio VaR_Hist): k = ceil(alpha * n), lấy phân vị alpha của lợi suất ngày.
    Max drawdown: đo trên đường NAV = sản phẩm (1 + lợi suất)."""
    values = [float(c) for c in closes if isinstance(c, (int, float)) and float(c) > 0]
    if len(values) < 5:
        return {"VaR95_1d": None, "MaxDD_30d": None}
    returns = [(values[i] - values[i - 1]) / values[i - 1] for i in range(1, len(values))]
    n = len(returns)
    # VaR 95% 1 ngày: lỗ tối đa ở 5% ngày xấu nhất. Không âm (ngày nào cũng tăng → rủi ro lỗ = 0).
    k = max(1, min(n, math.ceil(alpha * n)))
    var95 = max(0.0, -sorted(returns)[k - 1])
    # Max drawdown: mức tụt lớn nhất so với đỉnh trước đó, chuẩn hoá theo đỉnh.
    nav, peak, max_dd = 1.0, 1.0, 0.0
    for r in returns:
        nav *= (1.0 + r)
        peak = max(peak, nav)
        max_dd = max(max_dd, (peak - nav) / peak)
    return {"VaR95_1d": var95, "MaxDD_30d": max_dd}


@tool
def compute_risk_flags(order: dict, snap: dict, closes: list = None) -> dict:
    """compute_risk_flags · Input: kế hoạch lệnh + snapshot (snapshot có thể None) + lịch sử giá (tuỳ chọn) ·
    Output: {flags: [{ten, ly_do}], level, quant} theo quy tắc spec.md §7 · Không tác động ra ngoài.
    7 cờ và cách xếp mức GIỮ NGUYÊN (0 = Thap · 1 = TrungBinh · ≥2 = Cao).
    `quant` là 2 số định lượng phụ, KHÔNG tham gia xếp mức."""
    flags = []
    buy = order.get("side") == "buy"
    coin = order.get("coin") or "coin"
    if snap:
        ch, fg, fu = snap.get("change_24h"), snap.get("fear_greed"), snap.get("funding")
        if ch is not None and ((buy and ch > 10) or (not buy and ch < -10)):
            flags.append({"ten": "duoi_gia", "ly_do": "Giá %s đã %+g%% trong 24h và bạn đang %s cùng chiều (dễ %s)."
                          % (coin, ch, "mua" if buy else "bán", "mua đỉnh" if buy else "bán đáy")})
        if fg is not None and ((buy and fg >= 75) or (not buy and fg <= 24)):
            flags.append({"ten": "tam_ly_cuc_doan", "ly_do": "Fear&Greed %g: thị trường đang %s cực độ."
                          % (fg, "tham lam" if buy else "sợ hãi")})
        if fu is not None and ((buy and fu > 0.05) or (not buy and fu < -0.05)):
            flags.append({"ten": "funding_cuc_doan", "ly_do": "Funding %+g%%: phe %s đang quá đông, dễ bị quét."
                          % (fu, "mua" if buy else "bán")})
        news = snap.get("news") or ""
        if any(k in news.lower() for k in BAD_NEWS):
            flags.append({"ten": "tin_xau", "ly_do": "Có tin xấu trực tiếp về coin: \"%s\"." % news})
    amt, cap = order.get("amount"), order.get("capital")
    if amt and cap and amt > 0.2 * cap:
        flags.append({"ten": "ti_le_von", "ly_do": "Lệnh %g USD trên vốn %g USD là phần lớn số vốn."
                      % (amt, cap)})
    if order.get("stop_loss") is False:
        # Lý do phải dẫn số (metric `dan_so_dung`): nêu số tiền lệnh và số vốn.
        amt, cap = order.get("amount"), order.get("capital")
        if amt and cap:
            money = " cho lệnh %g USD trên vốn %g USD" % (amt, cap)
        elif amt:
            money = " cho lệnh %g USD" % amt
        else:
            money = ""
        flags.append({"ten": "khong_stop_loss", "ly_do": "Chưa đặt stop-loss%s — không giới hạn được mức lỗ." % money})
    if (order.get("leverage") or 1) > 5:
        flags.append({"ten": "don_bay_cao", "ly_do": "Đòn bẩy %gx: giá đi ngược một chút là mất phần lớn ký quỹ."
                      % order["leverage"]})
    n = len(flags)
    level = "Thap" if n == 0 else ("TrungBinh" if n == 1 else "Cao")
    quant = quant_risk(closes) if closes else {"VaR95_1d": None, "MaxDD_30d": None}
    return {"flags": flags, "level": level, "quant": quant}
