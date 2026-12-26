"""The watching agents and the intraday traders of Market Monitor, 8 for each of 16 markets. Rules only, no orders, no real money.
Swing traders are in live_swing.py, futures and options in live_fno.py, the research agents in live_research.py.

Per market, on closed 15-minute candles:
  direction   bull, bear or sideways, from where the price is against its 50- and 200-candle averages
  candles     spots 8 classic candlestick patterns and later writes down what really happened in the next hour
  moves       spots unusually large candles; the orchestrator then looks up what the news said at that time
  breakout, dip, trend   three intraday paper traders (in and out on the same day)
  lasthour    joins the day's direction for the last hour before the close
  quick       short trades with the market's direction, at most an hour, only when the target is 3 times the fees or more
  scalp       retired on 26 December 2026: its target could be smaller than the fees, so it could not win (29 trades, none won)

A decision on a candle uses only that candle and earlier ones; a trade enters at the NEXT candle's open.
The same code runs live and on the last 60 days of history (`study`), so the two can be compared.
Rules and limits: docs/LIVE_FLOOR.md
"""
import math
from datetime import datetime, timedelta, timezone
from statistics import NormalDist
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

UTC = timezone.utc
BAR = timedelta(minutes=15)
HOLD = 4                    # candles after a pattern that its outcome is measured over (1 hour)
MAX_TRADES = {"breakout": 2, "dip": 2, "trend": 2, "lasthour": 1, "quick": 6, "scalp": 10}      # per session
QUICK_FEES = 3              # a quick trade must aim for this many times its costs
RISK = 0.0025               # share of the practice account lost if a stop is hit
TRADERS = ("breakout", "dip", "trend", "lasthour", "quick", "scalp")
RETIRED = {"scalp"}         # takes no new live trades; its record stays
ROLES = ("direction", "candles", "moves") + TRADERS

# desk: time zone, open, close (minutes after midnight, in session time), hours added to get session time,
#       feed delay in minutes, assumed cost of a round trip (fees, taxes, slippage)
DESKS = {
    "India": dict(tz="Asia/Kolkata", open=555, close=930, shift=0, delay=16, cost=0.0006),
    "Asia (Japan)": dict(tz="Asia/Tokyo", open=540, close=930, shift=0, delay=21, cost=0.0006),
    "Asia (Hong Kong)": dict(tz="Asia/Hong_Kong", open=570, close=960, shift=0, delay=16, cost=0.0006),
    "Europe (UK)": dict(tz="Europe/London", open=480, close=990, shift=0, delay=21, cost=0.0006),
    "Europe (Germany)": dict(tz="Europe/Berlin", open=540, close=1050, shift=0, delay=21, cost=0.0006),
    "US": dict(tz="America/New_York", open=570, close=960, shift=0, delay=2, cost=0.0004),
    # futures trade 18:00 to 17:00 New York time: adding 6 hours puts one session inside one date
    "Commodities": dict(tz="America/New_York", open=0, close=1380, shift=6, delay=12, cost=0.0004),
    "Crypto": dict(tz="UTC", open=0, close=1440, shift=0, delay=2, cost=0.0020),
}
MARKETS = {  # symbol: (name, desk, news search, news region)
    "^NSEI": ("Nifty 50", "India", "Nifty Sensex today", "IN"),
    "^NSEBANK": ("Bank Nifty", "India", "Bank Nifty banking stocks", "IN"),
    "RELIANCE.NS": ("Reliance", "India", "Reliance Industries shares", "IN"),
    "HDFCBANK.NS": ("HDFC Bank", "India", "HDFC Bank shares", "IN"),
    "^N225": ("Nikkei 225", "Asia (Japan)", "Nikkei Japan stocks", "US"),
    "^HSI": ("Hang Seng", "Asia (Hong Kong)", "Hang Seng Hong Kong stocks", "US"),
    "^FTSE": ("FTSE 100", "Europe (UK)", "FTSE 100", "US"),
    "^GDAXI": ("DAX", "Europe (Germany)", "DAX German stocks", "US"),
    "SPY": ("S&P 500 (SPY)", "US", "Wall Street S&P 500", "US"),
    "QQQ": ("Nasdaq 100 (QQQ)", "US", "Nasdaq tech stocks", "US"),
    "AAPL": ("Apple", "US", "Apple stock", "US"),
    "NVDA": ("Nvidia", "US", "Nvidia stock", "US"),
    "GC=F": ("Gold", "Commodities", "gold price", "US"),
    "CL=F": ("Crude oil", "Commodities", "oil price OPEC", "US"),
    "BTC-USD": ("Bitcoin", "Crypto", "bitcoin price", "US"),
    "ETH-USD": ("Ethereum", "Crypto", "ethereum price", "US"),
}
PATTERNS = {  # name: (expected direction, plain meaning)
    "Bullish engulfing": (1, "a green candle swallows the red one before it"),
    "Bearish engulfing": (-1, "a red candle swallows the green one before it"),
    "Hammer": (1, "sellers pushed it down, buyers pulled it back up"),
    "Shooting star": (-1, "buyers pushed it up, sellers pulled it back down"),
    "Morning star": (1, "fall, pause, then a strong rise"),
    "Evening star": (-1, "rise, pause, then a strong fall"),
    "Three white soldiers": (1, "three strong green candles in a row"),
    "Three black crows": (-1, "three strong red candles in a row"),
}
# every pattern and trader on every market, plus each pooled over all markets, is one comparison
COMPARISONS = (len(PATTERNS) + len(TRADERS)) * (len(MARKETS) + 1)
BAR_T = NormalDist().inv_cdf(1 - 0.05 / COMPARISONS / 2)


