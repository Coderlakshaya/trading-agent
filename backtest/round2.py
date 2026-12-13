"""Round 2 (docs/rounds/round-2.md): A low-vol 30, B trend-timed Nifty, C low-vol + timing. Run once."""
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import backtest as bt  # noqa: E402
import momentum as mo  # noqa: E402

CASH_YIELD = 0.055
START, HOLDOUT, SIM_START = mo.START, mo.HOLDOUT, mo.SIM_START
T_BAR = 2.4  # Bonferroni for 3 trials


def lowvol(members, data, t, n=30):
    vol = {}
    for s, d in data.items():
        if not any(a <= t < b for a, b in members[s]):
            continue
        c = d.Close.loc[:t]
        if len(c) < 253 or (t - c.index[-1]).days > 5:
            continue
        vol[s] = c.pct_change().iloc[-252:].std()
    return sorted(vol, key=vol.get)[:n]


def simulate(data, cal, decide):
    """decide(t, holding: set) -> list (new target, [] = go to cash) or None (no change). Called at month-ends."""
    month_end = set(cal.to_series().groupby(cal.to_period("M")).max())
    cash, sh, eq, pending, n_trades = float(bt.CAPITAL), {}, {}, None, 0
    prev = None
    for t in cal:
        if prev is not None:
            cash *= (1 + CASH_YIELD) ** ((t - prev).days / 365.25)
        prev = t
        for s in list(sh):
            if data[s].index[-1] < t:
                cash += sh.pop(s) * data[s].Close.iloc[-1] * (1 - bt.COST_SELL)
        if pending is not None:
            px = {s: data[s].Open.get(t, np.nan) for s in set(sh) | set(pending)}
            px = {s: (p if p == p else data[s].Close.asof(t)) for s, p in px.items()}
            for s in [s for s in sh if s not in pending]:
                cash += sh.pop(s) * px[s] * (1 - bt.COST_SELL)
            if pending:
                value = cash + sum(n * px[s] for s, n in sh.items())
                w = value / len(pending)
                for s in pending:
                    cur = sh.get(s, 0) * px[s]
                    if cur > w:
                        q = int((cur - w) / px[s]); sh[s] -= q; cash += q * px[s] * (1 - bt.COST_SELL)
                buys = {s: max(0.0, w - sh.get(s, 0) * px[s]) for s in pending}
                need = sum(buys.values()) * (1 + bt.COST_BUY)
                scale = min(1.0, cash / need) if need else 0
                for s, amt in buys.items():
                    q = int(amt * scale / px[s])
                    if q:
                        sh[s] = sh.get(s, 0) + q; cash -= q * px[s] * (1 + bt.COST_BUY)
            n_trades += 1
            pending = None
        if t in month_end and t >= pd.Timestamp(SIM_START):
            pending = decide(t, set(sh))
        eq[t] = cash + sum(n * data[s].Close.asof(t) for s, n in sh.items())
    return pd.Series(eq)


def timing_signal(idx):
    c = idx.Close
    last_day = c.index.to_series().groupby(c.index.to_period("M")).max()
    m = c.loc[last_day.values]                      # indexed by the actual last trading day
    sig = m > m.rolling(10).mean()
    return lambda t: bool(sig.get(t, sig.asof(t)))


def timed_index(idx, cal, risk_on):
    """B: Nifty TR approx when risk-on, cash otherwise; switch at next open-equivalent (next day)."""
    px = idx.Close.reindex(cal).ffill()
    yrs = (px.index - px.index[0]).days / 365.25
    tr = (px * (1 + bt.NIFTY_DIV_YIELD) ** yrs).pct_change().fillna(0)
    month_end = set(cal.to_series().groupby(cal.to_period("M")).max())
    eq, val, invested, target, switches = {}, float(bt.CAPITAL), False, None, 0
    prev = None
    for t in cal:
        if prev is not None:
            val *= (1 + tr[t]) if invested else (1 + CASH_YIELD) ** ((t - prev).days / 365.25)
        prev = t
        if target is not None and target != invested:     # trade at next session
            val *= (1 - bt.COST_BUY) if target else (1 - bt.COST_SELL)
            invested, switches = target, switches + 1
        target = None
        if t in month_end:
            target = risk_on(t)
        eq[t] = val
    return pd.Series(eq), switches


