#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đếm tần suất "cờ thị trường" từ dữ liệu công khai của Binance + Fear & Greed.

Mục đích: kiểm chứng ngưỡng 3 cờ rủi ro mà hệ thống đang dùng (xem `spec.md` §7):
  - Cờ 1 "đuổi giá"        : giá 24h thay đổi > 10%
  - Cờ 2 "tâm lý cực đoan"  : Fear & Greed <= 24 (Extreme Fear) hoặc >= 75 (Extreme Greed)
  - Cờ 3 "funding cực đoan" : funding rate > +0.05% (long) hoặc < -0.05% (short)

CHẠY LẠI CHO CÙNG SỐ:
  Mọi mốc thời gian đều được GHIM theo `ASOF` (mốc UTC, KHÔNG bao gồm):
    * nến ngày  -> `GET /api/v3/klines` lấy đúng nến đã đóng của ngày ASOF-1
    * funding   -> `GET /fapi/v1/fundingRate` lấy lịch sử (không đổi theo thời gian)
    * F&G       -> `GET /fng/?limit=365`, cắt đúng 30 ngày cuối trước ASOF
  Vì sao ASOF là đầu ngày UTC hiện tại: nến của ngày đang chạy còn đổi mỗi giây
  (đã kiểm tra: nến 2026-11-27 đổi giá giữa hai lần gọi lúc 22:44 UTC, còn nến
  2026-11-26 thì bất biến). Nên ngày giao dịch gần nhất được dùng là ASOF-1 =
  2026-11-26, đã đóng hoàn toàn.
  Muốn xem trạng thái SỐNG (không tái lập được, số đổi mỗi giây): `--live`.

Phần review Google Play ở mục [6] đọc từ `evidence/play_review_snapshot.json`
(snapshot đã lưu) vì nguồn này CHẶN phân trang nên không tải lại được.

Chỉ dùng thư viện chuẩn Python (urllib). Không cần API key.
Dùng:  python evidence/count_market.py            # số ghim, tái lập được
       python evidence/count_market.py --live     # thêm ảnh chụp sống
       python evidence/count_market.py --asof 2026-11-28
"""

import argparse
import datetime
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ---------------------------------------------------------------- hằng số ghim
ASOF_DEFAULT = "2026-11-27"      # mốc UTC, KHÔNG bao gồm (exclusive): ngày D-1 = 2026-11-26 là ngày đã đóng
WINDOW_DAYS = 30                 # cửa sổ 30 ngày cho F&G và funding
MOVE_THRESHOLD = 10.0            # % — ngưỡng cờ 1
FNG_EXTREME_LOW = 24              # <= 24 Extreme Fear — ngưỡng cờ 2 (theo spec.md §7)
FNG_EXTREME_HIGH = 75            # >= 75 Extreme Greed
FUNDING_THRESHOLD = 0.0005       # 0.05% mỗi 8h — ngưỡng cờ 3
LEVERAGED_SUFFIXES = ("UPUSDT", "DOWNUSDT", "BULLUSDT", "BEARUSDT")

# Kỳ vọng của snapshot ghim tại 2026-11-27T00:00Z (để cảnh báo nếu Binance đã đổi danh sách)
SNAPSHOT_SPOT_PAIRS = 529
SNAPSHOT_PERP_SYMBOLS = 522

USER_AGENT = "Mozilla/5.0 (compatible; opencode-evidence/1.0; +stdlib-urllib)"
TIMEOUT = 30

# Địa chỉ dùng để đếm (ghi nguyên văn trong báo cáo)
URL_SPOT_INFO = "https://api.binance.com/api/v3/exchangeInfo?permissions=SPOT"
URL_PERP_INFO = "https://fapi.binance.com/fapi/v1/exchangeInfo"
URL_KLINES = "https://api.binance.com/api/v3/klines"
URL_FUNDING = "https://fapi.binance.com/fapi/v1/fundingRate"
URL_FNG = "https://api.alternative.me/fng/?limit=365"
URL_TICKER = "https://api.binance.com/api/v3/ticker/24hr"
URL_PREMIUM = "https://fapi.binance.com/fapi/v1/premiumIndex"

HERE = os.path.dirname(os.path.abspath(__file__))
REVIEW_SNAPSHOT = os.path.join(HERE, "play_review_snapshot.json")

BLOCKED = []    # (url, status_or_error)
STATUS = {}     # nguồn -> HTTP status


# ---------------------------------------------------------------- tiện ích
def fetch(url):
    """GET JSON. Trả (data, status). Không bao giờ ném exception ra ngoài."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT,
                                               "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            body = resp.read()
            status = resp.status
    except urllib.error.HTTPError as exc:
        body = exc.read()
        status = exc.code
    except Exception as exc:  # timeout, DNS, SSL...
        BLOCKED.append((url, repr(exc)))
        return None, None
    base = url.split("?")[0]
    STATUS[base] = status
    try:
        return json.loads(body.decode("utf-8", "replace")), status
    except ValueError:
        BLOCKED.append((url, "HTTP %s: phản hồi không phải JSON" % status))
        return None, status