# ---------- market hours ----------

def session_time(ts, desk):
    d = DESKS[desk]
    return ts.astimezone(ZoneInfo(d["tz"])).replace(tzinfo=None) + timedelta(hours=d["shift"])


def is_open(desk, now=None):
    """By the normal timetable. Holidays are not known here; they show up as missing candles."""
    if desk == "Crypto":
        return True
    t = session_time(now or datetime.now(UTC), desk)
    return t.weekday() < 5 and DESKS[desk]["open"] <= t.hour * 60 + t.minute < DESKS[desk]["close"]


# ---------- candles and features ----------

def closed_bars(raw, desk, now):
    """Drop candles that may still change: unfinished, or not yet complete because the free feed is delayed."""
    df = raw[["Open", "High", "Low", "Close"]].dropna()
    df = df[~df.index.duplicated(keep="last")].sort_index()
    df = df.set_axis(df.index.tz_convert("UTC"))
    df = df[df.index + BAR + timedelta(minutes=DESKS[desk]["delay"]) <= now]
    if desk != "Crypto" and len(df):
        t = pd.DatetimeIndex([session_time(x, desk) for x in df.index.to_pydatetime()])
        m = t.hour * 60 + t.minute
        df = df[(m >= DESKS[desk]["open"]) & (m < DESKS[desk]["close"]) & (t.weekday < 5)]
    return df


class Bars:
    """Candles as arrays, with features that only look backwards."""

    def __init__(self, df, sym):
        self.sym, self.desk = sym, MARKETS[sym][1]
        self.t = list(df.index.to_pydatetime())
        self.o, self.h, self.l, self.c = (df[x].to_numpy(float) for x in ("Open", "High", "Low", "Close"))
        c = df["Close"]
        self.sma = {n: c.rolling(n).mean().to_numpy() for n in (10, 20, 40, 50, 200)}
        self.sd20 = c.rolling(20).std().to_numpy()
        self.atr = (df["High"] - df["Low"]).rolling(14).mean().to_numpy()
        r = df["Close"] / df["Open"] - 1
        self.z = (r / r.rolling(200).std().shift(1)).to_numpy()
        st = [session_time(x, self.desk) for x in self.t]
        self.sess = [x.date().isoformat() for x in st]
        self.left = [DESKS[self.desk]["close"] - (x.hour * 60 + x.minute) - 15 for x in st]   # minutes after this candle
        n = len(self.t)
        self.k, self.orh, self.orl = np.zeros(n, int), np.full(n, np.nan), np.full(n, np.nan)
        for i in range(n):
            self.k[i] = self.k[i - 1] + 1 if i and self.sess[i] == self.sess[i - 1] else 0
            if self.k[i] >= 4:                      # high and low of the session's first hour
                s = i - self.k[i]
                self.orh[i], self.orl[i] = self.h[s:s + 4].max(), self.l[s:s + 4].min()

    def __len__(self):
        return len(self.t)


# ---------- the watching bots ----------

