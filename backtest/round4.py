"""Round 4 (docs/rounds/round-4.md): crypto + gold, four pre-registered tests. Run once."""
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import backtest as bt  # noqa: E402
import round3 as r3  # noqa: E402

HOLDOUT, T_BAR = "2022-01-01", 2.5
C_CRYPTO, C_GLD, C_IN = 0.0015, 0.0005, 0.0010


def welch(a, b):
    return (a.mean() - b.mean()) / math.sqrt(a.var() / len(a) + b.var() / len(b))


def ann(r, periods):
    """Stats from periodic returns."""
    eq = (1 + r).cumprod()
    yrs = len(r) / periods
    cagr = eq.iloc[-1] ** (1 / yrs) - 1
    dd = (eq / eq.cummax() - 1).min()
    sh = r.mean() / r.std() * math.sqrt(periods)
    return cagr, dd, sh


def show(label, rows):
    print(f"\n=== {label} ===")
    print(f"{'who':22s}{'period':18s}{'CAGR':>8s}{'MaxDD':>8s}{'Sharpe':>8s}")
    for who, per, (c, d, s) in rows:
        print(f"{who:22s}{per:18s}{c:8.1%}{d:8.1%}{s:8.2f}")


def timed(r, pos, rf, cost):
    """pos already lagged (decided at the previous close). Cost on every change of position."""
    trades = pos.diff().abs().fillna(pos.iloc[0])
    return pos * r + (1 - pos) * rf - trades * cost