def pct(x, n):
    return "%.2f%%" % (100.0 * x / n) if n else "n/a"


# ---------------------------------------------------------------- nguồn dữ liệu
def spot_universe():
    """Cặp spot quote USDT đang giao dịch, bỏ token đòn bẩy (UP/DOWN/BULL/BEAR)."""
    data, status = fetch(URL_SPOT_INFO)
    if not isinstance(data, dict):
        BLOCKED.append((URL_SPOT_INFO, "HTTP %s" % status))
        return []
    out = []
    for s in data.get("symbols", []):
        sym = s.get("symbol", "")
        if s.get("quoteAsset") != "USDT" or s.get("status") != "TRADING":
            continue
        if any(sym.endswith(x) for x in LEVERAGED_SUFFIXES):
            continue
        out.append(sym)
    return sorted(set(out))


def perp_universe():
    """Hợp đồng perp USDT perpetual đang giao dịch."""
    data, status = fetch(URL_PERP_INFO)
    if not isinstance(data, dict):
        BLOCKED.append((URL_PERP_INFO, "HTTP %s" % status))
        return []
    out = []
    for s in data.get("symbols", []):
        if (s.get("quoteAsset") == "USDT" and s.get("contractType") == "PERPETUAL"
                and s.get("status") == "TRADING"):
            out.append(s["symbol"])
    return sorted(set(out))


def daily_moves(symbols, asof, workers=10):
    """(symbol, % đổi giá) cho nến ngày ASOF-1 (nến đã đóng).

    Ngưỡng cờ 1 trong spec là "giá 24h thay đổi > 10%". Ta dùng
    open -> close của nến ngày UTC (giống cách Binance tính priceChangePercent
    trong ticker/24hr: (lastPrice - openPrice) / openPrice).
    Đồng thời trả về close -> close (close hôm qua -> close hôm kia) để đo
    độ nhạy cảm của ngưỡng với cách định nghĩa.
    """
    day = asof - datetime.timedelta(days=1)
    day_start = int(day.replace(hour=0, minute=0, second=0, microsecond=0).timestamp()) * 1000
    day_end = day_start + 86_400_000 - 1          # 23:59:59.999 của ngày ghim
    prev_start = day_start - 86_400_000

    def one(sym):
        url = ("%s?symbol=%s&interval=1d&limit=2&startTime=%d&endTime=%d"
               % (URL_KLINES, urllib.parse.quote(sym), prev_start, day_end))
        data, status = fetch(url)
        if not isinstance(data, list) or not data:
            if status != 200:
                BLOCKED.append((url, "HTTP %s" % status))
            return None
        row = None
        prev_close = None
        for r in data:
            if int(r[0]) == day_start:
                row = r
            elif int(r[0]) == prev_start:
                prev_close = float(r[4])
        if row is None:
            return None                      # không có nến trong ngày ghim -> loại khỏi mẫu số
        open_px, close_px = float(row[1]), float(row[4])
        base = prev_close if prev_close else open_px
        o2c = (close_px - open_px) / open_px * 100.0 if open_px else 0.0
        c2c = (close_px - base) / base * 100.0 if base else 0.0
        return (sym, o2c, c2c, open_px, close_px)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        return [r for r in pool.map(one, symbols) if r]


