"""Chụp ảnh chụp số liệu thị trường THẬT từ API công khai — nhóm Blue · CP3.

Chỉ dùng thư viện chuẩn của Python (urllib + json). Chạy lại được, không cần API key.

    python data/fetch_snapshot.py              # ghi data/market_snapshot_cp3.json
    python data/fetch_snapshot.py --print      # chỉ in ra màn hình, không ghi file

Nguồn (API công khai, không cần tài khoản):
  * Binance 24h ticker : https://api.binance.com/api/v3/ticker/24hr?symbol=<COIN>USDT
  * Binance funding    : https://fapi.binance.com/fapi/v1/premiumIndex?symbol=<COIN>USDT
  * Alternative.me F&G : https://api.alternative.me/fng/?limit=1

Ghi ra: 1 file JSON nhỏ (mỗi coin 1 dòng) + giờ lấy (UTC) + URL nguồn, để câu thử
`source=data_that` trong eval/benchmark.csv truy vết được về đúng thời điểm.
"""
import datetime
import json
import os
import sys
import urllib.error
import urllib.request

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "market_snapshot_cp3.json")

COINS = ["BTC", "ETH", "SOL", "BNB", "XRP", "DOGE"]
URL_TICKER = "https://api.binance.com/api/v3/ticker/24hr?symbol=%s"
URL_FUNDING = "https://fapi.binance.com/fapi/v1/premiumIndex?symbol=%s"
URL_KLINES = "https://api.binance.com/api/v3/klines?symbol=%s&interval=1d&limit=30"
URL_FNG = "https://api.alternative.me/fng/?limit=1"


def get_json(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": "nexus-gatekeeper/1.0 (hackathon)"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def snap_coin(coin):
    symbol = coin + "USDT"
    row = {"coin": coin, "symbol": symbol}
    try:
        t = get_json(URL_TICKER % symbol)
        row["change_24h"] = float(t["priceChangePercent"])
        row["last_price"] = float(t["lastPrice"])
    except Exception as e:
        row["change_24h"] = None
        row["error_ticker"] = repr(e)
    try:
        f = get_json(URL_FUNDING % symbol)
        # Binance trả funding dạng phần trăm mỗi 8 giờ → nhân 100 để ra % (thang cờ 3 ở spec §7).
        row["funding_pct"] = float(f["lastFundingRate"]) * 100.0
    except Exception as e:
        row["funding_pct"] = None
        row["error_funding"] = repr(e)
    try:
        k = get_json(URL_KLINES % symbol)
        closes = [float(x[4]) for x in k]
        row["days"] = len(closes)
        row["close_first"] = closes[0]
        row["close_last"] = closes[-1]
    except Exception as e:
        row["days"] = None
        row["error_klines"] = repr(e)
    return row


def main(argv):
    now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()
    fng = None
    try:
        g = get_json(URL_FNG)
        fng = {"value": int(g["data"][0]["value"]), "label": g["data"][0]["value_classification"]}
    except Exception as e:
        fng = {"error": repr(e)}
    rows = [snap_coin(c) for c in COINS]
    doc = {
        "captured_at_utc": now,
        "fear_and_greed": fng,
        "sources": {
            "ticker_24h": URL_TICKER % "<COIN>USDT",
            "funding": URL_FUNDING % "<COIN>USDT",
            "klines_30d": URL_KLINES % "<COIN>USDT",
            "fear_and_greed": URL_FNG,
        },
        "rows": rows,
    }
    text = json.dumps(doc, ensure_ascii=False, indent=2)
    if "--print" in argv:
        print(text)
    else:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print("Đã ghi %s (%d dòng)" % (os.path.relpath(OUT, ROOT), len(rows)))
    for r in rows:
        print("  %-5s 24h=%s funding=%s days=%s" % (
            r["coin"], r.get("change_24h"), r.get("funding_pct"), r.get("days")))
    print("  Fear&Greed:", fng)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
