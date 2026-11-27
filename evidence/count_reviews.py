#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đếm hành vi pain trong review công khai Google Play (app crypto) — chỉ thư viện chuẩn.

Mục đích: `evidence/data-mining.md` — nguồn "đào data" thứ hai (nguồn thứ nhất là
đếm tần suất cờ thị trường bằng `evidence/count_market.py`).

CHẠY LẠI CHO CÙNG SỐ:
  * Danh sách 46 app **ghim cứng** trong file này (PACKAGES) — không đổi theo thời gian.
  * Nguồn: trang app Google Play, tham số `showAllReviews=true` — Google trả về
    ~20 review đầu mỗi app trong blob `AF_initDataCallback({key: 'ds:10', ...})`.
    Google **chặn phân trang** (POST /store/getreviews → HTTP 400; batchexecute → PlayDataError),
    nên 1 lần chạy chỉ lấy được trang đầu — giống hệt cách lấy lúc thu thập.
  * Nhãn: bộ regex **ghim cứng** (LABELS) — viết trước, không chỉnh sau khi xem kết quả.
  * Mẫu số N = số review còn lại sau khi loại (1) boilerplate của Google và
    (2) nhóm review "template" lặp lại giữa nhiều app (near-duplicate, ngưỡng 0.75).
  * Vì nguồn là web sống, review MỚI có thể xuất hiện → số lần chạy sau có thể
    lệch nhỏ so với lần thu thập gốc (ghi trong `evidence/data-mining.md`).

Dùng:
  python evidence/count_reviews.py            # tải mạng, in bảng x/N + ví dụ
  python evidence/count_reviews.py --json     # thêm JSON tóm tắt (để dán vào báo cáo)
