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
print("3. trade arithmetic: ok")


def drive(stops, folder):
    """Run the orchestrator over fake prices, starting it afresh at every index in `stops`."""
    lf.DIR = Path(folder)
    lf.STATE, lf.EVENTS, lf.DATA, lf.CONTROLS = (lf.DIR / x for x in ("state.json", "events.jsonl", "data.json", "controls.json"))
    prices = {s: fake(1500, i) for i, s in enumerate(lb.MARKETS)}
    lf.Floor.headlines = lambda self, sym, now: []
    lf.Floor.world_news = lambda self, now: None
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
    want = [(e["t"], round(e["net"], 9)) for r in lb.TRADERS for e in all_trades(b, r) if e["type"] == "trade" and day2 < e["entry_time"]]
    got = [(e["t"], round(e["net"], 9)) for e in x if e["sym"] == s and e["type"] == "trade" and day2 < e["entry_time"]]
    last = max(t for t, _ in got)
    assert sorted(got) == sorted(w for w in want if w[0] <= last) and len(got) > 10, (len(got), len(want), start)
    print(f"2 and 4. live equals history, restarts lose nothing: ok ({len(x)} log entries, {len(got)} Bitcoin trades compared)")
print("PASS")