def main():
    members, data = mo.load_universe()
    idx = bt.load(mo.INDEX)
    cal = idx.index[idx.index >= SIM_START]
    risk_on = timing_signal(idx)
    quarter_end = lambda t: t.month in (3, 6, 9, 12)

    eq_a = simulate(data, cal, lambda t, h: lowvol(members, data, t) if quarter_end(t) or not h else None)

    def decide_c(t, h):
        if not risk_on(t):
            return [] if h else None
        return lowvol(members, data, t) if (quarter_end(t) or not h) else None
    eq_c = simulate(data, cal, decide_c)
    eq_b, sw = timed_index(idx, cal, risk_on)
    ew, _ = mo.simulate(members, data, cal, None)

    px = idx.Close.reindex(cal).ffill()
    yrs = (px.index - px.index[0]).days / 365.25
    nifty = px / px.iloc[0] * bt.CAPITAL * (1 + bt.NIFTY_DIV_YIELD) ** yrs
    S = {k: v[START:] for k, v in {"A lowvol30": eq_a, "B timed Nifty": eq_b, "C lowvol+timing": eq_c,
                                     "EW Nifty100 (control)": ew, "Nifty 50 TR": nifty}.items()}
    rows = []
    for lbl, s, e in [("2016-2021", START, HOLDOUT), ("2022-now HOLD-OUT", HOLDOUT, None), ("full 2016-now", START, None)]:
        for k, v in S.items():
            rows.append({"who": k, **bt.stats(v[s:e] if e else v[s:], lbl)})
    pd.set_option("display.width", 200)
    print(pd.DataFrame(rows).to_string(index=False))
    print(f"B switches: {sw}")

    def cagr(v): y = (v.index[-1] - v.index[0]).days / 365.25; return (v.iloc[-1] / v.iloc[0]) ** (1 / y) - 1
    def mdd(v): return (v / v.cummax() - 1).min()
    def mar(v): return cagr(v) / abs(mdd(v))
    H = {k: v[HOLDOUT:] for k, v in S.items()}
    N, NH = S["Nifty 50 TR"], H["Nifty 50 TR"]
    a_m = S["A lowvol30"].resample("ME").last().pct_change(); c_m = S["EW Nifty100 (control)"].resample("ME").last().pct_change()
    x = (a_m - c_m).dropna(); ta = x.mean() / x.std() * math.sqrt(len(x))

    print("\n=== PASS CRITERIA (docs/rounds/round-2.md) ===")
    a1 = cagr(H["A lowvol30"]) > cagr(NH) and cagr(H["A lowvol30"]) > cagr(H["EW Nifty100 (control)"])
    a2 = ta > T_BAR
    a3 = mdd(H["A lowvol30"]) > mdd(NH)
    print(f"A: hold-out CAGR {cagr(H['A lowvol30']):.1%} vs Nifty {cagr(NH):.1%} / EW {cagr(H['EW Nifty100 (control)']):.1%}: {'PASS' if a1 else 'FAIL'}")
    print(f"   monthly excess vs EW {x.mean():.2%}, t={ta:.2f} > {T_BAR}: {'PASS' if a2 else 'FAIL'}")
    print(f"   hold-out MaxDD {mdd(H['A lowvol30']):.1%} better than Nifty {mdd(NH):.1%}: {'PASS' if a3 else 'FAIL'}")
    print("   A OVERALL:", "PASS" if a1 and a2 and a3 else "FAIL")
    for k in ["B timed Nifty", "C lowvol+timing"]:
        v, vh = S[k], H[k]
        c1, c2, c3 = mar(v) > mar(N), mdd(vh) >= mdd(NH) + 0.05, cagr(v) >= cagr(N) - 0.02
        print(f"{k[0]}: full MAR {mar(v):.2f} > Nifty {mar(N):.2f}: {'PASS' if c1 else 'FAIL'}; "
              f"hold-out MaxDD {mdd(vh):.1%} >=5pt better than {mdd(NH):.1%}: {'PASS' if c2 else 'FAIL'}; "
              f"full CAGR {cagr(v):.1%} within 2pt of {cagr(N):.1%}: {'PASS' if c3 else 'FAIL'}  -> {'PASS' if c1 and c2 and c3 else 'FAIL'}")
    yearly = pd.DataFrame({k: v.resample("YE").last().pct_change() for k, v in S.items()})
    yearly.iloc[0] = [v.resample("YE").last().iloc[0] / v.iloc[0] - 1 for v in S.values()]
    print("\ncalendar-year %:\n", (yearly * 100).round(1).set_axis(yearly.index.year).to_string())
    pd.DataFrame(S).to_csv(Path(__file__).parent / "results" / "equity_round2.csv")


if __name__ == "__main__":
    main()
