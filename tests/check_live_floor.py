"""Checks of the live practice floor on made-up prices (no internet, no real data).

    python tests/check_live_floor.py
1. No bot changes a past decision when later candles are added or altered.
2. Running candle by candle with restarts gives the same trades as one pass over the history.
3. Trade arithmetic: a stop, a target, and costs come out as worked by hand.
4. The orchestrator can be stopped and restarted without duplicate or lost log entries.
"""
import json
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "agent"))
import live_bots as lb  # noqa: E402
import live_floor as lf  # noqa: E402

T0 = datetime(2026, 1, 5, tzinfo=lb.UTC)


def fake(n=3000, seed=1):
    g = np.random.default_rng(seed)
    c = 100 * np.exp(np.cumsum(g.standard_t(4, n) * 0.002))
    o = np.r_[100, c[:-1]] * (1 + g.normal(0, 0.0003, n))
    w = np.abs(g.normal(0, 0.0015, (2, n)))
    return pd.DataFrame({"Open": o, "High": np.maximum(o, c) * (1 + w[0]), "Low": np.minimum(o, c) * (1 - w[1]), "Close": c},
                        index=pd.DatetimeIndex([T0 + i * lb.BAR for i in range(n)]))


def decisions(b, upto):
    out = []
    for i in range(upto):
        out.append((lb.direction(b, i), lb.patterns(b, i), lb.big_move(b, i), [lb.entry(r, b, i) for r in lb.TRADERS]))
    return out


def all_trades(b, role):
    st = lb.new_trader()
    return [e for i in range(len(b)) for e in lb.step(st, role, b, i)]


for sym in ("BTC-USD", "SPY", "GC=F", "^NSEI"):
    now = T0 + timedelta(days=400)
    df = lb.closed_bars(fake(), lb.MARKETS[sym][1], now)
    b, cut = lb.Bars(df, sym), len(df) * 2 // 3
    bent = df.copy()
    bent.iloc[cut:] *= 3
    assert decisions(b, cut) == decisions(lb.Bars(bent, sym), cut) == decisions(lb.Bars(df.iloc[:cut], sym), cut), f"{sym}: looks ahead"
    for role in lb.TRADERS:
        whole = [e for e in all_trades(b, role)]
        part = [e for e in all_trades(lb.Bars(bent, sym), role) if datetime.fromisoformat(e["t"]) < b.t[cut - 1]]
        assert part == whole[:len(part)], f"{sym} {role}: later prices changed an earlier trade"
        assert len(whole) > 5, f"{sym} {role}: never trades"
print("1. no look-ahead: ok")

# a candle that is still open, or inside the feed delay, must not be used
df = fake(10)
assert len(lb.closed_bars(df, "Crypto", T0 + timedelta(minutes=30))) == 1
assert len(lb.closed_bars(df, "Crypto", T0 + timedelta(minutes=32))) == 2


class One(lb.Bars):                                     # six hand-made candles
    def __init__(self, rows):
        self.sym, self.desk, self.t = "SPY", "US", [T0 + i * lb.BAR for i in range(len(rows))]
        self.o, self.h, self.l, self.c = (np.array(x, float) for x in zip(*rows))
        self.sess, self.left, self.atr = ["d"] * len(rows), [300] * len(rows), np.zeros(len(rows))


def one(rows, role="breakout", d=1):
    st = {"sess": "d", "n": 0, "pending": {"dir": d, "atr": 1.0, "mean": 101.0}, "pos": None}
    b = One(rows)
    return [e for i in range(len(b)) for e in lb.step(st, role, b, i) if e["type"] == "trade"][0]