def direction(b, i):
    c, m50, m200 = b.c[i], b.sma[50][i], b.sma[200][i]
    if math.isnan(m200):
        return "sideways"
    return "bull" if c > m50 > m200 else "bear" if c < m50 < m200 else "sideways"


def patterns(b, i):
    """Names of the candlestick patterns completed by candle i. All its candles must be in one session."""
    if b.k[i] < 2 or math.isnan(b.sma[10][i]) or not b.atr[i] > 0:
        return []
    o, h, l, c = b.o, b.h, b.l, b.c
    body = lambda j: abs(c[j] - o[j])                                             # noqa: E731
    up, prev_up = c[i] > o[i], c[i - 1] > o[i - 1]
    below, above = c[i - 1] < b.sma[10][i - 1], c[i - 1] > b.sma[10][i - 1]
    out = []
    if body(i) > body(i - 1) > 0 and body(i) > 0.5 * b.atr[i]:
        if up and not prev_up and o[i] <= c[i - 1] and c[i] >= o[i - 1] and below:
            out.append("Bullish engulfing")
        if not up and prev_up and o[i] >= c[i - 1] and c[i] <= o[i - 1] and above:
            out.append("Bearish engulfing")
    hi_wick, lo_wick = h[i] - max(o[i], c[i]), min(o[i], c[i]) - l[i]
    if h[i] - l[i] >= b.atr[i] and body(i) > 0:
        if lo_wick >= 2 * body(i) and hi_wick <= 0.5 * body(i) and below:
            out.append("Hammer")
        if hi_wick >= 2 * body(i) and lo_wick <= 0.5 * body(i) and above:
            out.append("Shooting star")
    first_up = c[i - 2] > o[i - 2]
    if body(i - 2) > 0.7 * b.atr[i] and body(i - 1) < 0.35 * body(i - 2):
        mid = (o[i - 2] + c[i - 2]) / 2
        if not first_up and up and c[i] > mid:
            out.append("Morning star")
        if first_up and not up and c[i] < mid:
            out.append("Evening star")
    strong = all(body(j) >= 0.6 * (h[j] - l[j]) and body(j) > 0.4 * b.atr[i] for j in (i - 2, i - 1, i))
    if strong and up and prev_up and first_up and c[i] > c[i - 1] > c[i - 2]:
        out.append("Three white soldiers")
    if strong and not up and not prev_up and not first_up and c[i] < c[i - 1] < c[i - 2]:
        out.append("Three black crows")
    return out


def outcome(b, i):
    """Return over the next hour, or None if the session ends first (or it has not happened yet)."""
    j = i + HOLD
    return b.c[j] / b.c[i] - 1 if j < len(b) and b.sess[j] == b.sess[i] else None


def big_move(b, i):
    return None if math.isnan(b.z[i]) or abs(b.z[i]) < 4 else float(b.z[i])


# ---------- the paper traders ----------

def entry(role, b, i):
    """+1 buy, -1 sell short, 0 nothing. Uses candle i and earlier only."""
    c = b.c
    if role == "breakout" and b.k[i] >= 4:                # closes beyond the first hour's range
        if c[i] > b.orh[i] >= c[i - 1]:
            return 1
        if c[i] < b.orl[i] <= c[i - 1]:
            return -1
    if role == "dip" and i and b.sd20[i] > 0 and b.sd20[i - 1] > 0:      # stretched 2 standard deviations from its average
        z, zp = (c[i] - b.sma[20][i]) / b.sd20[i], (c[i - 1] - b.sma[20][i - 1]) / b.sd20[i - 1]
        if z < -2 <= zp:
            return 1
        if z > 2 >= zp:
            return -1
    if role == "trend" and i and not math.isnan(b.sma[40][i - 1]):       # 10-candle average crosses the 40-candle one
        d, dp = b.sma[10][i] - b.sma[40][i], b.sma[10][i - 1] - b.sma[40][i - 1]
        if d > 0 >= dp:
            return 1
        if d < 0 <= dp:
            return -1
    if role == "lasthour" and b.left[i] == 60 and i > b.k[i]:       # the day has moved clearly since the last close
        move = c[i] - c[i - b.k[i] - 1]
        return 0 if abs(move) < 2 * b.atr[i] else 1 if move > 0 else -1
    if role in ("scalp", "quick"):                        # candle agrees with the market's direction
        way = {"bull": 1, "bear": -1}.get(direction(b, i), 0)
        return way if (c[i] - b.o[i]) * way > 0 else 0
    return 0


