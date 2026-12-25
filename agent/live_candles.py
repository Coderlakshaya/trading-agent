"""The chart agent of Market Monitor: candles of 15 minutes, 1 hour, 4 hours and 1 day for each main market, and for every
candle the facts around it: its size against the usual, candlestick patterns, which other markets moved the same way at the
same time, and the headlines of that day. Those are things that happened together, not proven causes.
"""
import math
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta

import numpy as np
import pandas as pd

import live_bots as lb

FRAMES = {"15 min": 1, "1 hour": 4, "4 hours": 16, "1 day": 0}      # 15-minute candles in each; 0 = the whole session
SHOW = 48                   # candles kept per chart; twice that for 15 minutes, so a day of trades can be replayed
SYMS, NAMES = list(lb.MARKETS), list(lb.PATTERNS)
NEWS_DAYS, NEWS_EACH, NEWS_ROUND = 45, 4, 32


def group(b, n):
    """Join 15-minute candles into longer ones that never cross two sessions. Returns the table and the number in each."""
    key = [(s, k // n if n else 0) for s, k in zip(b.sess, b.k)]
    starts = [i for i in range(len(b)) if not i or key[i] != key[i - 1]]
    ends = starts[1:] + [len(b)]
    df = pd.DataFrame({"Open": b.o[starts], "High": [b.h[i:j].max() for i, j in zip(starts, ends)],
                       "Low": [b.l[i:j].min() for i, j in zip(starts, ends)], "Close": [b.c[j - 1] for j in ends]},
                      index=pd.DatetimeIndex([b.t[i] for i in starts]))
    # the last one is still forming if its session goes on and it is not full yet
    forming = b.left[-1] > 0 and (not n or ends[-1] - starts[-1] < n)
    return df, [b.t[j - 1] + lb.BAR for j in ends], forming


def together(sym, bars, stamps, start, end):
    """Markets that moved the same way in the same minutes by at least their usual amount, strongest first."""
    def move(s):
        b, t = bars[s], stamps[s]
        i, j = np.searchsorted(t, start.timestamp()), np.searchsorted(t, end.timestamp()) - 1
        need = (end - start) / lb.BAR / 2
        if j < i or j - i + 1 < need:
            return None
        return b.c[j] / b.o[i] - 1, b.usual * math.sqrt(j - i + 1)
    me = move(sym)
    if not me or not me[0]:
        return []
    out = []
    for s in bars:
        m = move(s) if s != sym else None
        if m and m[0] * me[0] > 0 and m[1] > 0 and abs(m[0]) >= m[1]:
            out.append((abs(m[0]) / m[1], [SYMS.index(s), round(m[0], 5)]))
    return [x for _, x in sorted(out, key=lambda x: -x[0])[:4]]


def build(bars, old=None):
    """{symbol: {frame: {trend, change, candles: [minute, o, h, l, c, size, patterns, together, session date]}}}; the last candle may still be forming."""
    out = dict(old or {})
    for b in bars.values():
        b.usual = float(np.nanstd(b.c / b.o - 1))
    stamps = {s: np.array([t.timestamp() for t in b.t]) for s, b in bars.items()}
    for s, b in bars.items():
        out[s] = {}
        for name, n in FRAMES.items():
            df, ends, forming = group(b, n)
            g = lb.Bars(df, s)
            g.k[:] = 99                                    # here a pattern may span two sessions
            last, usual = len(g) - 1, float(np.nanstd(g.c / g.o - 1))
            fast, slow = (20, 50) if name == "4 hours" else (50, 200)       # 60 days hold too few 4-hour candles for 200
            c = df["Close"]
            a, z = c.rolling(fast).mean().iloc[-1], c.rolling(slow).mean().iloc[-1]
            trend = None if name == "1 day" or math.isnan(z) else "bull" if g.c[-1] > a > z else "bear" if g.c[-1] < a < z else "sideways"
            rows = []
            for i in range(max(0, last + 1 - SHOW * (2 if n == 1 else 1)), last + 1):
                pats = [] if forming and i == last else [NAMES.index(p) for p in lb.patterns(g, i)]
                r = g.c[i] / g.o[i] - 1
                rows.append([int(g.t[i].timestamp() // 60), *(float(f"{x[i]:.7g}") for x in (g.o, g.h, g.l, g.c)),
                             round(abs(r) / usual, 1) if usual else 0, pats, together(s, bars, stamps, g.t[i], ends[i]), str(g.sess[i])])
            out[s][name] = {"trend": trend, "change": round(float(b.c[-1] / b.c[-1 - n] - 1), 5) if n else None, "forming": forming, "candles": rows}
    return out


def news(store, bars, rss, now):
    """Fill {symbol: {date: headlines}} for the last weeks, newest first, a few lookups per round; today again every hour."""
    store = {s: dict(store.get(s, {})) for s in SYMS}
    oldest, jobs = (now - timedelta(days=NEWS_DAYS)).date().isoformat(), []
    for s, b in bars.items():
        days = sorted(set(b.sess), reverse=True)
        store[s] = {d: v for d, v in store[s].items() if d >= oldest}
        for k, d in enumerate(x for x in days if x >= oldest):
            e = store[s].get(d)
            current = k == 0 and now.date().isoformat() <= d
            if e is None or (not e["items"] and e["tries"] < 2) or (current and now.isoformat() > e["again"]):
                jobs.append((k, s, d))
    jobs = sorted(jobs)[:NEWS_ROUND]

    def look(job):
        _, s, d = job
        after = pd.Timestamp(d)
        q = f"{lb.MARKETS[s][2]} after:{d} before:{(after + timedelta(days=1)).date()}"
        return rss(q, lb.MARKETS[s][3], NEWS_EACH, when=None)
    with ThreadPoolExecutor(4) as pool:
        for (_, s, d), items in zip(jobs, pool.map(look, jobs)):
            prev = store[s].get(d) or {"items": [], "tries": 0}
            store[s][d] = {"items": items or prev["items"], "tries": prev["tries"] + 1, "again": (now + timedelta(hours=1)).isoformat()}
    return store