e = one([(100, 100.5, 99.5, 100), (100, 103.2, 100, 103)])            # stop 98.5, target 103
assert e["exit_why"] == "target" and abs(e["net"] - (0.03 - 0.0004)) < 1e-12
e = one([(100, 104, 98, 100)])                                        # both inside one candle: the stop counts
assert e["exit_why"] == "stop" and abs(e["net"] - (-0.015 - 0.0004)) < 1e-12
e = one([(100, 100.5, 99.5, 100), (97, 97.5, 96, 97)])                # opens below the stop: filled at the worse price
assert abs(e["gross"] + 0.03) < 1e-12
e = one([(100, 101.6, 99, 101)], d=-1)                                # short, stopped at 101.5
assert e["exit_why"] == "stop" and abs(e["gross"] + 0.015) < 1e-12
e = one([(100, 100.4, 99.9, 100.2)], "scalp")                         # small target at 100.3
assert e["exit_why"] == "target" and abs(e["gross"] - 0.003) < 1e-12
e = one([(100, 100.4, 99.9, 100.2)] * 5, "quick")                      # neither stop nor target within the hour
assert e["exit_why"] == "an hour was up" and e["t"] == (T0 + 4 * lb.BAR).isoformat() and abs(e["gross"] - 0.002) < 1e-12
st = {"sess": "d", "n": 0, "pending": {"dir": 1, "atr": 0.05, "mean": 101.0}, "pos": None}
assert lb.step(st, "quick", One([(100, 100.4, 99.9, 100.2)]), 0) == [] and st["pos"] is None       # aims for less than 3 times the fees
print("3. trade arithmetic: ok")


import live_fno as fno                                   # noqa: E402
import live_research as res                              # noqa: E402
import live_swing as sw                                  # noqa: E402

# swing: later days change nothing earlier, one pass equals many, a split moves an open trade along
raw = fake(900, 5).set_axis(pd.bdate_range("2023-01-02", periods=900, tz="Asia/Kolkata"))
raw = raw ** 3 / 1e4


def swing(frames):
    m, out = {}, []
    for f in frames:
        sw.advance(m, sw.Days(f), "^NSEI", lambda r, e: out.append(e), lambda r: True)
    return out


once = swing([raw.iloc[:250], raw])
steps = swing([raw.iloc[:250]] + [raw.iloc[:n] for n in range(251, 901, 7)] + [raw])
bot = lambda ev: sorted((e["t"], e["type"], e["bot"], round(e.get("net", 0), 9)) for e in ev)                             # noqa: E731
assert bot(once) == bot(steps) and {e["bot"] for e in once if e["type"] == "trade"} == set(sw.ROLES)
bent = raw.copy()
bent.iloc[600:] *= 3
cut = raw.index[598].date().isoformat()
assert [e for e in bot(swing([raw.iloc[:250], bent])) if e[0] < cut] == [e for e in bot(once) if e[0] < cut]
half = swing([raw.iloc[:250]] + [raw.iloc[:n] * (0.5 if n > 500 else 1) for n in range(251, 901, 7)] + [raw * 0.5])
assert bot(half) == bot(steps)
e = next(e for e in once if e["type"] == "trade")
assert abs(e["gross"] - e["dir"] * (e["exit"] / e["entry"] - 1)) < 1e-12 and abs(e["net"] - e["gross"] + 0.0006) < 1e-12
assert sw.at(pd.Timestamp("2026-12-28"), "India", 555) == "2026-12-28T03:45:00+00:00"
assert sw.at(pd.Timestamp("2026-12-28"), "Commodities", 0) == "2026-12-27T23:00:00+00:00"
print("7. swing: ok")

# futures and options, worked by hand on made-up quotes
now = datetime(2026, 12, 29, 6, 0, tzinfo=lb.UTC)                      # 11:30 in India
strikes = [24000 + 50 * i for i in range(41)]


class Fake(fno.Quotes):
    def __init__(self, now, book, fut=None):
        super().__init__(now, {})
        self.book, self.fut = book, fut or {}

    def expiries(self, sym):
        return ["2026-12-29", "2027-01-05", "2027-01-12"]

    def chain(self, sym, expiry):
        return self.book

    def futures(self, sym):
        return self.fut

    def lot(self, sym, expiry):
        return 65


def book(spot):
    out = {}
    for k in strikes:
        for cp in "CP":
            v = max(0, (spot - k) if cp == "C" else (k - spot)) + 150 * np.exp(-abs(k - spot) / 300)
            out[float(k), cp] = (v - 1, v + 1)
    return out