def main():
    res = {}
    rf_ann = (r3.px("^IRX").Close / 100).clip(lower=0)

    # ---- C1 / C2 bitcoin ----------------------------------------------------------------
    btc = r3.px("BTC-USD").Close["2015-01-01":]
    rfd = rf_ann.reindex(btc.index).ffill().bfill() / 365
    r = btc.pct_change().dropna()
    sma50 = btc.rolling(50).mean()
    pos1 = (btc > sma50).astype(float).shift(1).reindex(r.index)
    ok = sma50.shift(1).reindex(r.index).notna()
    r, pos1, rf1 = r[ok], pos1[ok], rfd.reindex(r.index)[ok]
    s1 = timed(r, pos1, rf1, C_CRYPTO)
    t1 = welch(r[pos1 == 1], r[pos1 == 0])
    H = lambda x: x[HOLDOUT:]
    rows = []
    for per, f in [("full 2015-now", lambda x: x), ("2022-now HOLD-OUT", H)]:
        rows += [("C1 BTC > 50d SMA", per, ann(f(s1), 365)), ("BTC buy&hold", per, ann(f(r), 365))]
    show("C1 Bitcoin 50-day MA trend", rows)
    print(f"next-day mean when above MA {r[pos1==1].mean():.3%} (n={int((pos1==1).sum())}) vs below "
          f"{r[pos1==0].mean():.3%} (n={int((pos1==0).sum())}); Welch t={t1:.2f}; "
          f"switches/yr {pos1.diff().abs().sum() / (len(r)/365):.0f}; time in BTC {pos1.mean():.0%}")
    res["C1"] = r3.verdict("C1", [
        (f"t={t1:.2f} > {T_BAR}", t1 > T_BAR),
        (f"full Sharpe {ann(s1,365)[2]:.2f} > B&H {ann(r,365)[2]:.2f}", ann(s1, 365)[2] > ann(r, 365)[2]),
        (f"hold-out Sharpe {ann(H(s1),365)[2]:.2f} > B&H {ann(H(r),365)[2]:.2f}", ann(H(s1), 365)[2] > ann(H(r), 365)[2])])

    wk = btc.resample("W-SUN").last()
    rw = wk.pct_change().dropna()["2015-01-18":]
    rfw = rf_ann.resample("W-SUN").last().reindex(rw.index).ffill().bfill() / 52
    pos2 = (rw > 0).astype(float).shift(1).dropna()
    rw2, rfw2 = rw.reindex(pos2.index), rfw.reindex(pos2.index)
    s2 = timed(rw2, pos2, rfw2, C_CRYPTO)
    t2 = welch(rw2[pos2 == 1], rw2[pos2 == 0])
    rows = []
    for per, f in [("full 2015-now", lambda x: x), ("2022-now HOLD-OUT", H)]:
        rows += [("C2 BTC weekly TSMOM", per, ann(f(s2), 52)), ("BTC buy&hold", per, ann(f(rw2), 52))]
    show("C2 Bitcoin weekly momentum", rows)
    print(f"next-week mean after up week {rw2[pos2==1].mean():.2%} vs after down week {rw2[pos2==0].mean():.2%}; Welch t={t2:.2f}")
    res["C2"] = r3.verdict("C2", [
        (f"t={t2:.2f} > {T_BAR}", t2 > T_BAR),
        (f"full Sharpe {ann(s2,52)[2]:.2f} > B&H {ann(rw2,52)[2]:.2f}", ann(s2, 52)[2] > ann(rw2, 52)[2]),
        (f"hold-out Sharpe {ann(H(s2),52)[2]:.2f} > B&H {ann(H(rw2),52)[2]:.2f}", ann(H(s2), 52)[2] > ann(H(rw2), 52)[2])])

    # ---- G1 gold trend ------------------------------------------------------------------
    gld = r3.px("GLD")
    cal = gld.index[gld.index >= "2005-10-01"]
    rf = (rf_ann / 252)

    def gtrend(t):
        s = gld.Close.loc[:t]
        m = s.groupby(s.index.to_period("M")).last()
        return {"GLD": 1.0} if len(m) >= 10 and m.iloc[-1] > m.iloc[-10:].mean() else {}
    g1 = r3.sim({"GLD": gld}, cal, rf, gtrend, C_GLD)["2006-01-01":]
    gbh = r3.sim({"GLD": gld}, cal, rf, lambda t: {"GLD": 1.0}, C_GLD)["2006-01-01":]
    print("\n=== G1 gold trend (GLD, 10-month SMA) ===\n" + r3.table({"G1 GLD timed": g1, "GLD buy&hold": gbh}, "2006-01-01"))
    mar = lambda v: r3.cagr(v) / abs(r3.mdd(v))
    res["G1"] = r3.verdict("G1", [
        (f"full MAR {mar(g1):.2f} > B&H {mar(gbh):.2f}", mar(g1) > mar(gbh)),
        (f"hold-out DD {r3.mdd(H(g1)):.1%} >=5pt better than {r3.mdd(H(gbh)):.1%}", r3.mdd(H(g1)) >= r3.mdd(H(gbh)) + 0.05),
        (f"full CAGR {r3.cagr(g1):.1%} >= B&H {r3.cagr(gbh):.1%} - 2pt", r3.cagr(g1) >= r3.cagr(gbh) - 0.02)])

    # ---- G2 gold as diversifier (INR) ---------------------------------------------------
    nifty = r3.px("^NSEI").Close
    idx = nifty.index[nifty.index >= "2009-01-01"]
    yrs = np.asarray((idx - idx[0]).days) / 365.25
    n_tr = nifty.reindex(idx) * (1 + bt.NIFTY_DIV_YIELD) ** yrs
    g_inr = (gld.Close * r3.px("INR=X").Close.reindex(gld.index).ffill()).reindex(idx).ffill()
    rn, rg = n_tr.pct_change().fillna(0), g_inr.pct_change().fillna(0)
    vals, eq, last_year = np.array([0.8, 0.2]) * 100.0, [], None
    for t, a, b in zip(idx, rn, rg):
        vals = vals * [1 + a, 1 + b]
        if last_year is not None and t.year != last_year:       # first trading day of the year
            tot = vals.sum(); tgt = np.array([0.8, 0.2]) * tot
            vals = tgt - np.abs(tgt - vals).sum() * C_IN * np.array([0.8, 0.2])
        last_year = t.year
        eq.append(vals.sum())
    mix = pd.Series(eq, index=idx)
    nif = n_tr / n_tr.iloc[0] * 100
    print("\n=== G2 80% Nifty + 20% gold (INR), annual rebalance ===\n"
          + r3.table({"80/20 Nifty+Gold": mix, "100% Nifty TR": nif, "Gold INR": g_inr / g_inr.iloc[0] * 100}, "2009-01-01"))
    print(f"daily correlation Nifty vs gold(INR): {rn.corr(rg):.2f}")
    res["G2"] = r3.verdict("G2", [
        (f"full Sharpe {r3.sharpe(mix):.2f} > Nifty {r3.sharpe(nif):.2f}", r3.sharpe(mix) > r3.sharpe(nif)),
        (f"full MAR {mar(mix):.2f} > Nifty {mar(nif):.2f}", mar(mix) > mar(nif)),
        (f"hold-out DD {r3.mdd(H(mix)):.1%} better than {r3.mdd(H(nif)):.1%}", r3.mdd(H(mix)) > r3.mdd(H(nif)))])

    print("\nSUMMARY:", {k: ("PASS" if v else "FAIL") for k, v in res.items()})


if __name__ == "__main__":
    main()
