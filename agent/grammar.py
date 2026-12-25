"""Strategy grammar: the building blocks the idea agent may combine into new rules.

The idea agent never writes code. It writes a small JSON spec, for example
    {"entry": "breakout", "n": 26, "m": 13, "filter": "none", "tf": "W"}
and this module turns the spec into a 0/1 signal with the same convention as agent/signals.py:
1 = hold the asset for the NEXT day, decided at today's close. Every block uses only past and current closes, and
`causal_check` proves it on synthetic prices before a spec is ever registered.

Timeframes: D = daily closes; W = weekly (decided at the last trading day of each week, held all next week);
M = monthly (decided at the month's last trading day). Periods are counted in bars of that timeframe.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SPECS = ROOT / "research" / "strategy_specs.json"

# entry -> {param: (min, max)}; all integers except z and lo
BLOCKS = {
    "trend": {"n": (5, 250)},                         # hold while close > SMA(n)
    "cross": {"f": (3, 100), "s": (10, 250)},         # hold while SMA(f) > SMA(s)
    "momentum": {"n": (3, 260)},                      # hold while close > close n bars ago
    "breakout": {"n": (10, 260), "m": (5, 130)},      # buy a close at a new n-bar high, sell at a new m-bar low
    "dip": {"k": (2, 5), "lo": (3.0, 30.0), "x": (3, 20)},  # buy RSI(k) < lo, sell after a close above SMA(x)
    "zscore": {"n": (10, 100), "z": (1.0, 3.0)},      # buy when close is z SDs below SMA(n), sell back at SMA(n)
}
FILTERS = ("none", "above200", "lowvol")              # above200 = above the ~200-day average; lowvol = calm markets
TFS = ("D", "W", "M")
LONG = {"D": 200, "W": 40, "M": 10}                   # the "200-day" average in bars of each timeframe
YEAR = {"D": 252, "W": 52, "M": 12}

DESC = {
    "trend": "hold while the close is above its {n}-bar average",
    "cross": "hold while the {f}-bar average is above the {s}-bar average",
    "momentum": "hold while the close is above its level {n} bars earlier",
    "breakout": "buy on a close at a new {n}-bar high, sell on a close at a new {m}-bar low",
    "dip": "buy when RSI({k}) is below {lo}, sell after a close above the {x}-bar average",
    "zscore": "buy when the close is {z} standard deviations below its {n}-bar average, sell back at the average",
}
FAMILY = {"trend": "trend", "cross": "trend", "momentum": "momentum", "breakout": "breakout",
          "dip": "mean reversion", "zscore": "mean reversion"}


def validate(spec: dict) -> dict:
    """Return a clean spec or raise ValueError. Only known blocks and in-range parameters pass."""
    e = spec.get("entry")
    if e not in BLOCKS:
        raise ValueError(f"unknown entry {e!r}")
    out = {"entry": e}
    for p, (lo, hi) in BLOCKS[e].items():
        if p not in spec:
            raise ValueError(f"{e}: missing {p}")
        v = float(spec[p])
        if not lo <= v <= hi:
            raise ValueError(f"{e}: {p}={v} outside {lo}-{hi}")
        out[p] = round(v, 2) if isinstance(lo, float) else int(round(v))
    if e == "cross" and out["f"] >= out["s"]:
        raise ValueError("cross: f must be below s")
    out["filter"] = spec.get("filter", "none")
    out["tf"] = spec.get("tf", "D")
    if out["filter"] not in FILTERS or out["tf"] not in TFS:
        raise ValueError("bad filter or timeframe")
    return out


def key(spec: dict) -> str:
    return json.dumps(validate(spec), sort_keys=True)


def spec_id_hash(spec: dict) -> str:
    return hashlib.sha1(key(spec).encode()).hexdigest()[:8]


def describe(spec: dict) -> str:
    s = validate(spec)
    tf = {"D": "Daily", "W": "Weekly", "M": "Monthly"}[s["tf"]]
    txt = f"{tf} bars: " + DESC[s["entry"]].format(**s)
    if s["filter"] == "above200":
        txt += f"; only while the close is above its {LONG[s['tf']]}-bar average"
    elif s["filter"] == "lowvol":
        txt += "; only while volatility is below its 80th percentile of the past year"
    return txt + "; else cash"


# ---------- signal construction -------------------------------------------------------------------------------
def _period_ends(idx: pd.DatetimeIndex, tf: str) -> np.ndarray:
    """True on the last trading day of each period. For the latest day, decided from the calendar alone (Friday /
    last business day of the month), exactly as it would be known live at that close."""
    if tf == "D":
        return np.ones(len(idx), bool)
    lab = idx.to_period("W-FRI" if tf == "W" else "M")
    end = np.zeros(len(idx), bool)
    end[:-1] = lab[:-1] != lab[1:]
    last = idx[-1]
    end[-1] = last.weekday() == 4 if tf == "W" else last == last + pd.offsets.BMonthEnd(0)
    return end


def _rsi(c: pd.Series, k: int) -> pd.Series:
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1 / k, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / k, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)


def _bar_signal(c: pd.Series, s: dict) -> pd.Series:
    """Signal on the bar series c (one value per bar, decided at that bar's close)."""
    e = s["entry"]
    if e == "trend":
        m = c.rolling(s["n"]).mean()
        sig = (c > m).astype(float).where(m.notna())
    elif e == "cross":
        a, b = c.rolling(s["f"]).mean(), c.rolling(s["s"]).mean()
        sig = (a > b).astype(float).where(b.notna())
    elif e == "momentum":
        p = c.shift(s["n"])
        sig = (c > p).astype(float).where(p.notna())
    else:                                                     # state machines
        if e == "breakout":
            hi, lo = c.shift(1).rolling(s["n"]).max(), c.shift(1).rolling(s["m"]).min()
            ready = hi.notna() & lo.notna()
            buy, sell = c > hi, c < lo
        elif e == "dip":
            r, x = _rsi(c, s["k"]), c.rolling(s["x"]).mean()
            ready = x.notna() & (np.arange(len(c)) >= 10)
            buy, sell = r < s["lo"], c > x
        else:                                                 # zscore
            m, sd = c.rolling(s["n"]).mean(), c.rolling(s["n"]).std()
            ready = sd.notna()
            buy, sell = c < m - s["z"] * sd, c > m
        out, hold = np.full(len(c), np.nan), 0.0
        rd, b_, s_ = ready.to_numpy(), buy.to_numpy(), sell.to_numpy()
        for i in range(len(c)):
            if not rd[i]:
                continue
            if hold == 0 and b_[i]:
                hold = 1.0
            elif hold == 1 and s_[i] and not b_[i]:
                hold = 0.0
            out[i] = hold
        sig = pd.Series(out, index=c.index)
    if s["filter"] == "above200":
        L = c.rolling(LONG[s["tf"]]).mean()
        sig = (sig * (c > L)).where(L.notna() & sig.notna())
    elif s["filter"] == "lowvol":
        y = YEAR[s["tf"]]
        vol = c.pct_change().rolling(max(4, y // 12)).std()
        cap = vol.shift(1).rolling(y).quantile(0.8)
        sig = (sig * (vol < cap)).where(cap.notna() & sig.notna())
    return sig


def signal(c: pd.Series, spec: dict) -> pd.Series:
    """Daily 0/1 signal for a spec on daily closes c."""
    s = validate(spec)
    c = c.dropna()
    ends = _period_ends(c.index, s["tf"])
    bars = c[ends]
    sig = _bar_signal(bars, s)
    return sig.reindex(c.index).ffill().where(lambda x: x.notna())


def causal_check(spec: dict, seeds=(1, 2), cuts=(900, 1337, 1802, 2221, 2599)) -> bool:
    """Reviewer: the signal on the full history must equal the signal on every truncated history."""
    for seed in seeds:
        rng = np.random.default_rng(seed)
        r = rng.normal(0.0003, 0.012, 2600) + 0.002 * np.sin(np.arange(2600) / 90)
        c = pd.Series(100 * np.exp(np.cumsum(r)), index=pd.bdate_range("2000-01-03", periods=2600))
        full = signal(c, spec)
        for cut in cuts:
            part = signal(c.iloc[:cut], spec)
            a = full.iloc[:cut]
            if not ((a == part) | (a.isna() & part.isna())).all():
                return False
    return True


# ---------- registry of specs (append-only) ---------------------------------------------------------------------
def load_specs() -> dict:
    return json.loads(SPECS.read_text()) if SPECS.exists() else {}


def templates() -> dict:
    """TEMPLATES entries for every registered spec, so tests and paper trading use the same code."""
    out = {}
    for sid, v in load_specs().items():
        sp = v["spec"]
        out[sid] = ((lambda c, sp=sp: signal(c, sp)), FAMILY[sp["entry"]] + f" ({sp['tf']})", describe(sp))
    return out