st, m = {}, {"dir": "bull", "day_dir": "bull", "price": 25000.0}
ev = fno.visit(st, "^NSEI", m, now, Fake(now, book(25000), {"2026-12-29": 25010.0, "2027-01-25": 25100.0}), lambda r: True, True)
assert [e["type"] for e in ev] == ["fopen"] * 4 and st["futures"]["pos"]["expiry"] == "2027-01-25"
b = st["optbuy"]["pos"]
assert b["legs"] == [[25000.0, "C", 1]] and b["value"] == 151 and b["expiry"] == "2027-01-05" and abs(b["cost"] - (24 + 151 * 65 * 0.0005)) < 1e-9
s = st["optspread"]["pos"]
assert s["legs"] == [[25000.0, "C", 1], [25600.0, "C", -1]] and s["expiry"] == "2027-01-12" and abs(s["value"] - (151 - (150 * np.exp(-2) - 1))) < 1e-9
c = st["optcondor"]["pos"]
assert [x[2] for x in c["legs"]] == [-1, 1, -1, 1] and c["value"] < 0 and abs(c["risk"] - (c["width"] + c["value"]) * 65) < 1e-9
later = now + timedelta(minutes=15)
ev = fno.visit(st, "^NSEI", m, later, Fake(later, book(25200), {"2027-01-25": 25300.0}), lambda r: True, True)
e = next(e for e in ev if e["bot"] == "optbuy")                        # the call is now worth 200 more, sold at the bid
v = 200 + 150 * np.exp(-200 / 300) - 1
assert e["exit_why"] == "target" and abs(e["gross"] - (v - 151) / 151) < 1e-9
assert abs(e["net"] - ((v - 151) * 65 - b["cost"] - 24 - v * 65 * 0.002) / (151 * 65)) < 1e-9 and st["optbuy"]["pos"] is None
assert abs(st["futures"]["pos"]["now"] - 200 / 25100) < 1e-9
assert not [e for e in fno.visit(st, "^NSEI", m, later, Fake(later, book(25200)), lambda r: True, True) if e["type"] == "fopen"]       # one new trade a day
assert fno.visit(st, "^NSEI", m, later, Fake(later, None), lambda r: True, True) == []            # no quotes: nothing is made up
gone = datetime(2027, 1, 28, 6, 0, tzinfo=lb.UTC)                      # everything has expired without a look
ev = fno.visit(st, "^NSEI", {**m, "price": 25000.0}, gone, Fake(gone, None), lambda r: True, False)
assert {e["exit_why"] for e in ev} == {"expired"} and all(b["pos"] is None for b in st.values())
e = next(e for e in ev if e["bot"] == "optspread")
assert abs(e["gross"] + 1) < 1e-9 and -1.1 < e["net"] < -1              # worthless: all of the payment is lost, plus fees
assert next(e for e in ev if e["bot"] == "optcondor")["gross"] > 0       # ended between the sold strikes: the payment is kept
assert fno.visit({}, "^NSEI", m, now.replace(hour=4), Fake(now, book(25000)), lambda r: True, True) == []       # first hour: nothing
assert fno.lots("UNDERLYING ,SYMBOL ,DEC-26 ,JAN-27 \nHDFC BANK LTD ,HDFCBANK ,650 ,750 \n")== {"HDFCBANK DEC-26": 650, "HDFCBANK JAN-27": 750}
print("8. futures and options: ok")

# research agents: the orders follow the written rules
t = lambda bot, sym, net, n, **k: [{"bot": bot, "sym": sym, "net": net + 1e-4 * (i % 2), "gross": net + 0.001, "dir": 1, "exit_why": "stop", **k} for i in range(n)]       # noqa: E731
o = res.orders(t("dip", "SPY", -0.01, 9) + t("dip", "QQQ", 0.01, 30) + t("trend", "SPY", -0.01, 10) + t("quick", "SPY", -0.01, 30) + t("quick", "QQQ", 0.002, 10))
assert {k: v["size"] for k, v in o.items() if not k.startswith("quick")} == {"trend|SPY": 0.5}
assert o["quick|SPY"]["size"] == 0 and "quick|QQQ" not in o and o["quick|AAPL"]["size"] == 0.5
assert res.ideas(t("dip", "SPY", 0.01, 30, day="bull") + t("dip", "SPY", -0.01, 30, day="bear"))[0]["bot"] == "dip"
assert res.ideas(t("dip", "SPY", 0.01, 29, day="bull") + t("dip", "SPY", -0.01, 30, day="bear")) == []
print("9. research and orders: ok")


