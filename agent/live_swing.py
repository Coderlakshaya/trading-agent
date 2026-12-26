"""The swing traders of Market Monitor: 3 paper traders for each of the 16 markets, on daily candles, holding days to months.

  swing      buys above the highest price of the last 20 days, sells short below the lowest; out on a 10-day break the other way
  pullback   buys a sharp dip (RSI(2) below 10) while the price is above its 200-day average; out on a close above the 5-day average
  position   holds while the price is above its 100-day average and higher than 3 months ago

Decided after a finished day, traded at the next day's open. Each has a stop. They are only run forward: their history is
judged by the registered tests (research/registry.csv), so nothing here looks at old results.
"""
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import numpy as np

import live_bots as lb

ROLES = ("swing", "pullback", "position")
STOP = {"swing": 2.5, "pullback": 3.0, "position": 4.0}     # in average daily ranges


def at(date, desk, minute):
    """The moment `minute` (after midnight, session time) of a session, in UTC."""
    d = lb.DESKS[desk]
    t = datetime(date.year, date.month, date.day) + timedelta(minutes=minute, hours=-d["shift"])
    return t.replace(tzinfo=ZoneInfo(d["tz"])).astimezone(timezone.utc).isoformat()


class Days:
    def __init__(self, df):
        df = df[["Open", "High", "Low", "Close"]].dropna()
        self.date = [x.date() for x in df.index]
        self.o, self.h, self.l, self.c = (df[x].to_numpy(float) for x in ("Open", "High", "Low", "Close"))
        c = df["Close"]
        self.m5, self.m100, self.m200 = (c.rolling(n).mean().to_numpy() for n in (5, 100, 200))
        self.atr = (df["High"] - df["Low"]).rolling(14).mean().to_numpy()
        self.hi20, self.lo20 = (f.shift(1).to_numpy() for f in (df["High"].rolling(20).max(), df["Low"].rolling(20).min()))
        self.hi10, self.lo10 = (f.shift(1).to_numpy() for f in (df["High"].rolling(10).max(), df["Low"].rolling(10).min()))
        self.back = c.shift(63).to_numpy()
        step = c.diff()
        up, down = (x.ewm(alpha=0.5, adjust=False).mean() for x in (step.clip(lower=0), -step.clip(upper=0)))
        self.rsi = (100 * up / (up + down).replace(0, np.nan)).to_numpy()


def entry(role, d, i):
    c = d.c[i]
    if role == "swing":
        return 1 if c > d.hi20[i] else -1 if c < d.lo20[i] else 0
    if role == "pullback":
        return 1 if c > d.m200[i] and d.rsi[i] < 10 else 0
    on = lambda j: d.c[j] > d.m100[j] and d.c[j] > d.back[j]                       # noqa: E731
    return 1 if i and on(i) and not on(i - 1) else 0


def leave(role, d, i, way):
    c = d.c[i]
    if role == "swing":
        return c < d.lo10[i] if way > 0 else c > d.hi10[i]
    return c > d.m5[i] if role == "pullback" else c < d.m100[i]


def waiting(role, d, st):
    i, p = len(d.c) - 1, st["pos"]
    if st["pending"]:
        return "Gets out when the market opens next." if p else f"{'Buys' if st['pending'] > 0 else 'Sells short'} when the market opens next."
    if p:
        return {"swing": "In a trade. Gets out on a 10-day break the other way.", "pullback": "In a trade. Gets out on a close above the 5-day average.",
                "position": "In a trade. Holds while the price stays above its 100-day average."}[role]
    if role == "swing":
        return f"Buys after a close above {max(d.h[i - 19:i + 1]):,.2f}, sells short after one below {min(d.l[i - 19:i + 1]):,.2f}: the 20-day high and low."
    if role == "pullback":
        return ("Waits for a sharp dip. The price is above its 200-day average, so a dip would be bought." if d.c[i] > d.m200[i]
                else "Stays out: the price is below its 200-day average.")
    if d.c[i] > d.m100[i] and d.c[i] > d.back[i]:
        return "The rise it looks for began before it started. Waits for the next one."
    return "Waits for the price to rise above its 100-day average and its level of 3 months ago."


def new():
    return {"pending": 0, "pos": None}


def _close(st, sym, role, price, day, minute, why):
    desk = lb.MARKETS[sym][1]
    p, st["pos"] = st["pos"], None
    gross = p["dir"] * (price / p["entry"] - 1)
    net = gross - lb.DESKS[desk]["cost"]
    return {"type": "trade", "bot": role, "dir": p["dir"], "entry": p["entry"], "entry_time": p["time"], "exit": float(price), "exit_why": why,
            "gross": gross, "net": net, "size": p["size"], "account": net * p["size"], "t": at(day, desk, minute)}


def step(st, role, d, i, sym):
    """One finished day. An order from the day before is filled at this day's open."""
    ev, desk = [], lb.MARKETS[sym][1]
    opened, shut = lb.DESKS[desk]["open"], lb.DESKS[desk]["close"]
    want, st["pending"] = st["pending"], 0
    if want and st["pos"]:
        ev.append(_close(st, sym, role, d.o[i], d.date[i], opened, "its rule said to leave"))
    elif want:
        e, dist = float(d.o[i]), STOP[role] * float(d.atr[i - 1])
        st["pos"] = {"dir": want, "entry": e, "stop": e - want * dist, "target": None, "time": at(d.date[i], desk, opened), "size": min(1.0, lb.RISK / (dist / e))}
        ev.append({"type": "open", "bot": role, "t": st["pos"]["time"], "dir": want, "entry": e, "stop": st["pos"]["stop"], "target": None})
    p = st["pos"]
    if p:
        w = p["dir"]
        if (d.o[i] - p["stop"]) * w <= 0:
            ev.append(_close(st, sym, role, d.o[i], d.date[i], shut, "stop (gapped past it)"))
        elif ((d.l[i] if w > 0 else d.h[i]) - p["stop"]) * w <= 0:
            ev.append(_close(st, sym, role, p["stop"], d.date[i], shut, "stop"))
        elif leave(role, d, i, w):
            st["pending"] = -w
    elif d.atr[i] > 0:
        st["pending"] = entry(role, d, i)
    return ev


def advance(m, d, sym, on_event, may_open):
    """Work through the finished days since the last visit. `m` is the market's saved state."""
    s = m.setdefault("swing", {"last": d.date[-1].isoformat(), "ref": float(d.c[-1]), "bots": {}})
    for r in ROLES:
        s["bots"].setdefault(r, new())
    days = [x.isoformat() for x in d.date]
    if s["last"] in days:                                  # the feed rewrites old prices after a split or dividend: move open trades along
        k = float(d.c[days.index(s["last"])]) / s["ref"]
        for b in s["bots"].values():
            if b["pos"] and abs(k - 1) > 1e-6:
                b["pos"].update(entry=b["pos"]["entry"] * k, stop=b["pos"]["stop"] * k)
    for i in range(210, len(days)):
        if days[i] <= s["last"]:
            continue
        for r in ROLES:
            for e in step(s["bots"][r], r, d, i, sym):
                on_event(r, e)
            if not may_open(r) and not s["bots"][r]["pos"]:
                s["bots"][r]["pending"] = 0
    s.update(last=days[-1], ref=float(d.c[-1]))
    s["waiting"] = {r: waiting(r, d, s["bots"][r]) for r in ROLES}
