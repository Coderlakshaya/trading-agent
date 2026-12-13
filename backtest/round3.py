"""Round 3 (docs/rounds/round-3.md): six pre-registered tests, US + India. Run once."""
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import backtest as bt  # noqa: E402

HOLDOUT, T_BAR, C_US, C_IN = "2022-01-01", 2.65, 0.0005, 0.0010
ASSETS5 = ["SPY", "EFA", "IEF", "VNQ", "DBC"]
SECTORS = ["XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY"]


def px(sym):
    return bt.load(sym)


def month_ends(idx):
    return pd.DatetimeIndex(idx.to_series().groupby(idx.to_period("M")).max().values)


def sim(data, cal, rf, weight_fn, cost):
    """Signals at month-end close; trades at next open. weights: dict asset->w (rest = T-bills)."""
    me = set(month_ends(cal))
    O = {a: data[a].Open.reindex(cal).ffill() for a in data}
    C = {a: data[a].Close.reindex(cal).ffill() for a in data}
    vals, cash, pending, eq = {}, float(bt.CAPITAL), None, {}
    prev = None
    for t in cal:
        if prev is not None:
            for a in vals:
                vals[a] *= O[a][t] / C[a][prev]
            cash *= 1 + rf.asof(prev)
        if pending is not None:
            total = cash + sum(vals.values())
            target = {a: w * total for a, w in pending.items() if w > 0}
            turnover = sum(abs(target.get(a, 0) - vals.get(a, 0)) for a in set(target) | set(vals))
            vals = target
            cash = total - sum(target.values()) - turnover * cost
            pending = None
        for a in vals:
            vals[a] *= C[a][t] / O[a][t]
        eq[t] = cash + sum(vals.values())
        if t in me:
            pending = weight_fn(t)
        prev = t
    return pd.Series(eq)


def mret(series_close, t, months):
    s = series_close.loc[:t]
    m = s.groupby(s.index.to_period("M")).last()
    return m.iloc[-1] / m.iloc[-1 - months] - 1 if len(m) > months else np.nan


def tstat(x):
    x = pd.Series(x).dropna()
    return x.mean() / x.std() * math.sqrt(len(x)) if len(x) > 2 and x.std() > 0 else float("nan")


def cagr(v):
    y = (v.index[-1] - v.index[0]).days / 365.25
    return (v.iloc[-1] / v.iloc[0]) ** (1 / y) - 1


def mdd(v):
    return (v / v.cummax() - 1).min()


def sharpe(v):
    r = v.pct_change().dropna()
    return r.mean() / r.std() * math.sqrt(252)


def table(named, start):
    rows = []
    for lbl, s, e in [(f"{start[:4]}-2021", start, HOLDOUT), ("2022-now HOLD-OUT", HOLDOUT, None), (f"full {start[:4]}-now", start, None)]:
        for k, v in named.items():
            rows.append({"who": k, **bt.stats(v[s:e] if e else v[s:], lbl)})
    return pd.DataFrame(rows).to_string(index=False)


def verdict(name, checks):
    ok = all(c for _, c in checks)
    print(f"{name}: " + "; ".join(f"{d} -> {'PASS' if c else 'FAIL'}" for d, c in checks) + f"  ==> {'PASS' if ok else 'FAIL'}")
    return ok


