"""Round 6 (docs/rounds/round-6.md): do the winners travel? I1, I2, I3 (India) and C3 (Ethereum). Run once."""
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import backtest as bt  # noqa: E402
import round4 as r4  # noqa: E402
import round5 as r5  # noqa: E402

HOLDOUT, T_BAR = pd.Timestamp("2022-01-01"), 3.05
C_IN, C_CRYPTO, CASH_IN, DIV = 0.0010, 0.0015, 0.055, 0.013
START = pd.Timestamp("2009-01-01")


def stats(r, rf, periods):
    """CAGR, MaxDD, excess-over-cash Sharpe, MAR from periodic returns."""
    eq = (1 + r).cumprod()
    yrs = len(r) / periods
    cagr = eq.iloc[-1] ** (1 / yrs) - 1
    dd = (eq / eq.cummax() - 1).min()
    ex = r - rf.reindex(r.index) if isinstance(rf, pd.Series) else r - rf
    sh = ex.mean() / ex.std() * math.sqrt(periods)
    return dict(cagr=cagr, dd=dd, sh=sh, mar=cagr / abs(dd) if dd else float("nan"))


def show(title, rows):
    print(f"\n=== {title} ===")
    print(f"{'who':26s}{'period':16s}{'CAGR':>8s}{'MaxDD':>8s}{'xSharpe':>9s}{'MAR':>7s}")
    for who, per, s in rows:
        print(f"{who:26s}{per:16s}{s['cagr']:8.1%}{s['dd']:8.1%}{s['sh']:9.2f}{s['mar']:7.2f}")


def nifty_daily(data):
    c = data["^NSEI"].Close
    return c.pct_change() + DIV / 252


