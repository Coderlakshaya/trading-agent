"""Round 5 (docs/rounds/round-5.md): machine learning on Indian markets, three pre-registered tests. Run once.

Walk-forward: the model is retrained every January on rows whose outcome was known before that January,
then predicts the whole year blind.
"""
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, str(Path(__file__).parent))
import backtest as bt  # noqa: E402
import momentum as mom  # noqa: E402
import round4 as r4  # noqa: E402

HOLDOUT, T_BAR = "2022-01-01", 2.4
COST_IDX, COST_STK, CASH_YIELD, DIV = 0.0005, 0.0015, 0.055, 0.013


def model():
    return HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=200, min_samples_leaf=100,
                                          l2_regularization=1.0, random_state=0)


def rsi(c, n):
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)


# ---------------------------------------------------------------- M1 / M2 daily timing
def daily_features(px, vix, spy):
    c = px.Close
    idx = c.index
    r = c.pct_change()
    f = pd.DataFrame(index=idx)
    for n in (1, 2, 3, 5, 10, 20, 60):
        f[f"ret{n}"] = c.pct_change(n)
    f["rsi2"], f["rsi14"] = rsi(c, 2), rsi(c, 14)
    for n in (20, 50, 200):
        f[f"vs_sma{n}"] = c / c.rolling(n).mean() - 1
    f["vol20"] = r.rolling(20).std()
    f["volratio"] = r.rolling(5).std() / r.rolling(60).std()
    v = vix.Close.reindex(idx).ffill()
    f["vix"], f["vix_chg5"] = v, v.pct_change(5)
    # last US session that ENDED before this Indian session began (US date < Indian date)
    spy_r = spy.Close.pct_change()
    f["spy_prev"] = spy_r.reindex(idx - pd.Timedelta(days=1), method="ffill").values
    f["dow"] = idx.day_of_week
    month = idx.to_period("M")
    f["days_left"] = pd.Series(1, index=idx).groupby(month).cumcount(ascending=False).values
    return f


def walk_forward(X, y, first_oos_year, train_ok):
    """train_ok(year) -> boolean mask of rows allowed for training that year. Returns P(up) for OOS rows."""
    p = np.full(len(X), np.nan)
    complete = X.notna().all(axis=1).values
    yv = y.values
    models = {}
    for yr in range(first_oos_year, X.index[-1].year + 1):
        tr = np.asarray(train_ok(yr)) & complete & ~np.isnan(yv)
        te = (X.index.year == yr) & complete
        if te.sum() == 0:
            continue
        m = model().fit(X.values[tr], yv[tr].astype(int))
        p[te] = m.predict_proba(X.values[te])[:, 1]
        models[yr] = (m, tr)
    return pd.Series(p, index=X.index), models