def main():
    rf_y = px("^IRX").Close / 100
    rf = (rf_y / 252).clip(lower=0)
    spy = px("SPY")
    cal = spy.index
    results = {}

    # ---- U1 multi-asset trend ---------------------------------------------------------
    d5 = {a: px(a) for a in ASSETS5}
    def gtaa(t):
        w = {}
        for a in ASSETS5:
            s = d5[a].Close.loc[:t]
            m = s.groupby(s.index.to_period("M")).last()
            w[a] = 0.2 if len(m) >= 10 and m.iloc[-1] > m.iloc[-10:].mean() else 0.0
        return w
    c1 = cal[cal >= "2006-12-01"]
    u1 = sim(d5, c1, rf, gtaa, C_US)["2007-01-01":]
    ew5 = sim(d5, c1, rf, lambda t: {a: 0.2 for a in ASSETS5}, C_US)["2007-01-01":]
    spy1 = sim({"SPY": spy}, c1, rf, lambda t: {"SPY": 1.0}, C_US)["2007-01-01":]
    print("\n=== U1 multi-asset trend (GTAA-5) ===\n" + table({"U1 GTAA-5 timed": u1, "EW-5 buy&hold": ew5, "SPY": spy1}, "2007-01-01"))
    H = lambda v: v[HOLDOUT:]
    results["U1"] = verdict("U1", [
        (f"full MAR {cagr(u1)/abs(mdd(u1)):.2f} > EW-5 {cagr(ew5)/abs(mdd(ew5)):.2f}", cagr(u1) / abs(mdd(u1)) > cagr(ew5) / abs(mdd(ew5))),
        (f"hold-out DD {mdd(H(u1)):.1%} >=5pt better than {mdd(H(ew5)):.1%}", mdd(H(u1)) >= mdd(H(ew5)) + 0.05),
        (f"full CAGR {cagr(u1):.1%} >= EW-5 {cagr(ew5):.1%} - 2pt", cagr(u1) >= cagr(ew5) - 0.02)])

    # ---- U2 dual momentum ------------------------------------------------------------
    d2 = {a: px(a) for a in ["SPY", "EFA", "IEF"]}
    tb = (1 + rf).cumprod()
    def gem(t):
        r_spy, r_efa = mret(d2["SPY"].Close, t, 12), mret(d2["EFA"].Close, t, 12)
        r_tb = mret(tb, t, 12)
        if np.isnan(r_efa) or np.isnan(r_tb):
            return {"SPY": 1.0}
        if r_spy > r_tb:
            return {"SPY": 1.0} if r_spy >= r_efa else {"EFA": 1.0}
        return {"IEF": 1.0}
    c2 = cal[cal >= "2002-12-01"]
    u2 = sim(d2, c2, rf, gem, C_US)["2003-01-01":]
    spy2 = sim({"SPY": spy}, c2, rf, lambda t: {"SPY": 1.0}, C_US)["2003-01-01":]
    print("\n=== U2 dual momentum (GEM) ===\n" + table({"U2 GEM": u2, "SPY": spy2}, "2003-01-01"))
    x2 = (u2.resample("ME").last().pct_change() - spy2.resample("ME").last().pct_change()).dropna()
    results["U2"] = verdict("U2", [
        (f"hold-out CAGR {cagr(H(u2)):.1%} > SPY {cagr(H(spy2)):.1%}", cagr(H(u2)) > cagr(H(spy2))),
        (f"full Sharpe {sharpe(u2):.2f} > SPY {sharpe(spy2):.2f}", sharpe(u2) > sharpe(spy2)),
        (f"monthly excess {x2.mean():.2%} t={tstat(x2):.2f} > {T_BAR}", tstat(x2) > T_BAR)])

    # ---- U3 sector momentum ----------------------------------------------------------
    d3 = {a: px(a) for a in SECTORS}
    def secmom(t):
        sc = {}
        for a in SECTORS:
            s = d3[a].Close.loc[:t]
            m = s.groupby(s.index.to_period("M")).last()
            if len(m) >= 13:
                sc[a] = m.iloc[-2] / m.iloc[-13] - 1
        top = sorted(sc, key=sc.get, reverse=True)[:3]
        return {a: 1 / 3 for a in top} if top else {a: 1 / 9 for a in SECTORS}
    c3 = cal[cal >= "2000-12-01"]
    u3 = sim(d3, c3, rf, secmom, C_US)["2001-01-01":]
    ew9 = sim(d3, c3, rf, lambda t: {a: 1 / 9 for a in SECTORS}, C_US)["2001-01-01":]
    spy3 = sim({"SPY": spy}, c3, rf, lambda t: {"SPY": 1.0}, C_US)["2001-01-01":]
    print("\n=== U3 sector momentum ===\n" + table({"U3 top-3 sectors": u3, "EW-9 sectors": ew9, "SPY": spy3}, "2001-01-01"))
    x3 = (u3.resample("ME").last().pct_change() - ew9.resample("ME").last().pct_change()).dropna()
    results["U3"] = verdict("U3", [
        (f"hold-out CAGR {cagr(H(u3)):.1%} > EW-9 {cagr(H(ew9)):.1%} & SPY {cagr(H(spy3)):.1%}", cagr(H(u3)) > max(cagr(H(ew9)), cagr(H(spy3)))),
        (f"monthly excess vs EW-9 {x3.mean():.2%} t={tstat(x3):.2f} > {T_BAR}", tstat(x3) > T_BAR)])

    # ---- U4 RSI(2) on SPY ------------------------------------------------------------
    c = spy.Close
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1 / 2, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / 2, adjust=False).mean()
    rsi = 100 - 100 / (1 + up / dn)
    sma200, sma5 = c.rolling(200).mean(), c.rolling(5).mean()
    trades, inpos, entry_px, entry_t = [], False, None, None
    dates = c.index
    for i in range(201, len(dates) - 1):
        t, nxt = dates[i], dates[i + 1]
        if not inpos and c[t] > sma200[t] and rsi[t] < 10:
            inpos, entry_px, entry_t = True, spy.Open[nxt], nxt
        elif inpos and c[t] > sma5[t]:
            trades.append((entry_t, spy.Open[nxt] / entry_px - 1 - 2 * C_US, (nxt - entry_t).days))
            inpos = False
    tr = pd.DataFrame(trades, columns=["entry", "ret", "days"])
    th = tr[tr.entry >= HOLDOUT]
    in_mkt = tr.days.sum() / ((dates[-1] - dates[201]).days)
    print(f"\n=== U4 RSI(2) SPY ===\ntrades {len(tr)}, win {(tr.ret > 0).mean():.0%}, mean net {tr.ret.mean():.2%}, "
          f"t={tstat(tr.ret):.2f}; hold-out trades {len(th)}, mean {th.ret.mean():.2%}, t={tstat(th.ret):.2f}; "
          f"time in market {in_mkt:.0%}; compounded {((1 + tr.ret).prod() ** (365.25 / (dates[-1] - dates[201]).days) - 1):.1%}/yr "
          f"(vs SPY {cagr(c[dates[201]:]):.1%}/yr fully invested)")
    results["U4"] = verdict("U4", [
        (f"full mean-trade t={tstat(tr.ret):.2f} > {T_BAR}", tstat(tr.ret) > T_BAR),
        (f"hold-out mean trade {th.ret.mean():.2%} > 0", th.ret.mean() > 0)])

    # ---- U5/U6 turn of the month -----------------------------------------------------
    def tom(series, cost, rf_daily, label, start):
        s = series[start:]
        r = s.pct_change().dropna()
        idx = s.index
        per = idx.to_period("M")
        pos_in_month = pd.Series(idx.to_series().groupby(per).cumcount().values, index=idx)
        n_in_month = pd.Series(idx.to_series().groupby(per).transform("count").values, index=idx)
        is_tom = (pos_in_month <= 2) | (pos_in_month == n_in_month - 1)
        is_tom = is_tom.reindex(r.index)
        a, b = r[is_tom], r[~is_tom]
        tw = (a.mean() - b.mean()) / math.sqrt(a.var() / len(a) + b.var() / len(b))
        rh = r[HOLDOUT:]; ih = is_tom[HOLDOUT:]
        dh = rh[ih].mean() - rh[~ih].mean()
        # net strategy: in market on TOM days, else cash; cost per entry/exit
        entries = (is_tom & ~is_tom.shift(1, fill_value=False)).astype(int)
        exits = (~is_tom & is_tom.shift(1, fill_value=False)).astype(int)
        rfd = rf_daily.reindex(r.index).ffill().fillna(0)
        strat = np.where(is_tom, r, rfd) - (entries + exits) * cost
        eq_s = pd.Series(np.cumprod(1 + strat), index=r.index)
        eq_b = (1 + r).cumprod()
        print(f"\n=== {label} TOM ({start[:4]}-now) ===\nTOM days {len(a)}: mean {a.mean():.3%}/day vs other {len(b)}: {b.mean():.3%}/day; "
              f"Welch t={tw:.2f}; hold-out diff {dh:.3%}/day\n"
              f"net TOM-only strategy: CAGR {cagr(eq_s):.1%}, MaxDD {mdd(eq_s):.1%}, Sharpe {sharpe(eq_s):.2f}, in market ~{is_tom.mean():.0%} "
              f"| buy&hold: CAGR {cagr(eq_b):.1%}, MaxDD {mdd(eq_b):.1%}, Sharpe {sharpe(eq_b):.2f}")
        return [(f"Welch t={tw:.2f} > {T_BAR}", tw > T_BAR), (f"hold-out diff {dh:.3%} > 0", dh > 0)]

    results["U5"] = verdict("U5", tom(spy.Close, C_US, rf, "U5 US SPY", "1994-01-01"))
    nifty = px("^NSEI").Close
    rf_in = pd.Series(0.055 / 252, index=nifty.index)
    results["U6"] = verdict("U6", tom(nifty, C_IN, rf_in, "U6 India Nifty", "2008-02-01"))

    print("\nSUMMARY:", {k: ("PASS" if v else "FAIL") for k, v in results.items()})
    pd.DataFrame({"U1": u1, "EW5": ew5}).to_csv(Path(__file__).parent / "results" / "equity_round3_u1.csv")


if __name__ == "__main__":
    main()
