"""Round 7 (docs/rounds/round-7.md): T1 Nasdaq trend, T2 oil+silver trend, D1 risk parity, D2 Permanent Portfolio. Run once."""
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import backtest as bt  # noqa: E402
import round6 as r6  # noqa: E402

DATA = Path(__file__).parent / "data"
HOLDOUT, COST = pd.Timestamp("2022-01-01"), 0.0005


def load(sym):
    return bt.load_full(sym)          # cached in backtest/data, downloaded on first use


def rf_daily(idx):
    irx = load("^IRX").Close
    return (irx / 100 / 252).clip(lower=0).reindex(idx).ffill().bfill()


def rebalanced(rets, weights_at, cost=COST):
    """rets: daily returns incl. a CASH column. weights_at: {date: weight Series}, applied after that day's close.
    Weights drift between rebalances. Returns daily portfolio returns from the first rebalance."""
    w, out, dates = None, {}, sorted(weights_at)
    first = dates[0]
    for t in rets.index[rets.index >= first]:
        if w is not None:
            grown = w * (1 + rets.loc[t])
            out[t] = grown.sum() - 1
            w = grown / grown.sum()
        if t in weights_at:
            tgt = weights_at[t].reindex(rets.columns).fillna(0)
            if w is not None:
                c = (tgt - w).drop("CASH").abs().sum() * cost
                out[t] -= c
            w = tgt
    return pd.Series(out)


def month_ends(idx, start):
    me = idx.to_series().groupby(idx.to_period("M")).max()
    return [t for t in me if t >= start]


def report(title, strat, bench, rf, blabel="benchmark"):
    H = strat.index >= HOLDOUT
    s_f, b_f = r6.stats(strat, rf, 252), r6.stats(bench[strat.index], rf, 252)
    s_h, b_h = r6.stats(strat[H], rf, 252), r6.stats(bench[strat.index][H], rf, 252)
    r6.show(title, [("strategy", "full", s_f), (blabel, "full", b_f), ("strategy", "HOLD-OUT", s_h), (blabel, "HOLD-OUT", b_h)])
    return s_f, b_f, s_h, b_h


# ---------------------------------------------------------------- T1
def t1(sma=200, next_open=False, verbose=True):
    q = load("QQQ")
    c = q.Close
    r = c.pct_change()
    if next_open:                                   # decided at close t, traded at open t+1: earn open->close of t+1 then close->close
        r_on = q.Open / c.shift(1) - 1              # overnight part missed/earned depends on prior position
    pos = (c > c.rolling(sma).mean()).astype(float).shift(1)
    rf = rf_daily(c.index)
    keep = c.index >= pd.Timestamp("2000-01-01")
    r, pos, rf = r[keep], pos[keep], rf[keep]
    if next_open:
        prev = pos.shift(1).fillna(pos.iloc[0])
        intraday = (1 + r) / (1 + r_on[keep]) - 1
        strat = prev * r_on[keep] + pos * intraday + (1 - prev) * rf * 0.5 + (1 - pos) * rf * 0.5 - pos.diff().abs().fillna(0) * COST
    else:
        strat = pos * r + (1 - pos) * rf - pos.diff().abs().fillna(0) * COST
    if not verbose:
        return r6.stats(strat, rf, 252), r6.stats(r, rf, 252), r6.stats(strat[strat.index >= HOLDOUT], rf, 252), r6.stats(r[r.index >= HOLDOUT], rf, 252)
    out = report(f"T1: QQQ {sma}-day trend (2000 -> {c.index[-1].date()})", strat, r, rf, "QQQ buy & hold")
    print(f"in market {pos.mean():.0%}; switches/yr {pos.diff().abs().sum() / (len(pos) / 252):.1f}")
    return out


# ---------------------------------------------------------------- T2
def t2(assets=("USO", "SLV"), verbose=True):
    px = pd.DataFrame({a: load(a).Close for a in assets}).dropna()
    rets = px.pct_change().fillna(0)
    rf = rf_daily(px.index)
    rets["CASH"] = rf
    mes = month_ends(px.index, px.index[0])
    m_close = px.loc[mes]
    sig = m_close > m_close.rolling(10).mean()
    valid = [t for t in mes if m_close.loc[:t].shape[0] >= 10]
    n = len(assets)
    tw, bw = {}, {}
    for t in valid:
        on = sig.loc[t]
        w = pd.Series({a: (1 / n if on[a] else 0.0) for a in assets})
        w["CASH"] = 1 - w.sum()
        tw[t] = w
        bw[t] = pd.Series({**{a: 1 / n for a in assets}, "CASH": 0.0})
    strat, bench = rebalanced(rets, tw), rebalanced(rets, bw)
    if not verbose:
        H = strat.index >= HOLDOUT
        return r6.stats(strat, rf, 252), r6.stats(bench, rf, 252), r6.stats(strat[H], rf, 252), r6.stats(bench[H], rf, 252)
    out = report(f"T2: {'+'.join(assets)} 10-month trend ({strat.index[0].date()} -> {strat.index[-1].date()})", strat, bench, rf,
                 f"{'/'.join(assets)} buy & hold")
    print(f"share of asset-months in cash: {1 - sig.loc[valid].values.mean():.0%}")
    return out


# ---------------------------------------------------------------- D1 / D2
def assets3():
    px = pd.DataFrame({a: load(a).Close for a in ("SPY", "TLT", "GLD")}).dropna()
    rets = px.pct_change().fillna(0)
    rf = rf_daily(px.index)
    rets["CASH"] = rf
    return px, rets, rf