"""
import argparse
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ------------------------------------------------------------------ nguồn
USER_AGENT = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36")
URL_TMPL = "https://play.google.com/store/apps/details?id=%s&hl=en&gl=US&showAllReviews=true"
TIMEOUT = 30

# 46 app: sàn giao dịch + app theo dõi/bot chứng khoán giao dịch (nguồn: trang Google Play,
# xếp theo danh mục "Crypto / Trading" của cửa hàng Play, xem 28/11/2026).
PACKAGES = [
    "ai.profit.chart", "com.altrady", "com.binance.dev", "com.binance.us",
    "com.bitcoin.mwallet", "com.bitget.exchange", "com.bitsgap.pwa", "com.btcc.hy",
    "com.coinbase.android", "com.coingecko.coingeckoapp", "com.coinmarketcap.android",
    "com.coinrule.crypto_app_currency_stocks_shares_defi_trading_investing_auto_trade_bot_automated_coinrule",
    "com.coinstats.crypto.portfolio", "com.cornix", "com.crypto.exchange",
    "com.cryptohopper_mobile", "com.cryptoo.signals.ultimate", "com.cryptorank",
    "com.cryptosignals.ap.android", "com.elontrade.utrading", "com.gateio.gateio",
    "com.gemini.android.app", "com.golden1team.goldenapp", "com.kraken.invest.app",
    "com.kryptoskatt.android", "com.mexcpro.client", "com.okinc.okex.gp",
    "com.procryptosignals", "com.tradebot.app", "com.trademind.graphixthemes",
    "com.tradesanta", "com.tradinggain.app", "com.tradingview.tradingviewapp",
    "com.tradoku.fortune_traders", "com.wallet.crypto.trustapp",
    "com.whale.crypto.signals", "com.wundertrading.android", "io.blockpit.mobile",
    "io.cex.app.prod", "io.cointracker.android", "io.metamask", "io.sindex",
    "io.threecommas.client.global", "pro.aicryptosignals.ai", "pro.bingbon.app",
    "pro.xcryptoapp.xcrypto",
]

# Boilerplate do Google chèn vào mọi app (không phải lời đánh giá thật).
BOILER = re.compile(r"you can write reviews for anything you.?ve purchased or rented from google play", re.I)

# ------------------------------------------------------------------ nhãn (ghim cứng)
# P1..P4: pain lõi trong `evidence/summary.md`.  S1..S5: dấu hiệu liên quan.
# LƯU Ý: "chase" phải có ranh giới chữ TRƯỚC — "purchase" kết thúc bằng "chase" (false positive).
LABELS = {
    "P1_fomo": re.compile(r"\bfomo\b|fear of missing(?: out)?|missing out on|afraid of missing", re.I),
    "P2_no_stop_loss": re.compile(
        r"(?:no|not|without|didn'?t|did not|cannot|can'?t|never|forgot to|unable to|"
        r"don'?t|doesn'?t)\s+(?:a\s+|any\s+|my\s+|the\s+|proper\s+|personal\s+|per\s+\w+\s+)*"
        r"(?:stop[\s-]?loss(?:es| order| level| point| value)?|sl)\b|don'?t have stop[\s-]?loss|"
        r"stop[\s-]?loss(?:es)?\s+(?:other than|only)", re.I),
    "P3_panic_sell": re.compile(
        r"panic(?:k|ked|ing)?\s+(?:sell|sold|selling|dump|liquidat)|"
        r"sell(?:ed|ing)?\s+in\s+panic|dumped\s+out", re.I),
    "P4_no_plan": re.compile(
        r"(?:no|without|didn'?t|did not|never)\s+(?:an?\s+)?(?:exit\s+|trade\s+|trading\s+|entry\s+)?"
        r"(?:plan|strategy)(?:\s+(?:in\s+advance|ahead|before))?|"
        r"no\s+(?:exit|trade|trading)\s+plan|without\s+(?:an?\s+)?exit", re.I),
    "S1_stop_loss_any": re.compile(r"stop[\s-]?loss", re.I),
    "S2_chase": re.compile(r"(?<!pur)\bchas(?:e|ed|ing)\b", re.I),
    "S3_loss": re.compile(r"\bloss(?:es|ing)?\b|\blost\s+(?:money|\$|usd|money)\b|lose\s+money", re.I),
    "S4_beginner": re.compile(r"\bbeginners?\b|\bnewbies?\b|first time", re.I),
    "S5_leverage": re.compile(r"\bleverage|\bmargin\b|\bfutures\b", re.I),
}

# Từ khóa app hay lặp trong review -> chuẩn hoá thành "APP" khi so trùng near-duplicate.
_APP_WORDS = ["binance", "coinbase", "okx", "mexc", "gemini", "cex", "bitget", "crypto", "kraken",
              "gate", "bingx", "btcc", "wundertrading", "tradesanta", "utrading", "cornix", "bitsgap",
              "cryptohopper", "threecommas", "altrady", "sindex", "tradinggain", "signals", "profit",
              "golden", "trademind", "tradoku", "whale", "blockpit", "kryptoskatt", "cointracker",
              "coinmarketcap", "coingecko", "coinstats", "cryptorank", "trust", "metamask", "bitcoin"]


def get(url):
    """GET một trang. → (http_status, bytes)"""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT,
                                               "Accept-Language": "en-US,en;q=0.9"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()
    except Exception:
        return None, b""


def reviews_of(html):
    """Rút review từ blob ds:10 của trang app Google Play. → list dict."""
    m = re.search(r"AF_initDataCallback\(\{key: 'ds:10', hash: '[^']*', data:(\[.*?\]), sideChannel",
                  html, re.S)
    if not m:
        return []
    try:
        rows = json.loads(m.group(1))[0] or []
    except ValueError:
        return []
    out = []
    for r in rows:
        try:
            out.append({"author": r[1][0], "rating": r[2], "text": r[4],
                        "ts": r[5][0], "likes": r[6]})
        except (IndexError, TypeError):
            continue
    return out


def collect(pkg):
    """→ (pkg, status, rows)."""
    code, raw = get(URL_TMPL % pkg)
    rows = reviews_of(raw.decode("utf-8", "replace")) if code == 200 else []
    return pkg, code, rows


def norm_text(t, pkg):
    t = t.lower()
    t = re.sub(r"\b%s\b" % re.escape(pkg.split(".")[-1]), "APP", t)
    for name in _APP_WORDS:
        t = re.sub(r"\b%s\b" % name, "APP", t)
    t = re.sub(r"[^a-z0-9 ]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def template_rows(data):
    """Các review trùng lặp giữa nhiều app (template marketing/giả) — trả set (pkg, idx)."""
    groups = defaultdict(list)
    for pkg, rows in data.items():
        for i, r in enumerate(rows):
            groups[norm_text(r["text"], pkg)].append((pkg, i))
    texts = list(groups.keys())
    used = [False] * len(texts)
    out = set()
    for i in range(len(texts)):
        if used[i] or len(texts[i]) < 60:
            continue
        used[i] = True
        family = [i]
        for j in range(i + 1, len(texts)):
            if used[j]:
                continue
            if SequenceMatcher(None, texts[i], texts[j]).ratio() >= 0.75:
                used[j] = True
                family.append(j)
        pkgs = set()
        for j in family:
            pkgs.update(p for p, _ in groups[texts[j]])
        if len(pkgs) >= 2:
            for j in family:
                out.update(groups[texts[j]])
    return out


def main():
    ap = argparse.ArgumentParser(description="Đếm nhãn pain trong review Google Play (app crypto).")
    ap.add_argument("--json", action="store_true", help="in thêm JSON tóm tắt")
    args = ap.parse_args()

    print("=" * 78)
    print("ĐẾM NHÃN PAIN TRONG REVIEW GOOGLE PLAY — %d app, nguồn công khai" % len(PACKAGES))
    print("=" * 78)
    print("Nguồn: %s" % (URL_TMPL % "<package>"))

    with ThreadPoolExecutor(max_workers=8) as pool:
        fetched = list(pool.map(collect, PACKAGES))

    data, blocked, raw_total = {}, [], 0
    for pkg, code, rows in fetched:
        if code != 200 or not rows:
            blocked.append((pkg, code))
            continue
        raw_total += len(rows)
        keep = [r for r in rows if not BOILER.search(r["text"])]
        if keep:
            data[pkg] = keep
    boiler_removed = raw_total - sum(len(v) for v in data.values())

    tmpl = template_rows(data)
    total = sum(len(v) for v in data.values())
    n = total - len(tmpl)

    print("\n[1] Tập mẫu")
    print("  App lấy được review: %d/%d" % (len(data), len(PACKAGES)))
    print("  Review thô: %d | loại boilerplate Google: %d | còn lại: %d" % (raw_total, boiler_removed, total))
    print("  Review thuộc nhóm template lặp giữa nhiều app: %d (%.2f%%)" % (len(tmpl), 100.0 * len(tmpl) / total))
    print("  Mẫu số N (không tính template) = %d" % n)
    if blocked:
        print("  Nguồn bị chặn / không có review: %s" % ", ".join("%s (HTTP %s)" % b for b in blocked))

    print("\n[2] Kết quả — x/N (%%) trên N = %d review" % n)
    counts = {}
    for name, pat in LABELS.items():
        hit = [(pkg, i, r) for pkg, rows in data.items() for i, r in enumerate(rows)
               if (pkg, i) not in tmpl and pat.search(r["text"])]
        counts[name] = len(hit)
        print("  %-18s %4d/%d (%5.2f%%)" % (name, len(hit), n, 100.0 * len(hit) / n))

    print("\n[3] Ví dụ (mã dòng = package#index trong file review gốc)")
    shown = {}
    for name, pat in LABELS.items():
        picks = []
        for pkg, rows in data.items():
            for i, r in enumerate(rows):
                if (pkg, i) in tmpl or not pat.search(r["text"]):
                    continue
                picks.append((pkg, i, r))
        for pkg, i, r in picks[:2]:
            d = datetime.datetime.fromtimestamp(r["ts"], datetime.timezone.utc).strftime("%Y-%m-%d")
            txt = re.sub(r"\s+", " ", r["text"]).strip()
            print("  [%s#%02d | %s | %s★] %s" % (pkg, i, d, r["rating"], txt[:220]))
            shown[(pkg, i)] = name

    if args.json:
        summary = {
            "apps_requested": len(PACKAGES),
            "apps_ok": len(data),
            "reviews_raw": raw_total,
            "reviews_boilerplate_removed": boiler_removed,
            "reviews_after_boilerplate": total,
            "template_rows": len(tmpl),
            "N": n,
            "label_counts": counts,
            "source": URL_TMPL % "<package>",
        }
        print("\n[4] JSON")
        print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