def timing_test(name, sym, data, report):
    px = data[sym]
    X = daily_features(px, data["^INDIAVIX"], data["SPY"])
    ret = px.Close.pct_change()
    nxt = ret.shift(-1)                                    # return from close t to close t+1
    nxt_date = pd.Series(px.index, index=px.index).shift(-1)
    y = (nxt > 0).astype(float).where(nxt.notna())
    X = X[X.index >= "2009-01-01"]
    y, nxt, nxt_date = y.reindex(X.index), nxt.reindex(X.index), nxt_date.reindex(X.index)

    def train_ok(yr):
        return (nxt_date < pd.Timestamp(f"{yr}-01-01")).values

    p, models = walk_forward(X, y, 2013, train_ok)
    oos = p.dropna().index
    oos = oos[nxt.reindex(oos).notna()]

    def run(thr=0.5, cost=COST_IDX, r_next=nxt):
        pos = (p[oos] > thr).astype(float)
        rf = CASH_YIELD / 252
        rr = r_next[oos] + DIV / 252
        trades = pos.diff().abs().fillna(pos.iloc[0])
        strat = pos * rr + (1 - pos) * rf - trades * cost
        return pos, strat, rr

    pos, strat, bh = run()
    t = r4.welch(nxt[oos][pos == 1], nxt[oos][pos == 0])
    H = oos >= pd.Timestamp(HOLDOUT)
    s_full, b_full = r4.ann(strat, 252), r4.ann(bh, 252)
    s_ho, b_ho = r4.ann(strat[H], 252), r4.ann(bh[H], 252)
    acc = ((p[oos] > 0.5) == (nxt[oos] > 0)).mean()
    r4.show(f"{name}: {sym} next-day ML timing (OOS {oos[0].date()} -> {oos[-1].date()})", [
        ("ML timing", "OOS full", s_full), ("buy & hold", "OOS full", b_full),
        ("ML timing", "HOLD-OUT 2022+", s_ho), ("buy & hold", "HOLD-OUT 2022+", b_ho)])
    print(f"accuracy {acc:.1%} (base rate up-days {(nxt[oos] > 0).mean():.1%}); in market {pos.mean():.0%} of days; "
          f"switches/yr {pos.diff().abs().sum() / (len(pos) / 252):.0f}")
    print(f"next-day return when LONG {nxt[oos][pos == 1].mean():+.3%} vs CASH {nxt[oos][pos == 0].mean():+.3%}, t = {t:.2f}")
    ok = r4.r3.verdict(name, [
        (f"t {t:.2f} > {T_BAR}", t > T_BAR),
        (f"OOS Sharpe {s_full[2]:.2f} > B&H {b_full[2]:.2f}", s_full[2] > b_full[2]),
        (f"hold-out Sharpe {s_ho[2]:.2f} > B&H {b_ho[2]:.2f}", s_ho[2] > b_ho[2])])

    # robustness (reported, not tests)
    rob = []
    o = px.Open
    r_open = (o.shift(-2) / o.shift(-1) - 1).reindex(X.index)        # enter next open, exit the open after
    for lbl, kw in [("cost 0.10%/side", dict(cost=0.0010)), ("threshold 0.55", dict(thr=0.55)),
                    ("next-open entry", dict(r_next=r_open))]:
        _, s2, b2 = run(**kw)
        s2, b2 = s2.dropna(), b2.dropna()
        rob.append(f"{lbl}: Sharpe {r4.ann(s2, 252)[2]:.2f} vs B&H {r4.ann(b2, 252)[2]:.2f}")
    print("robustness: " + " | ".join(rob))
    report[name] = dict(ok=ok, t=t, acc=acc, s_full=s_full, b_full=b_full, s_ho=s_ho, b_ho=b_ho,
                        models=models, X=X, y=y, strat=strat, bh=bh, pos=pos)
    return ok


# ---------------------------------------------------------------- M3 monthly stock ranking
def stock_features(c, nifty_r):
    r = c.pct_change()
    f = pd.DataFrame(index=c.index)
    f["m1"], f["m3"], f["m6"] = c.pct_change(21), c.pct_change(63), c.pct_change(126)
    f["m12_1"] = c.shift(21) / c.shift(252) - 1
    f["vol20"], f["vol252"] = r.rolling(20).std(), r.rolling(252).std()
    f["off_high"] = c / c.rolling(252).max() - 1
    f["rsi14"] = rsi(c, 14)
    f["vs_sma200"] = c / c.rolling(200).mean() - 1
    nr = nifty_r.reindex(c.index)
    # min_periods: the Nifty and stock calendars differ by a few days; one missing day must not blank 252 days
    both = pd.concat([r, nr], axis=1).dropna()
    beta = both.iloc[:, 0].rolling(252, min_periods=200).cov(both.iloc[:, 1]) / both.iloc[:, 1].rolling(252, min_periods=200).var()
    f["beta"] = beta.reindex(c.index).ffill(limit=5)
    return f