def waiting(role, b, i, st):
    """In words: what this trader does next, given candle i. It describes the rule in `entry` and decides nothing."""
    pr = lambda x: f"{x:,.2f}"                                                    # noqa: E731
    if st["pos"]:
        return "In a trade. It gets out at its target, at its stop, or at the end of the day."
    if st["pending"]:
        return f"Signal found: it {'buys' if st['pending']['dir'] > 0 else 'sells short'} when the next candle opens."
    if st["sess"] == b.sess[i] and st["n"] >= MAX_TRADES[role]:
        return f"Done for today: it already took its {MAX_TRADES[role]} trades."
    if b.left[i] < 60:
        return "Too close to the end of the day for a new trade."
    if role == "lasthour":
        return "Waits for the last hour, then joins the day's direction if the day has moved clearly."
    if role == "quick" and 1.5 * b.atr[i] / b.c[i] < QUICK_FEES * DESKS[b.desk]["cost"]:
        return "Stays out: the price moves too little to earn back the fees."
    if role == "breakout":
        if b.k[i] < 3:
            return "Waits until the first hour is over, to know its high and low."
        s = i - b.k[i]
        hi, lo = b.h[s:s + 4].max(), b.l[s:s + 4].min()
        where = "above that range now" if b.c[i] > hi else "below that range now" if b.c[i] < lo else "inside that range now"
        return f"Buys if a candle crosses above {pr(hi)}, sells short if one crosses below {pr(lo)}: the first hour's high and low. The price is {where}."
    if role == "dip":
        m, sd = b.sma[20][i], b.sd20[i]
        if not sd > 0:
            return "Needs more candles first."
        return f"Buys if the price drops unusually far, to about {pr(m - 2 * sd)}. Sells short if it jumps to about {pr(m + 2 * sd)}."
    if role == "trend":
        d = b.sma[10][i] - b.sma[40][i]
        if math.isnan(d):
            return "Needs more candles first."
        return (f"Its fast average is {'above' if d > 0 else 'below'} its slow one by {abs(d) / b.c[i]:.2%}. "
                f"{'Sells short' if d > 0 else 'Buys'} when they cross.")
    way = direction(b, i)
    return ("The 15-minute trend is sideways, so it stays out." if way == "sideways" else
            f"The 15-minute trend is {way}ish: it {'buys after the next green' if way == 'bull' else 'sells short after the next red'} candle.")


def today(price, prev, sess, live, official):
    """Price and today's change against the official close. The last 15-minute candle misses the closing auction, so it can differ."""
    if official and official["date"] >= sess:
        if not live:
            return official["price"], official["price"] / official["prev"] - 1
        prev = official["prev"] if official["date"] == sess else prev
    elif official:
        prev = official["price"]
    return price, price / prev - 1


def new_trader():
    return {"sess": None, "n": 0, "pending": None, "pos": None}


def _close(st, sym, role, price, when, why):
    p, st["pos"] = st["pos"], None
    gross = p["dir"] * (price / p["entry"] - 1)
    net = gross - DESKS[MARKETS[sym][1]]["cost"]
    return {"type": "trade", "bot": role, "dir": p["dir"], "entry": p["entry"], "entry_time": p["time"], "exit": float(price),
            "exit_why": why, "gross": gross, "net": net, "size": p["size"], "account": net * p["size"], "t": when.isoformat()}