# ---------------------------------------------------------------- I1 RSI(2) on Nifty
def i1(data, cost=C_IN, verbose=True):
    px = data["^NSEI"]
    c, o = px.Close, px.Open
    sma200, sma5, rsi = c.rolling(200).mean(), c.rolling(5).mean(), r5.rsi(c, 2)
    idx = c.index
    trades, holding, pending, entry = [], False, None, None
    for i, t in enumerate(idx):
        if pending == "BUY":
            entry, holding = (t, o[t]), True
        elif pending == "SELL":
            days = (t - entry[0]).days
            ret = (o[t] / entry[1]) * (1 - cost) / (1 + cost) - 1 + DIV * days / 365
            trades.append((entry[0], t, ret))
            holding = False
        pending = None
        if t < START or i + 1 >= len(idx) or np.isnan(sma200[t]):
            continue
        if not holding and c[t] > sma200[t] and rsi[t] < 10:
            pending = "BUY"
        elif holding and c[t] > sma5[t]:
            pending = "SELL"
    tr = pd.DataFrame(trades, columns=["entry", "exit", "ret"]).set_index("entry")
    t = r5.r4.r3.tstat(tr.ret)
    ho = tr[tr.index >= HOLDOUT].ret
    if verbose:
        yrs = (idx[-1] - START).days / 365.25
        in_mkt = sum((b - a).days for a, b, _ in trades) / (idx[-1] - START).days
        print(f"\n=== I1: RSI(2) dip-buying on Nifty 50 (2009 -> {idx[-1].date()}) ===")
        print(f"{len(tr)} trades ({len(tr) / yrs:.1f}/yr), wins {(tr.ret > 0).mean():.0%}, mean net {tr.ret.mean():+.2%}, "
              f"median {tr.ret.median():+.2%}, worst {tr.ret.min():+.1%}, t = {t:.2f}; in market {in_mkt:.0%} of days")
        print(f"hold-out: {len(ho)} trades, mean {ho.mean():+.2%}, wins {(ho > 0).mean():.0%}")
        by5 = tr.ret.groupby((tr.index.year - 2009) // 5 * 5 + 2009).agg(["count", "mean"])
        print("by 5-year block: " + ", ".join(f"{y}: {m:+.2%} (n={n})" for y, (n, m) in by5.iterrows()))
    return t, ho.mean(), tr


# ---------------------------------------------------------------- I2 vol-managed Nifty
def i2(data, target=0.15, verbose=True):
    r = nifty_daily(data)
    raw = data["^NSEI"].Close.pct_change()
    idx = r.index
    me = idx.to_series().groupby(idx.to_period("M")).max()
    vol = raw.rolling(21).std() * math.sqrt(252)
    w_me = (target / vol.reindex(me.values)).clip(upper=1.0)
    w = w_me.reindex(idx).shift(1).ffill()                  # set at month-end close, applies from next day
    rf = CASH_IN / 252
    trade = w.diff().abs().fillna(0)
    strat = (w * r + (1 - w) * rf - trade * C_IN)[idx >= START].dropna()
    bh = r[strat.index]
    H = strat.index >= HOLDOUT
    s_f, b_f, s_h, b_h = stats(strat, rf, 252), stats(bh, rf, 252), stats(strat[H], rf, 252), stats(bh[H], rf, 252)
    if verbose:
        show(f"I2: vol-managed Nifty, target {target:.0%} (2009 -> {idx[-1].date()})", [
            ("vol-managed", "full", s_f), ("buy & hold", "full", b_f), ("vol-managed", "HOLD-OUT", s_h), ("buy & hold", "HOLD-OUT", b_h)])
        print(f"average Nifty weight {w[strat.index].mean():.0%}")
    return s_f, b_f, s_h, b_h


# ---------------------------------------------------------------- I3 Indian multi-asset trend
def i3(data, sma_months=10, verbose=True):
    nifty = data["^NSEI"].Close
    idx = nifty.index
    usdinr = data["INR=X"].Close
    gold = (data["GLD"].Close * usdinr.reindex(data["GLD"].index).ffill()).reindex(idx).ffill()
    spx = (data["SPY"].Close * usdinr.reindex(data["SPY"].index).ffill()).reindex(idx).ffill()
    lvl = pd.DataFrame({"NIFTY": nifty * (1 + DIV) ** (np.arange(len(idx)) / 252), "GOLD": gold, "SPX": spx}).dropna()
    idx = lvl.index
    rets = lvl.pct_change().fillna(0)
    me = set(idx.to_series().groupby(idx.to_period("M")).max())
    m_close = lvl[lvl.index.isin(me)]
    sig = m_close > m_close.rolling(sma_months).mean()
    rf = CASH_IN / 252

    def sim(trend):
        vals, eq, cur = None, [], None
        for t in idx:
            if vals is not None:
                vals = vals * (1 + np.append(rets.loc[t].values, rf))
            if t >= START and vals is None:
                vals = np.zeros(4)
                vals[3] = 1.0
            if vals is None:
                continue
            eq.append((t, vals.sum()))
            if t in me and t >= START:
                tot = vals.sum()
                on = sig.loc[t].values if trend else np.array([True] * 3)
                tgt = np.append(np.where(on, tot / 3, 0.0), tot / 3 * (~on).sum())
                tot -= np.abs(tgt - vals)[:3].sum() * C_IN
                vals = tgt / tgt.sum() * tot
        return pd.Series(dict(eq)).pct_change().dropna()

    s, b = sim(True), sim(False)
    H = s.index >= HOLDOUT
    s_f, b_f, s_h, b_h = stats(s, rf, 252), stats(b, rf, 252), stats(s[H], rf, 252), stats(b[H], rf, 252)
    if verbose:
        n_f = stats(rets.NIFTY[s.index], rf, 252)
        show(f"I3: Nifty/gold/S&P500 in INR, {sma_months}-month trend (2009 -> {idx[-1].date()})", [
            ("trend (1/3 each)", "full", s_f), ("EW-3 always in", "full", b_f), ("Nifty alone", "full", n_f),
            ("trend (1/3 each)", "HOLD-OUT", s_h), ("EW-3 always in", "HOLD-OUT", b_h)])
        print(f"share of asset-months in cash: {1 - sig[sig.index >= START].values.mean():.0%}")
    return s_f, b_f, s_h, b_h


# ---------------------------------------------------------------- C3 Ethereum trend
def c3(data, ma=50, verbose=True):
    eth = data["ETH-USD"].Close
    r = eth.pct_change()
    sma = eth.rolling(ma).mean()
    above = (eth > sma).where(sma.notna())
    pos = above.shift(1)                                       # decided at yesterday's close
    rf = (data["^IRX"].Close / 100 / 365).clip(lower=0).reindex(eth.index).ffill().bfill()
    ok = pos.notna() & r.notna()
    r, pos, rf = r[ok], pos[ok].astype(float), rf[ok]
    t = r4.welch(r[pos == 1], r[pos == 0])
    strat = r4.timed(r, pos, rf, C_CRYPTO)
    H = strat.index >= HOLDOUT
    s_f, b_f, s_h, b_h = stats(strat, rf, 365), stats(r, rf, 365), stats(strat[H], rf, 365), stats(r[H], rf, 365)
    if verbose:
        show(f"C3: ETH {ma}-day trend ({strat.index[0].date()} -> {strat.index[-1].date()})", [
            ("ETH trend", "full", s_f), ("ETH buy & hold", "full", b_f), ("ETH trend", "HOLD-OUT", s_h), ("ETH buy & hold", "HOLD-OUT", b_h)])
        print(f"next-day return above MA {r[pos == 1].mean():+.3%} vs below {r[pos == 0].mean():+.3%}, t = {t:.2f}; "
              f"in market {pos.mean():.0%}; round trips/yr {pos.diff().abs().sum() / 2 / (len(pos) / 365):.1f}")
    return t, s_f, b_f, s_h, b_h


def main():
    data = {s: bt.load(s) for s in ["^NSEI", "GLD", "SPY", "INR=X", "ETH-USD", "^IRX"]}
    V = r5.r4.r3.verdict
    res = {}
    t, ho, _ = i1(data)
    res["I1"] = V("I1", [(f"t {t:.2f} > {T_BAR}", t > T_BAR), (f"hold-out mean {ho:+.2%} > 0", ho > 0)])
    s_f, b_f, s_h, b_h = i2(data)
    res["I2"] = V("I2", [(f"xSharpe {s_f['sh']:.2f} > B&H {b_f['sh']:.2f}", s_f["sh"] > b_f["sh"]),
                         (f"hold-out xSharpe {s_h['sh']:.2f} > {b_h['sh']:.2f}", s_h["sh"] > b_h["sh"]),
                         (f"MaxDD {s_f['dd']:.1%} >=5pt better than {b_f['dd']:.1%}", s_f["dd"] >= b_f["dd"] + 0.05)])
    s_f, b_f, s_h, b_h = i3(data)
    res["I3"] = V("I3", [(f"MAR {s_f['mar']:.2f} > EW-3 {b_f['mar']:.2f}", s_f["mar"] > b_f["mar"]),
                         (f"hold-out DD {s_h['dd']:.1%} >=5pt better than {b_h['dd']:.1%}", s_h["dd"] >= b_h["dd"] + 0.05),
                         (f"CAGR {s_f['cagr']:.1%} >= EW-3 {b_f['cagr']:.1%} - 2pt", s_f["cagr"] >= b_f["cagr"] - 0.02)])
    t, s_f, b_f, s_h, b_h = c3(data)
    res["C3"] = V("C3", [(f"t {t:.2f} > {T_BAR}", t > T_BAR), (f"xSharpe {s_f['sh']:.2f} > B&H {b_f['sh']:.2f}", s_f["sh"] > b_f["sh"]),
                         (f"hold-out xSharpe {s_h['sh']:.2f} > {b_h['sh']:.2f}", s_h["sh"] > b_h["sh"])])

    print("\n--- robustness (reported, NOT tests) ---")
    t3, ho3, tr3 = i1(data, cost=3 * C_IN, verbose=False)
    print(f"I1 tripled costs: mean {tr3.ret.mean():+.2%}, t {t3:.2f}, hold-out {ho3:+.2%}")
    for tg in (0.12, 0.20):
        s_f, b_f, s_h, b_h = i2(data, target=tg, verbose=False)
        print(f"I2 target {tg:.0%}: xSharpe {s_f['sh']:.2f} vs {b_f['sh']:.2f}, hold-out {s_h['sh']:.2f} vs {b_h['sh']:.2f}, DD {s_f['dd']:.1%} vs {b_f['dd']:.1%}")
    s_f, b_f, s_h, b_h = i3(data, sma_months=6, verbose=False)
    print(f"I3 6-month SMA: MAR {s_f['mar']:.2f} vs {b_f['mar']:.2f}, hold-out DD {s_h['dd']:.1%} vs {b_h['dd']:.1%}, CAGR {s_f['cagr']:.1%} vs {b_f['cagr']:.1%}")
    for ma in (20, 100):
        t, s_f, b_f, s_h, b_h = c3(data, ma=ma, verbose=False)
        print(f"C3 {ma}-day MA: t {t:.2f}, xSharpe {s_f['sh']:.2f} vs {b_f['sh']:.2f}, hold-out {s_h['sh']:.2f} vs {b_h['sh']:.2f}")
    print("\nSUMMARY:", {k: ("PASS" if v else "FAIL") for k, v in res.items()})


if __name__ == "__main__":
    main()