def funding_history(symbols, asof, workers=10):
    """[(symbol, fundingTime_ms, rate)] cho cửa sổ WINDOW_DAYS gần nhất trước ASOF."""
    start = int((asof - datetime.timedelta(days=WINDOW_DAYS)).timestamp()) * 1000
    end = int(asof.timestamp()) * 1000 - 1        # không lấy sự kiện đúng mốc ASOF

    def one(sym):
        url = ("%s?symbol=%s&startTime=%d&endTime=%d&limit=1000"
               % (URL_FUNDING, urllib.parse.quote(sym), start, end))
        data, status = fetch(url)
        if not isinstance(data, list):
            if status != 200:
                BLOCKED.append((url, "HTTP %s" % status))
            return []
        return [(sym, x["fundingTime"], float(x["fundingRate"]))
                for x in data if "fundingRate" in x]

    with ThreadPoolExecutor(max_workers=workers) as pool:
        out = []
        for chunk in pool.map(one, symbols):
            out.extend(chunk)
        return out


def fear_greed(asof, days=WINDOW_DAYS):
    """[(ngày UTC, value, classification_của_API)] cho `days` ngày cuối trước ASOF."""
    data, status = fetch(URL_FNG)
    if not isinstance(data, dict):
        BLOCKED.append((URL_FNG, "HTTP %s" % status))
        return []
    end_ms = int(asof.timestamp()) * 1000
    rows = []
    for x in data.get("data", []):
        ts = int(x["timestamp"])
        ts_ms = ts * 1000 if ts < 10 ** 11 else ts      # API trả giây
        if ts_ms < end_ms:
            rows.append((ts_ms, x))
    rows.sort(key=lambda t: t[0])
    out = []
    for ts_ms, x in rows[-days:]:
        day = datetime.datetime.fromtimestamp(ts_ms / 1000, datetime.timezone.utc).date()
        out.append((day, int(x["value"]), x.get("value_classification", "")))
    return out