def ranking_test(name, data, report, top_n=10):
    members, stocks = mom.load_universe()
    nifty = data["^NSEI"].Close
    cal = nifty.index
    me = cal.to_series().groupby(cal.to_period("M")).max()
    me = me[(me >= "2015-01-01")].tolist()
    rows = []
    feats = {s: stock_features(d.Close, nifty.pct_change()) for s, d in stocks.items()}
    for i, t in enumerate(me[:-1]):
        t2 = me[i + 1]
        for s, d in stocks.items():
            if not any(a <= t < b for a, b in members[s]):
                continue
            c = d.Close.loc[:t]
            if len(c) < 260 or (t - c.index[-1]).days > 5:
                continue
            c2 = d.Close.loc[:t2]
            fwd = c2.iloc[-1] / c.iloc[-1] - 1                       # delisted -> exits at its last close
            rows.append({"t": t, "t2": t2, "sym": s, "fwd": fwd, **feats[s].loc[c.index[-1]].to_dict()})
    df = pd.DataFrame(rows)
    df["y"] = (df.fwd > df.groupby("t").fwd.transform("median")).astype(float)
    cols = [c for c in df.columns if c not in ("t", "t2", "sym", "fwd", "y")]
    X = df[cols].set_index(df.t)
    X.index.name = None
    y = pd.Series(df.y.values, index=X.index)
    t2 = pd.Series(df.t2.values, index=X.index)

    def train_ok(yr):
        return (t2 < pd.Timestamp(f"{yr}-01-01")).values

    X_ = X.reset_index(drop=True).set_index(pd.DatetimeIndex(df.t))
    p, models = walk_forward(X_, y.set_axis(X_.index), 2019, train_ok)
    df["p"] = p.values
    oos = df[df.p.notna()]
    picks, ctrl, prev_pick, prev_ctrl = [], [], set(), set()
    for t, g in oos.groupby("t"):
        top = set(g.nlargest(top_n, "p").sym)
        allm = set(g.sym)
        turn_p = len(top ^ prev_pick) / top_n if prev_pick else 1.0      # fraction of book changed (one side)
        turn_c = len(allm ^ prev_ctrl) / max(len(allm), 1) if prev_ctrl else 1.0
        picks.append((t, g[g.sym.isin(top)].fwd.mean() - turn_p * COST_STK))
        ctrl.append((t, g.fwd.mean() - turn_c * COST_STK))
        prev_pick, prev_ctrl = top, allm
    pk = pd.Series(dict(picks)); ct = pd.Series(dict(ctrl))
    ex = pk - ct
    t = ex.mean() / ex.std() * math.sqrt(len(ex))
    H = ex.index >= pd.Timestamp(HOLDOUT)
    r4.show(f"{name}: Nifty-100 ML top {top_n} vs equal-weight (OOS {ex.index[0].date()} -> {ex.index[-1].date()})", [
        (f"ML top {top_n}", "OOS full", r4.ann(pk, 12)), ("EW members", "OOS full", r4.ann(ct, 12)),
        (f"ML top {top_n}", "HOLD-OUT 2022+", r4.ann(pk[H], 12)), ("EW members", "HOLD-OUT 2022+", r4.ann(ct[H], 12))])
    print(f"monthly excess: OOS mean {ex.mean():+.2%} (t = {t:.2f}), hold-out mean {ex[H].mean():+.2%}, "
          f"months beating control {(ex > 0).mean():.0%}")
    ok = None
    if top_n == 10:
        ok = r4.r3.verdict(name, [(f"t {t:.2f} > {T_BAR}", t > T_BAR), (f"OOS excess {ex.mean():+.2%} > 0", ex.mean() > 0),
                                  (f"hold-out excess {ex[H].mean():+.2%} > 0", ex[H].mean() > 0)])
        report[name] = dict(ok=ok, t=t, ex=ex, models=models, X=X_, y=y.set_axis(X_.index))
    return ok


def importance(rep, name, top=6):
    from sklearn.inspection import permutation_importance
    yr = max(rep["models"])
    m, _ = rep["models"][yr]
    X, y = rep["X"], rep["y"]
    te = ((X.index.year == yr - 1) & X.notna().all(axis=1) & y.notna()).values   # last year it trained on
    pi = permutation_importance(m, X.values[te], y.values[te].astype(int), n_repeats=5, random_state=0, scoring="roc_auc")
    s = pd.Series(pi.importances_mean, index=X.columns).sort_values(ascending=False)
    print(f"{name} top features (permutation, AUC drop): " + ", ".join(f"{k} {v:+.3f}" for k, v in s.head(top).items()))


def main():
    data = {s: bt.load(s) for s in ["^NSEI", "^NSEBANK", "^INDIAVIX", "SPY"]}
    report = {}
    timing_test("M1", "^NSEI", data, report)
    timing_test("M2", "^NSEBANK", data, report)
    ranking_test("M3", data, report)
    print("\nrobustness M3 top 20:")
    ranking_test("M3-top20", data, report, top_n=20)
    print()
    for n in ("M1", "M2", "M3"):
        importance(report[n], n)
    print("\nSUMMARY:", {k: ("PASS" if report[k]["ok"] else "FAIL") for k in ("M1", "M2", "M3")})


if __name__ == "__main__":
    main()
