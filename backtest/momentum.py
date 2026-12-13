"""Strategy v2: monthly 12-1 momentum rotation on point-in-time Nifty 100 (rules: docs/rounds/round-1b-momentum.md).
Run once, as pre-registered. Usage: python backtest/momentum.py
"""
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import backtest as bt  # noqa: E402
from universe import INDEX  # noqa: E402

PIT = Path(__file__).parent / "pit" / "broad_intervals_NIFTY100.csv"
SIM_START, START, HOLDOUT = "2015-12-01", "2016-01-01", "2022-01-01"
TOP_N, LOOKBACK, SKIP = 20, 252, 21


def load_universe():
    iv = pd.read_csv(PIT, parse_dates=["start", "end"])
    iv["end"] = iv["end"].fillna(pd.Timestamp("2099-01-01"))
    members, alias = {}, dict(zip(iv.current_symbol, iv.symbol_at_entry))
    for r in iv.itertuples():
        members.setdefault(r.current_symbol, []).append((r.start, r.end))
    data = {}
    for sym in members:
        for tick in dict.fromkeys([sym, alias[sym]]):
            try:
                df = bt.load(f"{tick}.NS")
            except Exception:
                df = None
            if df is not None and len(df) > 300:
                data[sym] = df
                break
    return members, data


def simulate(members, data, cal, top_n):
    """top_n=None -> equal-weight all eligible members (control)."""
    month_end = cal.to_series().groupby(cal.to_period("M")).max()
    signal_days = set(month_end[month_end >= pd.Timestamp(SIM_START)])
    cash, sh, eq, turnover, pending = float(bt.CAPITAL), {}, {}, [], None
    for i, t in enumerate(cal):
        # delisted / stopped trading: sell at last close
        for s in list(sh):
            last = data[s].index[-1]
            if last < t:
                cash += sh.pop(s) * data[s].Close.iloc[-1] * (1 - bt.COST_SELL)
        if pending is not None:                      # rebalance at today's open
            px = {s: (data[s].Open.get(t, np.nan)) for s in set(sh) | set(pending)}
            px = {s: (p if p == p else data[s].Close.asof(t)) for s, p in px.items()}
            value = cash + sum(n * px[s] for s, n in sh.items())
            traded = 0.0
            for s in [s for s in sh if s not in pending]:
                cash += sh[s] * px[s] * (1 - bt.COST_SELL); traded += sh[s] * px[s]; del sh[s]
            w = value / len(pending)
            for s in pending:                           # trim overweight first
                cur = sh.get(s, 0) * px[s]
                if cur > w:
                    q = int((cur - w) / px[s]); sh[s] -= q; cash += q * px[s] * (1 - bt.COST_SELL); traded += q * px[s]
            buys = {s: max(0.0, w - sh.get(s, 0) * px[s]) for s in pending}
            need = sum(buys.values()) * (1 + bt.COST_BUY)
            scale = min(1.0, cash / need) if need else 0
            for s, amt in buys.items():
                q = int(amt * scale / px[s])
                if q:
                    sh[s] = sh.get(s, 0) + q; cash -= q * px[s] * (1 + bt.COST_BUY); traded += q * px[s]
            turnover.append(traded / value)
            pending = None
        if t in signal_days:
            scores = {}
            for s, d in data.items():
                if not any(a <= t < b for a, b in members[s]):
                    continue
                c = d.Close.loc[:t]
                if len(c) < LOOKBACK + 1 or (t - c.index[-1]).days > 5:
                    continue
                scores[s] = c.iloc[-1 - SKIP] / c.iloc[-1 - LOOKBACK] - 1
            ranked = sorted(scores, key=scores.get, reverse=True)
            pending = ranked[:top_n] if top_n else ranked
        eq[t] = cash + sum(n * data[s].Close.asof(t) for s, n in sh.items())
    return pd.Series(eq), float(np.mean(turnover)) * 12


def main():
    members, data = load_universe()
    idx = bt.load(INDEX)
    cal = idx.index[idx.index >= SIM_START]
    mom, to_mom = simulate(members, data, cal, TOP_N)
    ew, to_ew = simulate(members, data, cal, None)
    mom, ew = mom[START:], ew[START:]
    px = idx.Close.reindex(mom.index).ffill()
    yrs = (px.index - px.index[0]).days / 365.25
    nifty = px / px.iloc[0] * bt.CAPITAL * (1 + bt.NIFTY_DIV_YIELD) ** yrs

    rows = []
    for lbl, s, e in [("2016-2021", START, HOLDOUT), ("2022-now (HOLD-OUT)", HOLDOUT, None), ("full 2016-now", START, None)]:
        cut = (lambda x: x[s:e]) if e else (lambda x: x[s:])
        rows += [{"who": "v2 momentum top-20", **bt.stats(cut(mom), lbl)},
                 {"who": "EW Nifty100 PIT (control)", **bt.stats(cut(ew), lbl)},
                 {"who": "Nifty 50 TR approx", **bt.stats(cut(nifty), lbl)}]
    out = pd.DataFrame(rows)
    pd.set_option("display.width", 200)
    print(out.to_string(index=False))
    print(f"annual turnover: momentum {to_mom:.0%}, EW {to_ew:.0%} (one-way traded value / portfolio)")

    m = mom.resample("ME").last().pct_change().dropna()
    c = ew.resample("ME").last().pct_change().dropna()
    x = (m - c).dropna()
    tstat = x.mean() / x.std() * math.sqrt(len(x))
    hm, hn = mom[HOLDOUT:], nifty[HOLDOUT:]
    yrs_h = (hm.index[-1] - hm.index[0]).days / 365.25
    cg = lambda s: (s.iloc[-1] / s.iloc[0]) ** (1 / yrs_h) - 1
    dd = lambda s: (s / s.cummax() - 1).min()
    he = ew[HOLDOUT:]
    c1 = cg(hm) > cg(hn) and cg(hm) > cg(he)
    c2 = dd(hm) >= dd(hn) - 0.10
    c3 = tstat > 2
    print(f"\nmonthly excess vs EW (full): mean {x.mean():.2%}, t-stat {tstat:.2f}, months {len(x)}")
    print("PASS CRITERIA (docs/rounds/round-1b-momentum.md):")
    print(f"  1. hold-out CAGR {cg(hm):.1%} > Nifty {cg(hn):.1%} and > EW {cg(he):.1%}: {'PASS' if c1 else 'FAIL'}")
    print(f"  2. hold-out MaxDD {dd(hm):.1%} within 10pt of Nifty {dd(hn):.1%}: {'PASS' if c2 else 'FAIL'}")
    print(f"  3. full-period t-stat {tstat:.2f} > 2: {'PASS' if c3 else 'FAIL'}")
    print("OVERALL:", "PASS" if (c1 and c2 and c3) else "FAIL")
    res = Path(__file__).parent / "results"
    out.to_csv(res / "summary_momentum.csv", index=False)
    pd.DataFrame({"momentum": mom, "ew_control": ew, "nifty_tr": nifty}).to_csv(res / "equity_momentum.csv")
    yearly = pd.DataFrame({k: v.resample("YE").last().pct_change() for k, v in
                           {"momentum": mom, "ew": ew, "nifty": nifty}.items()})
    yearly.iloc[0] = [s.resample("YE").last().iloc[0] / s.iloc[0] - 1 for s in (mom, ew, nifty)]
    print("\ncalendar-year returns:\n", (yearly * 100).round(1).set_axis(yearly.index.year).to_string())


if __name__ == "__main__":
    main()