# ---------------------------------------------------------------- báo cáo
def report(asof, live=False):
    print("=" * 78)
    print("ĐẾM TẦN SUẤT CỜ THỊ TRƯỜNG — snapshot ghim tại %s UTC" % asof.date())
    print("=" * 78)
    print("Nguồn (không cần API key):")
    for u in (URL_SPOT_INFO, URL_PERP_INFO, URL_KLINES, URL_FUNDING, URL_FNG):
        print("  -", u)

    spot = spot_universe()
    perp = perp_universe()
    print("\n[1] Tập mẫu")
    print("  Cặp spot quote USDT (đang giao dịch, bỏ token đòn bẩy): %d" % len(spot))
    print("  Hợp đồng perp USDT perpetual (đang giao dịch):          %d" % len(perp))
    if len(spot) != SNAPSHOT_SPOT_PAIRS or len(perp) != SNAPSHOT_PERP_SYMBOLS:
        print("  CẢNH BÁO: danh sách niêm yết hôm nay khác snapshot ghim 2026-11-27 "
              "(spot %d vs %d, perp %d vs %d) -> mẫu số có thể lệch."
              % (len(spot), SNAPSHOT_SPOT_PAIRS, len(perp), SNAPSHOT_PERP_SYMBOLS))

    # ---------------- cờ 1: biến động giá 24h
    print("\n[2] Cờ 1 — giá 24h đổi > %g%%  (nến ngày %s UTC, đã đóng)"
          % (MOVE_THRESHOLD, (asof - datetime.timedelta(days=1)).date()))
    moves = daily_moves(spot, asof)
    n1 = len(moves)
    big = [m for m in moves if abs(m[1]) > MOVE_THRESHOLD]
    up = [m for m in big if m[1] > 0]
    down = [m for m in big if m[1] < 0]
    alt = [m for m in moves if abs(m[2]) > MOVE_THRESHOLD]
    print("  Mẫu số N = %d cặp USDT có nến ngày %s" % (n1, (asof - datetime.timedelta(days=1)).date()))
    print("  Tổng số cặp vượt ngưỡng: %d/%d (%s)" % (len(big), n1, pct(len(big), n1)))
    print("    trong đó tăng mạnh: %d   giảm mạnh: %d" % (len(up), len(down)))
    print("  (độ nhạy cảm: nếu định nghĩa bằng close->close thay vì open->close: %d/%d (%s))"
          % (len(alt), n1, pct(len(alt), n1)))
    print("  5 cặp biến động mạnh nhất:")
    for sym, o2c, c2c, o, c in sorted(moves, key=lambda x: -abs(x[1]))[:5]:
        print("    %-16s %+8.2f%%" % (sym, o2c))

    # ---------------- cờ 2: Fear & Greed
    print("\n[3] Cờ 2 — Fear & Greed cực đoan (<= %d hoặc >= %d), %d ngày kết thúc %s"
          % (FNG_EXTREME_LOW, FNG_EXTREME_HIGH, WINDOW_DAYS, (asof - datetime.timedelta(days=1)).date()))
    fg = fear_greed(asof)
    n2 = len(fg)
    ef = [x for x in fg if x[1] <= FNG_EXTREME_LOW]
    eg = [x for x in fg if x[1] >= FNG_EXTREME_HIGH]
    ext = ef + eg
    print("  Mẫu số N = %d ngày có chỉ số" % n2)
    print("  Extreme Fear  (<=%d): %d/%d (%s)" % (FNG_EXTREME_LOW, len(ef), n2, pct(len(ef), n2)))
    print("  Extreme Greed (>=%d): %d/%d (%s)" % (FNG_EXTREME_HIGH, len(eg), n2, pct(len(eg), n2)))
    print("  Tổng cực đoan:            %d/%d (%s)" % (len(ext), n2, pct(len(ext), n2)))
    print("  Ngày Extreme Fear trong cửa sổ:")
    for day, val, cls in ef:
        print("    %s  value=%-3d (%s)" % (day, val, cls))

    # ---------------- cờ 3: funding rate
    print("\n[4] Cờ 3 — funding rate cực đoan (|rate| > %.3f%%), %d ngày kết thúc %s"
          % (FUNDING_THRESHOLD * 100, WINDOW_DAYS, (asof - datetime.timedelta(days=1)).date()))
    ev = funding_history(perp, asof)
    n3 = len(ev)
    ext3 = [e for e in ev if abs(e[2]) > FUNDING_THRESHOLD]
    pos = [e for e in ext3 if e[2] > 0]
    neg = [e for e in ext3 if e[2] < 0]
    syms_ext = set(e[0] for e in ext3)
    syms_ok = set(e[0] for e in ev)
    print("  Mẫu số N = %d sự kiện funding (8h) của %d hợp đồng perp USDT" % (n3, len(syms_ok)))
    print("  Sự kiện |rate| > ngưỡng: %d/%d (%s)   (long %d / short %d)"
          % (len(ext3), n3, pct(len(ext3), n3), len(pos), len(neg)))
    print("  Hợp đồng từng chạm ngưỡng: %d/%d (%s)"
          % (len(syms_ext), len(syms_ok), pct(len(syms_ext), len(syms_ok))))
    print("  5 sự kiện cực đoan nhất:")
    for sym, ts, rate in sorted(ext3, key=lambda e: -abs(e[2]))[:5]:
        when = datetime.datetime.fromtimestamp(ts / 1000, datetime.timezone.utc)
        print("    %-16s %s  %+.4f%%" % (sym, when.strftime("%Y-%m-%d %H:%M UTC"), rate * 100))

    # ---------------- tổng hợp
    print("\n[5] Tổng hợp — x/N (y%)")
    print("  Cờ 1  biến động giá > %g%%          : %d/%d (%s)"
          % (MOVE_THRESHOLD, len(big), n1, pct(len(big), n1)))
    print("  Cờ 2  Fear & Greed cực đoan (%d ngày): %d/%d (%s)"
          % (WINDOW_DAYS, len(ext), n2, pct(len(ext), n2)))
    print("  Cờ 3  funding cực đoan (%d ngày)     : %d/%d (%s)"
          % (WINDOW_DAYS, len(ext3), n3, pct(len(ext3), n3)))

    # ---------------- nguồn thứ hai: snapshot review Google Play
    print("\n[6] Nguồn thứ hai — review Google Play (snapshot đã lưu, không tải lại được)")
    if os.path.exists(REVIEW_SNAPSHOT):
        with open(REVIEW_SNAPSHOT, encoding="utf-8") as fh:
            snap = json.load(fh)
        nrev = snap["reviews_n"]
        print("  Thu thập %s | %d app | N = %d review (loại %d review boilerplate của Google)"
              % (snap["collected_at_utc"], snap["apps"], nrev, snap["reviews_boilerplate_removed"]))
        for name in ("P1_fomo", "P2_no_stop_loss", "P3_panic_sell", "P4_no_plan",
                     "S1_stop_loss_any", "S2_chase", "S3_loss", "S4_beginner", "S5_leverage"):
            c = snap["label_counts"][name]["non_template"]
            print("    %-18s %d/%d (%s)" % (name, c, nrev, pct(c, nrev)))
    else:
        print("  (không có file %s — bỏ qua)" % os.path.basename(REVIEW_SNAPSHOT))

    if live:
        print("\n[7] ẢNH CHỤP SỐNG (KHÔNG tái lập được — số đổi mỗi giây, không dùng để chấm điểm)")
        t, st = fetch(URL_TICKER)
        if isinstance(t, list):
            u = [x for x in t if x.get("symbol", "").endswith("USDT")
                 and not any(x["symbol"].endswith(s) for s in LEVERAGED_SUFFIXES)]
            b = [x for x in u if abs(float(x["priceChangePercent"])) > MOVE_THRESHOLD]
            print("  ticker/24hr (%s): %d/%d (%s) cặp USDT đổi > %g%%"
                  % (URL_TICKER, len(b), len(u), pct(len(b), len(u)), MOVE_THRESHOLD))
        p, st2 = fetch(URL_PREMIUM)
        if isinstance(p, list):
            b = [x for x in p if abs(float(x["lastFundingRate"])) > FUNDING_THRESHOLD]
            print("  premiumIndex (%s): %d/%d (%s) hợp đồng funding > ngưỡng"
                  % (URL_PREMIUM, len(b), len(p), pct(len(b), len(p))))

    print("\n[8] HTTP status từng nguồn + nguồn bị chặn")
    for u in (URL_SPOT_INFO, URL_PERP_INFO, URL_KLINES, URL_FUNDING, URL_FNG):
        print("  HTTP %-4s %s" % (STATUS.get(u.split("?")[0], "?"), u))
    if BLOCKED:
        seen = set()
        for url, why in BLOCKED:
            key = (url.split("?")[0], why)
            if key in seen:
                continue
            seen.add(key)
            print("  - %s -> %s" % (url, why))
    else:
        print("  (không có nguồn bị chặn trong lần chạy này)")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Đếm tần suất cờ thị trường từ dữ liệu công khai.")
    ap.add_argument("--asof", default=ASOF_DEFAULT,
                    help="mốc UTC dạng YYYY-MM-DD (mặc định %s)" % ASOF_DEFAULT)
    ap.add_argument("--live", action="store_true",
                    help="thêm ảnh chụp sống (không tái lập được)")
    args = ap.parse_args()
    try:
        asof = datetime.datetime.strptime(args.asof, "%Y-%m-%d").replace(
            tzinfo=datetime.timezone.utc)
    except ValueError:
        print("--asof phải có dạng YYYY-MM-DD", file=sys.stderr)
        return 2
    return report(asof, live=args.live)


if __name__ == "__main__":
    sys.exit(main())
