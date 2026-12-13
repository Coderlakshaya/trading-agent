"""Backtest of Strategy v1 (docs/rounds/round-1a-swing-v1.md) on NSE daily data vs buy-and-hold Nifty ETF.

Rules are taken as written in docs/rounds/round-1a-swing-v1.md; NOTHING here was tuned on results.
Signals are computed on day t's close; orders fill at day t+1's open (no look-ahead).

Usage:  python backtest/backtest.py            (downloads data on first run, then caches)
"""
import math
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from universe import INDEX, SECTOR_OF, SYMBOLS  # noqa: E402

CACHE = Path(__file__).parent / "data"
START, HOLDOUT = "2008-01-01", "2022-01-01"   # 2008 start gives 252 days warm-up before 2010
TEST_START = "2010-01-01"

# ---- Strategy parameters (copied from docs/rounds/round-1a-swing-v1.md, not optimised) ----------------------
CAPITAL = 1_000_000
RISK_PCT = 0.005
MAX_POS, MAX_PER_SECTOR = 8, 2
MAX_POS_WEIGHT = 0.20           # notional cap per position (cash-segment, no leverage)
MIN_PRICE, MIN_TURNOVER = 100, 20e7   # Rs 100, Rs 20 crore 20-day avg traded value
# Costs per side (delivery, approx. Indian retail): brokerage+STT+exchange+stamp+GST ~0.15% buy,
# ~0.13% sell, plus 0.10% slippage each side.
COST_BUY, COST_SELL = 0.0015 + 0.0010, 0.0013 + 0.0010
CASH_YIELD = 0.0                # set via run(..., cash_yield) to model idle cash in a liquid fund
NIFTY_DIV_YIELD = 0.013         # approx. Nifty 50 dividend yield, to turn price index into total return


def load(sym: str) -> pd.DataFrame | None:
    CACHE.mkdir(exist_ok=True)
    f = CACHE / f"{sym.replace('^', 'IDX_')}.csv"
    if f.exists():
        return pd.read_csv(f, index_col=0, parse_dates=True)
    import yfinance as yf
    df = yf.download(sym, start=START, auto_adjust=True, progress=False, multi_level_index=False)
    if df is None or df.empty:
        return None
    df = df[["Open", "High", "Low", "Close", "Volume"]].dropna()
    df.to_csv(f)
    return df


def load_full(sym: str, start: str = "1990-01-01") -> pd.DataFrame:
    """Like load(), but downloads the full history (from `start`) when the file is not cached yet."""
    CACHE.mkdir(exist_ok=True)
    f = CACHE / f"{sym.replace('^', 'IDX_')}.csv"
    if not f.exists():
        import yfinance as yf
        df = yf.download(sym, start=start, auto_adjust=True, progress=False, multi_level_index=False)
        df[["Open", "High", "Low", "Close", "Volume"]].dropna().to_csv(f)
    return pd.read_csv(f, index_col=0, parse_dates=True)


def load_fred(series_id: str, name: str) -> pd.Series:
    """A FRED series (free, no key), cached as data/<name>.csv."""
    CACHE.mkdir(exist_ok=True)
    f = CACHE / f"{name}.csv"
    if not f.exists():
        import urllib.request
        url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
        f.write_bytes(urllib.request.urlopen(url, timeout=60).read())
    return pd.read_csv(f, index_col=0, parse_dates=True).iloc[:, 0]


def indicators(d: pd.DataFrame) -> pd.DataFrame:
    d = d.copy()
    pc = d.Close.shift(1)
    tr = pd.concat([d.High - d.Low, (d.High - pc).abs(), (d.Low - pc).abs()], axis=1).max(axis=1)
    d["atr"] = tr.ewm(span=20, adjust=False).mean()          # Turtle N: 20-day exponential ATR
    d["sma50"], d["sma200"] = d.Close.rolling(50).mean(), d.Close.rolling(200).mean()
    d["hi55"] = d.High.rolling(55).max().shift(1)
    d["lo20"] = d.Low.rolling(20).min().shift(1)
    d["hi252"] = d.High.rolling(252).max()
    d["ret12"] = d.Close / d.Close.shift(252) - 1
    d["vol20"] = d.Volume.rolling(20).mean()
    d["turn20"] = (d.Close * d.Volume).rolling(20).mean()
    d["entry_sig"] = ((d.ret12 > 0) & (d.sma50 > d.sma200) & (d.Close > d.sma200) &
                      (d.Close >= 0.75 * d.hi252) & (d.Close > d.hi55) &
                      (d.Volume >= 1.5 * d.vol20) & (d.Close >= MIN_PRICE) &
                      (d.turn20 >= MIN_TURNOVER))
    return d


