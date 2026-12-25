"""The IPO agent of Market Monitor: main-board and SME issues on NSE, official demand, and what past issues did.

- now:  issues that are open, announced, or closed and waiting to list, with price, lot, demand and the company's report
- past: main-board issues listed in the last two years: demand, and the price on the first day and a month later
Demand is how many times the shares on offer were asked for, as NSE publishes it. Grey market premiums are left out on
purpose: they are unofficial, and SEBI warned investors about them on 23 November 2026.
Descriptive only: none of it is a recommendation.

    python agent/live_ipo.py      # rebuild agent/ipo_past.json, the starting record
"""
import json
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path

SEED = Path(__file__).with_name("ipo_past.json")
API = "https://www.nseindia.com/api/"
YEARS, MONTH = 2, 21        # length of the record; trading days in a month
PER_ROUND = 15              # past issues looked up at most in one go


def session():
    import requests
    s = requests.Session()
    s.headers.update({"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/130 Safari/537.36",
                      "Referer": "https://www.nseindia.com/market-data/all-upcoming-issues-ipo"})
    s.get("https://www.nseindia.com/market-data/all-upcoming-issues-ipo", timeout=15)

    def get(path):
        r = s.get(API + path, timeout=20)
        r.raise_for_status()
        return r.json()
    return get


def day(text):
    try:
        return datetime.strptime((text or "").strip().title(), "%d-%b-%Y").date()
    except ValueError:
        return None


def numbers(text):
    return [float(x.replace(",", "")) for x in re.findall(r"\d[\d,]*\.?\d*", text or "")]


def demand(detail):
    """{all, big, wealthy, small}: times the shares on offer were asked for; {} before bidding starts."""
    out = {}
    for b in detail.get("bidDetails") or []:
        n, c = numbers(str(b.get("noOfTime") or "")), b.get("category") or ""
        key = {"1": "big", "2": "wealthy", "3": "small"}.get(str(b.get("srNo"))) or ("all" if c == "Total" else None)
        if key and n:
            out[key] = round(n[0], 2)
    return out if out.get("all") else {}


def facts(detail):
    """Lot size and the link to the company's report."""
    v = {x.get("title"): x.get("value") or "" for x in (detail.get("issueInfo") or {}).get("dataList") or []}
    lot, report = numbers(v.get("Bid Lot")), v.get("Red Herring Prospectus", "").strip()
    least = numbers(v.get("Minimum Order Quantity"))
    return {"lot": int(lot[0]) if lot else None, "least": int(least[0]) if least else int(lot[0]) if lot else None,
            "report": report if re.fullmatch(r"https://nsearchives\.nseindia\.com/\S+", report) else None}


def look(get, symbol, series):
    return get(f"ipo-detail?symbol={symbol}&series={series}")


def current(get, past, today):
    """Issues that are open, announced, or closed in the last 12 days and not listed yet."""
    out = {}
    for status, path in (("open", "ipo-current-issue"), ("upcoming", "all-upcoming-issues?category=ipo")):
        for x in get(path) or []:
            if x.get("symbol") and x["symbol"] not in out:
                out[x["symbol"]] = {"sym": x["symbol"], "name": x.get("companyName") or x["symbol"], "opens": x.get("issueStartDate", ""),
                                    "closes": x.get("issueEndDate", ""), "price": x.get("issuePrice") or "", "status": status, "sme": x.get("series") == "SME"}
    for x in past:
        end = day(x.get("ipoEndDate"))
        if x.get("securityType") in ("Equity", "SME") and end and end <= today and today - end < timedelta(days=12) and not day(x.get("listingDate")):
            out.setdefault(x["symbol"], {"sym": x["symbol"], "name": x["company"], "opens": x["ipoStartDate"].title(), "closes": x["ipoEndDate"].title(),
                                         "price": x.get("priceRange") or "", "status": "waiting to list", "sme": x["securityType"] == "SME"})
    for x in out.values():
        try:
            d = look(get, x["sym"], "SME" if x["sme"] else "EQ")
            x.update(facts(d), demand=demand(d))
        except Exception as e:                              # the issue is still worth listing without its details
            print("IPO details failed:", x["sym"], type(e).__name__)
        top = numbers(re.sub(r"Rs\.?", "", x["price"]))
        x["min"] = round(top[-1] * x["least"]) if top and x.get("least") else None
    return sorted(out.values(), key=lambda x: (["open", "upcoming", "waiting to list"].index(x["status"]), day(x["opens"]) or today))


