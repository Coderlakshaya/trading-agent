"""The breadth agents and the links agent of Market Monitor.

- breadth: 580 names in 6 markets (universe.json: Nifty 100, S&P 100, FTSE 100, DAX, CAC 40, Hang Seng, 60 most traded of the
  Nikkei 225, 25 commodity futures, 30 large cryptocurrencies). For each: price, changes, trend. For each sector and
  market: how many are bullish and how many rose. They are watched, not traded.
- links: which of the 16 main markets rose and fell together over the last year.
Index members were read in December 2026 and are not updated by themselves.
"""
import json
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

import live_finance as fin

UNIVERSE = json.loads((Path(__file__).resolve().parent / "universe.json").read_text())
DESKS = {"India": ["India"], "US": ["US"], "Europe": ["Europe (UK)", "Europe (Germany)"], "Asia": ["Asia (Japan)", "Asia (Hong Kong)"],
         "Gold and oil": ["Commodities"], "Crypto": ["Crypto"]}
N_NAMES = sum(len(v) for r in UNIVERSE.values() for v in r.values())
PERIODS = ("day", "week", "month", "year")


def row(c, every_day=False):
    """One name's figures from its daily closes (the last one may be of a day still running)."""
    week, month, year = (7, 30, 365) if every_day else (5, fin.MONTH, 252)
    r = lambda x: None if x is None else round(x, 5)                                        # noqa: E731
    d = fin.trend(c)
    return {"price": float(f"{c.iloc[-1]:.7g}"), "day": r(fin.change(c, 1)), "week": r(fin.change(c, week)), "month": r(fin.change(c, month)),
            "year": r(fin.change(c, year)), "trend": d.iloc[-1] if len(d) else None, "last": c.index[-1].date().isoformat(),
            "spark": [float(f"{x:.5g}") for x in c.iloc[-60:]]}


def breadth(rows):
    out = {"n": len(rows), "bull": sum(x["trend"] == "bull" for x in rows), "bear": sum(x["trend"] == "bear" for x in rows)}
    for p in PERIODS:
        v = [x[p] for x in rows if x[p] is not None]
        out[p] = round(float(np.mean(v)), 5) if v else None
        out[p + "_up"], out[p + "_down"] = sum(x > 0 for x in v), sum(x < 0 for x in v)
    return out


def history(c):
    """All closes there are: every day of the last 5 years, before that one a week and the last of each year.
    Returned as days since 1970 and prices."""
    c = c[~c.index.duplicated(keep="last")]
    d = pd.DatetimeIndex(c.index).tz_localize(None).normalize()
    week, year = d.to_period("W"), d.year
    keep = (d >= d[-1] - pd.Timedelta(days=5 * 366)) | np.r_[week[1:] != week[:-1], True] | np.r_[year[1:] != year[:-1], True]
    return {"d": [int(x) for x in (d[keep] - pd.Timestamp(0)).days], "c": [float(f"{x:.6g}") for x in c.to_numpy()[keep]]}


def weekly(c, weeks):
    """Closing price of each listed week (None before the name was listed)."""
    w = c.set_axis(pd.DatetimeIndex(c.index).tz_localize(None).normalize()).resample("W-FRI").last().reindex(weeks)
    return [None if np.isnan(x) else float(f"{x:.5g}") for x in w]


def refresh(old, download, is_open, now, hist=None):
    """`hist`, if given, gets two years of weekly prices for each market that was updated and has none from today. Update the markets that are open or were last read more than 6 hours ago. A name without new prices keeps its old row."""
    out = {r: old.get(r) for r in UNIVERSE if old.get(r)}
    due = [r for r in UNIVERSE if r not in out or (hist is not None and r not in hist) or now - datetime.fromisoformat(out[r]["at"]) > timedelta(hours=6)
           or any(is_open(d, now) or is_open(d, now - timedelta(minutes=60)) for d in DESKS[r])]
    if not due:
        return out
    data = download([s for r in due for g in UNIVERSE[r].values() for s in g], period="2y", interval="1d")
    for r in due:
        prev = {x["sym"]: x for x in (out.get(r) or {}).get("rows", [])}
        rows, fresh = [], 0
        for sector, names in UNIVERSE[r].items():
            for s, (name, detail) in names.items():
                c = data[s]["Close"].dropna() if s in data else []
                if len(c) > 1:
                    rows.append({"sym": s, "name": name, "sector": sector, "detail": detail, **row(c, r == "Crypto")})
                    fresh += 1
                elif s in prev:
                    rows.append(prev[s])
        if fresh and hist is not None and (hist.get(r) or {}).get("at") != now.date().isoformat():
            weeks = pd.date_range(end=pd.Timestamp(now.date()) + pd.offsets.Week(weekday=4, n=0), periods=105, freq="W-FRI")
            hist[r] = {"at": now.date().isoformat(), "weeks": [int(x) for x in (weeks - pd.Timestamp(0)).days],
                       "c": {x["sym"]: weekly(data[x["sym"]]["Close"].dropna(), weeks) for x in rows if x["sym"] in data}}
        if fresh:
            out[r] = {"at": now.isoformat(), "rows": rows, "all": breadth(rows),
                      "sectors": {g: breadth([x for x in rows if x["sector"] == g]) for g in UNIVERSE[r]}}
    return out


def links(closes):
    """Correlation of weekly changes over the last year between markets. Weekly, because the markets close at different hours."""
    w = pd.DataFrame({s: c.set_axis(pd.DatetimeIndex(c.index).tz_localize(None).normalize()).resample("W-FRI").last()
                      for s, c in closes.items()}).pct_change(fill_method=None).iloc[-52:]
    m = w.corr(min_periods=40)
    return {"syms": list(m.columns), "corr": [[None if np.isnan(x) else round(float(x), 2) for x in r] for r in m.to_numpy()], "weeks": len(w)}
