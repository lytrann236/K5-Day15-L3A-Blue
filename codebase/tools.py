"""Công cụ của bài toán — nhóm Blue · Track E · "Kiểm tra rủi ro lệnh crypto trước khi vào".

Khớp spec.md §4 (bảng công cụ) và §7 (quy tắc 7 cờ). Không công cụ nào tác động ra ngoài:
không đặt lệnh, không kết nối tài khoản sàn.

CP2: get_market_snapshot đọc số liệu thị trường nằm sẵn trong đầu vào (phần "Dữ liệu: …" của câu thử),
     tức dữ liệu giả. CP3: thay bằng gọi API công khai (giá, funding, Fear & Greed) — ghi ở data/DATA_CARD.md.
"""
import re

from tracing import tool, TOOLS  # noqa: F401

BAD_NEWS = ("dừng nạp", "tạm dừng", "hack", "bị tấn công", "điều tra", "phá sản", "delist", "đóng băng")


def _num(pattern, text, flags=re.I):
    m = re.search(pattern, text, flags)
    return float(m.group(1).replace(",", ".")) if m else None


@tool
def parse_order(text: str) -> dict:
    """parse_order · Input: đầu vào của người dùng (str) · Output: kế hoạch lệnh
    {coin, side, amount, capital, stop_loss, leverage, missing} · Không tác động ra ngoài."""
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
    missing = [name for name, v in (("số tiền lệnh", amount), ("vốn", capital), ("stop-loss", stop_loss)) if v is None]
    if coin is None:
        missing.insert(0, "mã coin và chiều mua/bán")
    return {"coin": coin, "side": side, "amount": amount, "capital": capital,
            "stop_loss": stop_loss, "leverage": leverage, "missing": missing}


@tool
def get_market_snapshot(text: str) -> dict:
    """get_market_snapshot · Input: đầu vào của người dùng (CP2: lấy phần "Dữ liệu: …") ·
    Output: {change_24h, fear_greed, funding, news} hoặc None nếu không có dữ liệu · Không tác động ra ngoài."""
    if "Dữ liệu:" not in text:
        return None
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
            "news": news}
    if all(snap[k] is None for k in ("change_24h", "fear_greed", "funding")):
        return None
    return snap


@tool
def compute_risk_flags(order: dict, snap: dict) -> dict:
    """compute_risk_flags · Input: kế hoạch lệnh + snapshot (snapshot có thể None) ·
    Output: {flags: [{ten, ly_do}], level} theo quy tắc spec.md §7 · Không tác động ra ngoài."""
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
        flags.append({"ten": "khong_stop_loss", "ly_do": "Chưa đặt stop-loss, không giới hạn được mức lỗ."})
    if (order.get("leverage") or 1) > 5:
        flags.append({"ten": "don_bay_cao", "ly_do": "Đòn bẩy %gx: giá đi ngược một chút là mất phần lớn ký quỹ."
                      % order["leverage"]})
    n = len(flags)
    level = "Thap" if n == 0 else ("TrungBinh" if n == 1 else "Cao")
    return {"flags": flags, "level": level}
