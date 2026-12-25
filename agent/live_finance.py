"""The finance agent and the IPO agent of the live practice floor.

- topics:   headlines on banks, big companies, new technology, growing industries, central banks and mutual funds (Google News)
- sectors:  which industries really rose or fell over a month and a year (prices, not opinions)
- ipos:     open and upcoming Indian IPOs from the NSE website
- odds:     how often a market was higher a month later when its trend looked like today, against a normal day
Descriptive only: none of it is a recommendation, and headlines are shown, not interpreted.
"""
from datetime import datetime

import numpy as np
import pandas as pd

TOPICS = [  # heading, news search, region
    ("Banks in India", "bank results RBI HDFC ICICI SBI loans", "IN"), ("Banks worldwide", "global banks earnings JPMorgan HSBC", "US"),
    ("Indian companies", "quarterly results profit loss Indian companies", "IN"), ("Global companies", "multinational company earnings profit loss", "US"),
    ("New technology", "new technology breakthrough AI chips industry impact", "US"), ("Growing industries", "fastest growing sector industry demand India", "IN"),
    ("RBI and Indian economy", "RBI rupee inflation GDP India economy", "IN"), ("Fed and world economy", "Federal Reserve inflation global economy", "US"),
    ("Mutual funds", "mutual fund SIP inflows AMFI", "IN"), ("IPO news", "IPO subscription listing NSE BSE", "IN"),
]
MONTH = 21                  # trading days


def topics(rss):
    out = []
    for name, q, region in TOPICS:
        items = rss(q, region, 3)
        if items:
            out.append({"topic": name, "items": items})
    return out


def ipos():
    """[{name, opens, closes, price, kind}] of IPOs that are open or announced on NSE."""
    import requests
    s = requests.Session()
    s.headers["User-Agent"] = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/130 Safari/537.36"
    s.get("https://www.nseindia.com/market-data/all-upcoming-issues-ipo", timeout=15)
    out = {}
    for status, u in (("open", "ipo-current-issue"), ("upcoming", "all-upcoming-issues?category=ipo")):
        r = s.get(f"https://www.nseindia.com/api/{u}", timeout=15)
        r.raise_for_status()
        for x in r.json() or []:
            name = x.get("companyName")
            if name and name not in out:
                out[name] = {"name": name, "opens": x.get("issueStartDate", ""), "closes": x.get("issueEndDate", ""),
                             "price": x.get("issuePrice") or "", "status": status,
                             "kind": "small company (SME)" if x.get("series") == "SME" else "main board"}
    def day(x):
        try:
            return datetime.strptime(x["opens"], "%d-%b-%Y")
        except ValueError:
            return datetime.max
    return sorted(out.values(), key=day)


def change(c, n):
    return float(c.iloc[-1] / c.iloc[-1 - n] - 1) if len(c) > n else None


def trend(c):
    """bull, bear or sideways for every day: price against its 50- and 200-day averages, using that day and earlier."""
    a, z = c.rolling(50).mean(), c.rolling(200).mean()
    return pd.Series(np.where((c > a) & (a > z), "bull", np.where((c < a) & (a < z), "bear", "sideways")), index=c.index)[z.notna()]


def long_view(c, every_day=False):
    """Changes, daily trend with its recent history, and the measured odds, from daily closes of finished days.
    `every_day`: the market has no weekends (crypto), so a week, month and year are 7, 30 and 365 candles."""
    week, month, year = (7, 30, 365) if every_day else (5, MONTH, 252)
    d = trend(c)
    if d.empty:
        return {}
    now = d.iloc[-1]
    same = (d[::-1] == now).cumprod().sum()                      # how many days the current trend has lasted
    later = (c.shift(-month) / c - 1).reindex(d.index).dropna()
    like = later[d.reindex(later.index) == now]
    odds = None
    if len(like) >= 10 * month:                                  # at least about 10 separate months
        odds = {"up": float((like > 0).mean()), "normal": float((later > 0).mean()), "avg": float(like.mean()),
                "worst": float(like.min()), "months": int(len(like) // month), "years": round(len(c) / year)}
    return {"day_dir": now, "day_since": d.index[-int(same)].date().isoformat(), "strip": list(d.iloc[-60:]),
            "chg": {"1 week": change(c, week), "1 month": change(c, month), "1 year": change(c, year)}, "odds": odds}


def sectors(download, watch):
    """Month and year change of the India and US sector indices, strongest month first."""
    pick = [(s, n, g) for s, n, g, _ in watch if g in ("India sectors", "US sectors")]
    data = download([s for s, _, _ in pick], period="2y", interval="1d")
    rows = [{"name": n, "where": g.split()[0], "month": change(data[s]["Close"].dropna(), MONTH), "year": change(data[s]["Close"].dropna(), 252)}
            for s, n, g in pick if s in data]
    return sorted((r for r in rows if r["month"] is not None), key=lambda r: -r["month"])