def step(st, role, b, i):
    """Move one trader forward by one closed candle. Returns the events. The same function runs live and in `study`."""
    ev = []
    if st["sess"] != b.sess[i]:
        if st["pos"]:                                      # half day or missing candles: out at the last price seen
            ev.append(_close(st, b.sym, role, b.c[i - 1] if i else b.o[i], b.t[i - 1] if i else b.t[i], "session ended"))
        st.update(sess=b.sess[i], n=0, pending=None)
    if st["pending"]:
        p, st["pending"] = st["pending"], None
        d, e = p["dir"], float(b.o[i])
        dist = 1.5 * p["atr"]
        target = p["mean"] if role == "dip" else e + d * {"scalp": 0.2, "quick": 1}.get(role, 2) * dist
        worth = role != "quick" or dist / e >= QUICK_FEES * DESKS[b.desk]["cost"]
        if worth and (target - e) * d > 0:                 # a dip trade is skipped if price is already back at its average
            st["pos"] = {"dir": d, "entry": e, "stop": e - d * dist, "target": float(target), "time": b.t[i].isoformat(),
                         "size": min(1.0, RISK / (dist / e))}
            st["n"] += 1
            ev.append({"type": "open", "bot": role, "t": b.t[i].isoformat(), **{k: st["pos"][k] for k in ("dir", "entry", "stop", "target")}})
    p = st["pos"]
    if p:
        d, end = p["dir"], b.t[i] + BAR
        worst, best = (b.l[i], b.h[i]) if d > 0 else (b.h[i], b.l[i])
        if (b.o[i] - p["stop"]) * d <= 0:
            ev.append(_close(st, b.sym, role, b.o[i], b.t[i], "stop (gapped past it)"))
        elif (worst - p["stop"]) * d <= 0:                 # if stop and target are both inside one candle, assume the stop came first
            ev.append(_close(st, b.sym, role, p["stop"], end, "stop"))
        elif (best - p["target"]) * d >= 0:
            ev.append(_close(st, b.sym, role, p["target"], end, "target"))
        elif b.left[i] <= 0:
            ev.append(_close(st, b.sym, role, b.c[i], end, "end of day"))
        elif role == "quick" and end - datetime.fromisoformat(p["time"]) >= timedelta(hours=1):
            ev.append(_close(st, b.sym, role, b.c[i], end, "an hour was up"))
    if not st["pos"] and st["n"] < MAX_TRADES[role] and b.left[i] >= 60 and b.atr[i] > 0:
        d = entry(role, b, i)
        if d:
            st["pending"] = {"dir": d, "atr": float(b.atr[i]), "mean": float(b.sma[20][i])}
    return ev


# ---------- scoring ----------

def stats(x):
    """n, average, hit rate and t of a list of returns."""
    x = np.asarray(x, float)
    n = len(x)
    if not n:
        return {"n": 0, "avg": 0.0, "hit": 0.0, "t": 0.0}
    sd = x.std(ddof=1) if n > 1 else 0.0
    return {"n": n, "avg": float(x.mean()), "hit": float((x > 0).mean()), "t": float(x.mean() / (sd / math.sqrt(n))) if sd > 0 else 0.0}


def verdict(s, cost=0.0):
    """`cost` is what trading it would cost; it must be earned back. Trader results already have it taken off."""
    if s["n"] < 30:
        return "too few"
    if s["t"] > BAR_T and s["avg"] > cost:
        return "worth a real test"
    return "no edge seen"


def study(bars):
    """Run every bot over the history in `bars` {symbol: Bars}. Descriptive practice, not one of the registered tests."""
    pat, trades = {p: {} for p in PATTERNS}, {r: {} for r in TRADERS}
    for sym, b in bars.items():
        nxt = [outcome(b, i) for i in range(len(b))]
        drift = float(np.mean([x for x in nxt if x is not None] or [0]))     # what the market did in an average hour
        found = {p: [] for p in PATTERNS}
        for i in range(len(b)):
            if nxt[i] is not None:
                for p in patterns(b, i):
                    found[p].append(PATTERNS[p][0] * (nxt[i] - drift))
        for p in PATTERNS:
            pat[p][sym] = found[p]
        for r in TRADERS:
            st, out = new_trader(), []
            for i in range(len(b)):
                out += [e["net"] for e in step(st, r, b, i) if e["type"] == "trade"]
            trades[r][sym] = out
    costs = {s: DESKS[MARKETS[s][1]]["cost"] for s in bars}
    avg_cost = float(np.mean(list(costs.values()) or [0]))

    def table(d, is_trade):
        out = {}
        for name, by in d.items():
            row = {}
            for s, x in by.items():
                row[s] = stats(x)
                row[s]["verdict"] = verdict(row[s], 0 if is_trade else costs[s])
            allx = stats([v for x in by.values() for v in x])
            allx["verdict"] = verdict(allx, 0 if is_trade else avg_cost)
            out[name] = {"all": allx, "by": row}
        return out
    return {"patterns": table(pat, False), "traders": table(trades, True), "bar_t": BAR_T, "comparisons": COMPARISONS}