def sixty_forty(rets, mes):
    return rebalanced(rets, {t: pd.Series({"SPY": 0.6, "TLT": 0.4, "GLD": 0.0, "CASH": 0.0}) for t in mes})


def d1(window=63, verbose=True):
    px, rets, rf = assets3()
    mes = month_ends(px.index, pd.Timestamp("2005-12-01"))
    vol = rets[["SPY", "TLT", "GLD"]].rolling(window).std()
    tw = {}
    for t in mes:
        iv = 1 / vol.loc[t]
        w = iv / iv.sum()
        w["CASH"] = 0.0
        tw[t] = w
    strat, bench = rebalanced(rets, tw), sixty_forty(rets, mes)
    if not verbose:
        H = strat.index >= HOLDOUT
        return r6.stats(strat, rf, 252), r6.stats(bench, rf, 252), r6.stats(strat[H], rf, 252), r6.stats(bench[H], rf, 252)
    out = report(f"D1: risk parity SPY/TLT/GLD, {window}-day vol ({strat.index[0].date()} -> {strat.index[-1].date()})", strat, bench, rf, "60/40")
    avg = pd.DataFrame(tw).T.mean()
    print("average weights: " + ", ".join(f"{k} {v:.0%}" for k, v in avg.items() if k != "CASH"))
    return out


def d2(monthly=False, verbose=True):
    px, rets, rf = assets3()
    mes = month_ends(px.index, pd.Timestamp("2005-12-01"))
    reb = mes if monthly else [t for t in mes if t.month == 12]
    pp = {t: pd.Series({"SPY": 0.25, "TLT": 0.25, "GLD": 0.25, "CASH": 0.25}) for t in reb}
    strat, bench = rebalanced(rets, pp), sixty_forty(rets, mes)
    strat = strat[strat.index > mes[0]]
    if not verbose:
        H = strat.index >= HOLDOUT
        return r6.stats(strat, rf, 252), r6.stats(bench[strat.index], rf, 252), r6.stats(strat[H], rf, 252), r6.stats(bench[strat.index][H], rf, 252)
    return report(f"D2: Permanent Portfolio 25x4 ({strat.index[0].date()} -> {strat.index[-1].date()})", strat, bench, rf, "60/40")


def main():
    V = r6.r5.r4.r3.verdict
    res = {}
    s_f, b_f, s_h, b_h = t1()
    res["T1"] = V("T1", [(f"MAR {s_f['mar']:.2f} > {b_f['mar']:.2f}", s_f["mar"] > b_f["mar"]),
                         (f"xSharpe {s_f['sh']:.2f} > {b_f['sh']:.2f}", s_f["sh"] > b_f["sh"]),
                         (f"hold-out DD {s_h['dd']:.1%} >=5pt better than {b_h['dd']:.1%}", s_h["dd"] >= b_h["dd"] + 0.05),
                         (f"CAGR {s_f['cagr']:.1%} >= {b_f['cagr']:.1%} - 2pt", s_f["cagr"] >= b_f["cagr"] - 0.02)])
    s_f, b_f, s_h, b_h = t2()
    res["T2"] = V("T2", [(f"MAR {s_f['mar']:.2f} > {b_f['mar']:.2f}", s_f["mar"] > b_f["mar"]),
                         (f"xSharpe {s_f['sh']:.2f} > {b_f['sh']:.2f}", s_f["sh"] > b_f["sh"]),
                         (f"hold-out DD {s_h['dd']:.1%} >=5pt better than {b_h['dd']:.1%}", s_h["dd"] >= b_h["dd"] + 0.05)])
    for name, fn in (("D1", d1), ("D2", d2)):
        s_f, b_f, s_h, b_h = fn()
        res[name] = V(name, [(f"xSharpe {s_f['sh']:.2f} > 60/40 {b_f['sh']:.2f}", s_f["sh"] > b_f["sh"]),
                             (f"MAR {s_f['mar']:.2f} > {b_f['mar']:.2f}", s_f["mar"] > b_f["mar"]),
                             (f"hold-out DD {s_h['dd']:.1%} >=5pt better than {b_h['dd']:.1%}", s_h["dd"] >= b_h["dd"] + 0.05)])

    print("\n--- robustness (reported, NOT tests) ---")
    for lbl, out in [("T1 100-day SMA", t1(sma=100, verbose=False)), ("T1 next-open fills", t1(next_open=True, verbose=False)),
                     ("T2 USO alone", t2(("USO",), verbose=False)), ("T2 SLV alone", t2(("SLV",), verbose=False)),
                     ("D1 21-day vol", d1(21, verbose=False)), ("D2 monthly rebalance", d2(True, verbose=False))]:
        s_f, b_f, s_h, b_h = out
        print(f"{lbl}: MAR {s_f['mar']:.2f} vs {b_f['mar']:.2f}; xSharpe {s_f['sh']:.2f} vs {b_f['sh']:.2f}; "
              f"hold-out DD {s_h['dd']:.1%} vs {b_h['dd']:.1%}; CAGR {s_f['cagr']:.1%} vs {b_f['cagr']:.1%}")
    print("\nSUMMARY:", {k: ("PASS" if v else "FAIL") for k, v in res.items()})


if __name__ == "__main__":
    main()