def result(h, price, listed):
    """(first price, first close, close a month later) against the issue price; None if the price record does not fit.
    The feed divides old prices by later splits, so they are multiplied back."""
    h = h.dropna(subset=["Close"])
    if h.empty or h.index[0].date() != listed:
        return None
    k = float(h["Stock Splits"].replace(0, 1).prod()) if "Stock Splits" in h else 1.0
    a, b = float(h["Open"].iloc[0]) * k / price - 1, float(h["Close"].iloc[0]) * k / price - 1
    if min(a, b) < -0.6:                                    # a split the feed did not record properly, not a real fall
        return None
    return round(a, 4), round(b, 4), round(float(h["Close"].iloc[MONTH]) * k / price - 1, 4) if len(h) > MONTH else None


def record(get, past, old, prices, today, most=PER_ROUND):
    """Adds newly listed issues to `old` ({symbol: row}) and fills in the month that has since passed."""
    out = {s: r for s, r in old.items() if (today - datetime.fromisoformat(r["listed"]).date()).days <= 366 * YEARS}
    todo = []
    for x in past:
        t, p = day(x.get("listingDate")), numbers(x.get("issuePrice"))
        if x.get("securityType") != "Equity" or not t or not p or not 0 < (today - t).days <= 365 * YEARS:
            continue
        r = out.get(x["symbol"])
        if not r or (r.get("open") is not None and r["month"] is None and (today - t).days > 35) or (r.get("open") is None and (today - t).days < 10):
            todo.append((x["symbol"], x["company"], t, p[-1]))
    todo = todo[:most]
    if not todo:
        return out
    got = prices([s for s, *_ in todo], min(t for _, _, t, _ in todo))

    def one(job):
        s, name, t, p = job
        d = (out.get(s) or {}).get("demand")
        if not d:
            try:
                d = demand(look(get, s, "EQ"))
            except Exception as e:
                print("IPO demand failed:", s, type(e).__name__)
                return None                                 # tried again next time
        o = result(got[s], p, t) if s in got else None
        return s, {"name": name, "listed": t.isoformat(), "price": p, "demand": d, **dict(zip(("open", "close", "month"), o or (None,) * 3))}
    with ThreadPoolExecutor(3) as pool:
        out.update(r for r in pool.map(one, todo) if r)
    return out


def prices(symbols, start):
    import yfinance as yf
    d = yf.download([s + ".NS" for s in symbols], start=start - timedelta(days=3), auto_adjust=False, actions=True, group_by="ticker", threads=4, progress=False)
    return {s: d[s + ".NS"] for s in symbols if s + ".NS" in d.columns.get_level_values(0)}


def refresh(old, now, get=None, prices=prices, most=PER_ROUND):
    get = get or session()
    today = now.date()
    past = get("public-past-issues") or []
    seen = (old or {}).get("past") or (json.loads(SEED.read_text()) if SEED.exists() else {})
    try:
        seen = record(get, past, seen, prices, today, most)
    except Exception as e:                                  # the older record stays
        print("IPO record failed:", type(e).__name__, e)
    return {"at": now.isoformat(), "now": current(get, past, today), "past": seen}


if __name__ == "__main__":
    from datetime import timezone
    d = refresh({"past": {"-": {"listed": "2000-01-01"}}}, datetime.now(timezone.utc), most=1000)
    SEED.write_text(json.dumps(d["past"], separators=(",", ":"), sort_keys=True) + "\n")
    print(len(d["past"]), "past issues,", sum(r["open"] is not None for r in d["past"].values()), "with prices,", sum(bool(r["demand"]) for r in d["past"].values()), "with demand")