import live_universe as uni                              # noqa: E402

days = pd.bdate_range("2024-01-01", periods=400, tz="UTC")
px = lambda k: pd.Series(100 * np.cumprod(1 + k * np.sin(np.arange(400) / 9) / 50 + 0.001 * k), index=days)          # noqa: E731
r = uni.row(px(1))
assert abs(r["day"] - (px(1).iloc[-1] / px(1).iloc[-2] - 1)) < 1e-5 and abs(r["month"] - (px(1).iloc[-1] / px(1).iloc[-22] - 1)) < 1e-5
b = uni.breadth([{**r, "day": x, "trend": t} for x, t in ((0.01, "bull"), (-0.02, "bear"), (None, None))])
assert (b["n"], b["bull"], b["bear"], b["day_up"], b["day_down"], b["day"]) == (3, 1, 1, 1, 1, -0.005)
m = uni.links({"a": px(1), "b": px(1) * 3, "c": 1 / px(1)})["corr"]
assert m[0][1] == 1 and m[0][2] < -0.95
got = uni.refresh({}, lambda s, **k: {x: pd.DataFrame({"Close": px(1)}) for x in s[:-1]}, lambda d, t: False, T0)
assert sum(v["all"]["n"] for v in got.values()) == uni.N_NAMES - 1              # one name without prices is left out, nothing breaks
assert uni.refresh(got, lambda s, **k: {}, lambda d, t: True, T0) == got       # no prices at all: the old figures stay
long = pd.Series(np.arange(1.0, 5001), index=pd.bdate_range("2005-01-03", periods=5000, tz="UTC"))
h = uni.history(long)
assert h["d"] == sorted(set(h["d"])) and h["c"][-1] == 5000 and sum(x > 5000 - 1250 for x in h["c"]) == 1250 and len(h["d"]) < 2200
hd = pd.to_datetime(h["d"], unit="D")
for y in range(2006, 2024):                            # the last price of every year must be there, for the yearly changes
    assert h["c"][np.flatnonzero(hd.year == y)[-1]] == long[long.index.year == y].iloc[-1]
hh = {}
uni.refresh({}, lambda s, **k: {x: pd.DataFrame({"Close": px(1)}) for x in s}, lambda d, t: False, px(1).index[-1].to_pydatetime(), hh)
later = {}
uni.refresh(got, lambda s, **k: {x: pd.DataFrame({"Close": px(1)}) for x in s}, lambda d, t: False, T0, later)
assert set(later) == set(uni.UNIVERSE)                 # fresh figures but no history yet: the history is still fetched
w = hh["India"]["c"]["TCS.NS"]
assert len(w) == 105 == len(hh["India"]["weeks"]) and abs(w[-1] / px(1).iloc[-1] - 1) < 1e-4 and w[0] is None
print("5. breadth, links and history: ok")


o = {"date": "2026-12-24", "price": 99.0, "prev": 100.0}
assert lb.today(98, 97, "2026-12-24", False, o) == (99.0, 99 / 100 - 1) and lb.today(98, 97, "2026-12-24", True, o) == (98, 98 / 100 - 1)
assert lb.today(98, 97, "2026-12-25", True, o) == (98, 98 / 99 - 1) and lb.today(98, 97, "2026-12-24", True, None) == (98, 98 / 97 - 1)
import live_candles as lc                               # noqa: E402