@dataclass
class Pos:
    sym: str
    shares: int
    entry: float
    stop: float          # initial stop (entry - 2 ATR)
    risk_ps: float       # initial risk per share
    trail: float
    entry_date: pd.Timestamp
    cost: float = 0.0


@dataclass
class Trade:
    sym: str
    entry_date: pd.Timestamp
    exit_date: pd.Timestamp
    pnl: float
    r: float
    days: int
    reason: str


@dataclass
class Book:
    cash: float = CAPITAL
    peak: float = CAPITAL
    pos: dict = field(default_factory=dict)
    trades: list = field(default_factory=list)


def run(data: dict, regime: pd.Series, cash_yield: float = CASH_YIELD,
        start: str = TEST_START, eligible=None, sector_of=None):
    """eligible(sym, t) -> bool restricts NEW entries (point-in-time index membership)."""
    sector_of = sector_of or SECTOR_OF
    dates = regime.index[regime.index >= start]
    b = Book()
    equity = []
    pending_entries, pending_exits = [], {}
    for i, t in enumerate(dates):
        if i:
            b.cash *= (1 + cash_yield) ** ((t - dates[i - 1]).days / 365.25)
        # 1) execute yesterday's decisions at today's open
        for sym, reason in list(pending_exits.items()):
            d = data[sym]
            if t not in d.index:
                continue
            p = b.pos.pop(sym)
            px = d.at[t, "Open"] * (1 - COST_SELL)
            pnl = p.shares * px - p.cost
            b.cash += p.shares * px
            b.trades.append(Trade(sym, p.entry_date, t, pnl, pnl / (p.shares * p.risk_ps),
                                  (t - p.entry_date).days, reason))
            del pending_exits[sym]
        mtm = b.cash + sum(p.shares * data[s].Close.asof(t) for s, p in b.pos.items())
        b.peak = max(b.peak, mtm)
        dd = 1 - mtm / b.peak
        k = int(dd // 0.10)
        sizing_eq = min(mtm, b.peak * (1 - 0.2 * k)) if k >= 1 else mtm   # Turtle drawdown rule
        for sym, lvl, atr in pending_entries:
            if len(b.pos) >= MAX_POS or sym in b.pos:
                continue
            if sum(sector_of[s] == sector_of[sym] for s in b.pos) >= MAX_PER_SECTOR:
                continue
            d = data[sym]
            if t not in d.index:
                continue
            op = d.at[t, "Open"]
            if op > lvl + atr:          # gapped too far above the breakout: don't chase
                continue
            risk_ps = 2 * atr
            shares = int(min(sizing_eq * RISK_PCT / risk_ps,
                             MAX_POS_WEIGHT * mtm / op,
                             b.cash / (op * (1 + COST_BUY))))
            if shares < 1:
                continue
            cost = shares * op * (1 + COST_BUY)
            b.cash -= cost
            b.pos[sym] = Pos(sym, shares, op, op - risk_ps, risk_ps, op - 3 * atr, t, cost)
        pending_entries = []

        # 2) end-of-day: update stops, decide exits and entries for tomorrow
        for sym, p in b.pos.items():
            d = data[sym]
            if t not in d.index:
                continue
            r = d.loc[t]
            p.trail = max(p.trail, r.Close - 3 * r.atr)
            if r.Close < r.lo20:
                pending_exits[sym] = "20d_low"
            elif r.Close < max(p.stop, p.trail):
                pending_exits[sym] = "stop" if r.Close < p.stop else "trail"
        if regime.at[t] and len(b.pos) < MAX_POS:
            cands = []
            for sym, d in data.items():
                if sym in b.pos or t not in d.index or (eligible and not eligible(sym, t)):
                    continue
                r = d.loc[t]
                if bool(r.entry_sig):
                    cands.append((r.ret12, sym, r.hi55, r.atr))
            cands.sort(reverse=True)          # strongest 12-month momentum first
            pending_entries = [(s, lvl, a) for _, s, lvl, a in cands]
        equity.append((t, mtm))
    return pd.Series(dict(equity)), b.trades


def stats(eq: pd.Series, label: str) -> dict:
    eq = eq.dropna()
    yrs = (eq.index[-1] - eq.index[0]).days / 365.25
    cagr = (eq.iloc[-1] / eq.iloc[0]) ** (1 / yrs) - 1
    dd = (eq / eq.cummax() - 1).min()
    ret = eq.pct_change().dropna()
    sharpe = ret.mean() / ret.std() * math.sqrt(252) if ret.std() else float("nan")
    return {"period": label, "CAGR": f"{cagr:.1%}", "MaxDD": f"{dd:.1%}",
            "MAR": round(cagr / abs(dd), 2) if dd else None, "Sharpe": round(sharpe, 2)}


def trade_stats(trades, start=None, end=None) -> dict:
    tr = [x for x in trades if (start is None or x.entry_date >= pd.Timestamp(start))
          and (end is None or x.entry_date < pd.Timestamp(end))]
    if not tr:
        return {"trades": 0}
    rs = np.array([x.r for x in tr])
    return {"trades": len(tr), "win%": f"{(rs > 0).mean():.0%}", "avgWinR": round(rs[rs > 0].mean(), 2),
            "avgLossR": round(rs[rs <= 0].mean(), 2), "expectancyR": round(rs.mean(), 2),
            "bestR": round(rs.max(), 1), "avgDays": int(np.mean([x.days for x in tr]))}


def main():
    idx = load(INDEX)
    data, missing = {}, []
    for s in SYMBOLS:
        df = load(f"{s}.NS")
        if df is None or len(df) < 300:
            missing.append(s)
            continue
        data[s] = indicators(df)
    print(f"loaded {len(data)} stocks; missing/short: {missing}")
    regime = (idx.Close > idx.Close.rolling(200).mean())
    eq, trades = run(data, regime)
    eq6, _ = run(data, regime, cash_yield=0.06)

    # Benchmark: Nifty 50 price index + approx dividends (NIFTYBEES data on Yahoo has split errors)
    px = idx.Close.reindex(eq.index).ffill()
    yrs = (px.index - px.index[0]).days / 365.25
    b = px / px.iloc[0] * CAPITAL * (1 + NIFTY_DIV_YIELD) ** yrs
    rows = []
    for lbl, s, e in [("2010-2021 (development)", TEST_START, HOLDOUT),
                      ("2022-now (hold-out)", HOLDOUT, None), ("full 2010-now", TEST_START, None)]:
        seg = eq[s:e] if e else eq[s:]
        bseg = b[s:e] if e else b[s:]
        seg6 = eq6[s:e] if e else eq6[s:]
        rows.append({"who": "Strategy v1", **stats(seg, lbl), **trade_stats(trades, s, e)})
        rows.append({"who": "Strategy v1 + 6% on idle cash", **stats(seg6, lbl)})
        rows.append({"who": "Nifty 50 buy&hold (TR approx)", **stats(bseg, lbl)})
    out = pd.DataFrame(rows).astype(object).fillna("")
    pd.set_option("display.width", 200)
    print(out.to_string(index=False))
    reasons = pd.Series([t.reason for t in trades]).value_counts().to_dict()
    print("exit reasons:", reasons)
    res = Path(__file__).parent / "results"
    res.mkdir(exist_ok=True)
    pd.DataFrame({"strategy": eq, "strategy_cash6": eq6, "nifty_tr_approx": b}).to_csv(res / "equity.csv")
    pd.DataFrame([t.__dict__ for t in trades]).to_csv(res / "trades.csv", index=False)
    out.to_csv(res / "summary.csv", index=False)
    print(f"saved -> {res}")


if __name__ == "__main__":
    main()