bb = {s: lb.Bars(lb.closed_bars(fake(3000, i), lb.MARKETS[s][1], T0 + timedelta(days=99)), s) for i, s in enumerate(("BTC-USD", "SPY", "^NSEI"))}
for s, x in bb.items():
    for n in (1, 4, 16, 0):
        df, ends, _ = lc.group(x, n)
        assert df.High.max() == x.h.max() and df.Low.min() == x.l.min() and df.Close.iloc[-1] == x.c[-1] and df.Open.iloc[0] == x.o[0]
        assert all(lb.session_time(a, x.desk).date() == lb.session_time(e - lb.BAR, x.desk).date() for a, e in zip(df.index.to_pydatetime(), ends))
        assert len(df) == {1: len(x), 0: len(set(x.sess))}.get(n, len(df))
same = {"BTC-USD": bb["BTC-USD"], "ETH-USD": lb.Bars(lb.closed_bars(fake(3000, 0), "Crypto", T0 + timedelta(days=99)), "ETH-USD")}
c = lc.build(same)["BTC-USD"]["1 hour"]
assert abs(c["change"] - (same["BTC-USD"].c[-1] / same["BTC-USD"].c[-5] - 1)) < 1e-5
c = c["candles"]
assert len(c) == lc.SHOW and all(x[7][0][0] == lc.SYMS.index("ETH-USD") for x in c if x[7]) and any(x[7] for x in c)       # a twin moves together
asked = []
nw = lc.news({}, bb, lambda q, r, n, when: asked.append(q) or [{"title": "x"}], bb["SPY"].t[-1])
assert len(asked) == lc.NEWS_ROUND and all("after:" in q for q in asked)
for s, x in bb.items():                                 # the words about the next trade must agree with the rule
    for i in range(300, len(x) - 1):
        for r in ("breakout", "scalp"):
            say = lb.waiting(r, x, i, lb.new_trader())
            d = lb.entry(r, x, i + 1) if x.sess[i] == x.sess[i + 1] and x.left[i] >= 60 else 0
            if r == "breakout" and d:
                level = float(say.split("above " if d > 0 else "below ")[1].split(",  ")[0].split(", sells")[0].split(": ")[0].replace(",", ""))
                assert (x.c[i + 1] - level) * d > -0.01
            if r == "scalp" and "sideways" not in say and d and lb.direction(x, i) == lb.direction(x, i + 1):
                assert ("buys" in say) == (d > 0)
print("6. charts and words: ok")


def drive(stops, folder):
    """Run the orchestrator over fake prices, starting it afresh at every index in `stops`."""
    lf.DIR = Path(folder)
    lf.STATE, lf.EVENTS, lf.DATA, lf.CONTROLS = (lf.DIR / x for x in ("state.json", "events.jsonl", "data.json", "controls.json"))
    prices = {s: fake(1500, i) for i, s in enumerate(lb.MARKETS)}
    lf.Floor.headlines = lambda self, sym, now: []
    lf.Floor.world_news = lambda self, now: None
    lc.news = lambda store, *a: store
    lf.Floor.download = lambda self, syms, **kw: {} if kw["interval"] == "1d" else {
        s: prices[s][prices[s].index <= self.now] for s in syms}
    f = lf.Floor()
    for i in range(1000, 1500, 7):
        if i in stops:
            f = lf.Floor()
        f.now = T0 + i * lb.BAR + timedelta(minutes=3)
        f.round(f.now)
        assert "Market Monitor" in f.text() and "Bitcoin" in f.text("btc") and "report" in f.text("report")
    return sorted((json.loads(x) for x in lf.EVENTS.read_text().splitlines()), key=lambda e: e["id"])


with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as c:
    x, y = drive((), a), drive(range(1000, 1500, 49), c)
    key = lambda ev: [{k: v for k, v in e.items() if k not in ("late", "also")} for e in ev]        # noqa: E731
    assert key(x) == key(y), "restarts changed the log"
    assert len({e["id"] for e in x}) == len(x) and {e["type"] for e in x} >= {"trade", "open", "pattern", "outcome", "direction", "diary"}
    # the live trades must equal the ones a single pass over the same candles would make
    s = "BTC-USD"
    b = lb.Bars(lb.closed_bars(fake(1500, list(lb.MARKETS).index(s)), "Crypto", T0 + timedelta(days=99)), s)
    start = min(e["t"] for e in x if e["sym"] == s and e["type"] == "open")
    day2 = b.sess[1000 + 96]
    want = [(e["t"], round(e["net"], 9)) for r in lf.ACTIVE for e in all_trades(b, r) if e["type"] == "trade" and day2 < e["entry_time"]]
    got = [(e["t"], round(e["net"], 9)) for e in x if e["sym"] == s and e["type"] == "trade" and e["bot"] in lf.ACTIVE and day2 < e["entry_time"]]
    assert not any(e["type"] == "open" and e["bot"] in lb.RETIRED for e in x)
    last = max(t for t, _ in got)
    assert sorted(got) == sorted(w for w in want if w[0] <= last) and len(got) > 10, (len(got), len(want), start)
    print(f"2 and 4. live equals history, restarts lose nothing: ok ({len(x)} log entries, {len(got)} Bitcoin trades compared)")
# IPOs: demand, first-day result against the issue price, splits, and an issue that has not listed yet
import live_ipo as ipo  # noqa: E402

today = datetime(2026, 12, 25, tzinfo=lb.UTC)


def nse(path):
    if path == "ipo-current-issue":
        return []
    if path.startswith("all-upcoming"):
        return [{"symbol": "NEW", "companyName": "New Limited", "issueStartDate": "28-Dec-2026", "issueEndDate": "30-Dec-2026", "issuePrice": "Rs.1,000 to Rs.1,060", "series": "Equity"}]
    if path == "public-past-issues":
        row = {"securityType": "Equity", "ipoStartDate": "22-DEC-2026", "ipoEndDate": "24-DEC-2026", "priceRange": "Rs.93 to Rs.98"}
        return [{**row, "symbol": "WAIT", "company": "Wait Limited", "listingDate": "-", "issuePrice": "-"},
                {**row, "symbol": "OLD", "company": "Old Limited", "listingDate": "02-NOV-2026", "issuePrice": " 100", "ipoEndDate": "28-OCT-2026"},
                {**row, "symbol": "BAD", "company": "Bad Limited", "listingDate": "02-NOV-2026", "issuePrice": " 100", "ipoEndDate": "28-OCT-2026"}]
    return {"bidDetails": [] if "NEW" in path else [{"srNo": "1", "category": "QIB", "noOfTime": "3.5"}, {"srNo": "2.1", "category": "part", "noOfTime": "9"}, {"srNo": None, "category": "Total", "noOfTime": "12.345"}],
            "issueInfo": {"dataList": [{"title": "Bid Lot", "value": "14 Equity Shares and in multiples thereof"}, {"title": "Minimum Order Quantity", "value": "14 Equity Shares"},
                                       {"title": "Red Herring Prospectus", "value": "javascript:alert(1)" if "WAIT" in path else "https://nsearchives.nseindia.com/content/ipo/RHP_NEW.zip"}]}}


def listed(symbols, start):
    d = pd.bdate_range("2026-11-02", periods=30)
    good = pd.DataFrame({"Open": 60.0, "Close": np.linspace(55, 84, 30), "Stock Splits": 0.0}, index=d)
    good.loc[d[25], "Stock Splits"] = 2.0                 # the feed halves every earlier price
    return {"OLD": good, "BAD": good / 10}


got = ipo.refresh({"past": {"GONE": {"listed": "2020-01-01"}}}, today, nse, listed)
new, wait = got["now"]
assert (new["status"], new["min"], new["demand"]) == ("upcoming", 14840, {}) and new["report"].endswith("RHP_NEW.zip")
assert wait["status"] == "waiting to list" and wait["demand"] == {"big": 3.5, "all": 12.35} and wait["report"] is None
assert set(got["past"]) == {"OLD", "BAD"} and got["past"]["BAD"]["open"] is None
assert (got["past"]["OLD"]["open"], got["past"]["OLD"]["close"], got["past"]["OLD"]["month"]) == (0.2, 0.1, 0.52)
print("IPOs: ok")

print("PASS")
