"""Signal templates for automated research (docs/rounds/auto-research.md). Used by both the backtest runner and
paper trading, so a strategy is traded live with exactly the code that tested it.

Each function takes daily closes and returns a 0/1 Series: 1 = hold the asset for the NEXT day
(decided at today's close). Never edit a template after registration: add a new one instead.
"""
import numpy as np
import pandas as pd


def rsi2(close: pd.Series) -> pd.Series:
    d = close.diff()
    up = d.clip(lower=0).ewm(alpha=0.5, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=0.5, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)


def trend200(c):
    return (c > c.rolling(200).mean()).astype(float).where(c.rolling(200).count() == 200)


def trend50(c):
    return (c > c.rolling(50).mean()).astype(float).where(c.rolling(50).count() == 50)


def golden(c):
    s50, s200 = c.rolling(50).mean(), c.rolling(200).mean()
    return (s50 > s200).astype(float).where(c.rolling(200).count() == 200)


def tsmom(c):
    return (c > c.shift(252)).astype(float).where(c.shift(252).notna())


def rsi2_dip(c):
    """Enter when close > SMA200 and RSI(2) < 10; exit after a close above SMA5 (as U4, on any market)."""
    s200, s5, r = c.rolling(200).mean(), c.rolling(5).mean(), rsi2(c)
    out, hold = np.full(len(c), np.nan), 0.0
    for i in range(len(c)):
        if np.isnan(s200.iloc[i]):
            continue
        if hold == 0 and c.iloc[i] > s200.iloc[i] and r.iloc[i] < 10:
            hold = 1.0
        elif hold == 1 and c.iloc[i] > s5.iloc[i]:
            hold = 0.0
        out[i] = hold
    return pd.Series(out, index=c.index)


def volfilt(c):
    """Queue 2. Hold while close > SMA200 AND 20-day volatility is below its 80th percentile of the previous 252 days."""
    vol = c.pct_change().rolling(20).std()
    cap = vol.shift(1).rolling(252).quantile(0.8)
    ok = c.rolling(200).count().eq(200) & cap.notna()
    return ((c > c.rolling(200).mean()) & (vol < cap)).astype(float).where(ok)


def fastback(c):
    """Queue 2. Hold while close > min(SMA50, SMA200): stays in like TREND200, but re-enters as soon as the price
    is back above its 50-day average instead of waiting for the 200-day."""
    s200, s50 = c.rolling(200).mean(), c.rolling(50).mean()
    return (c > np.minimum(s50, s200)).astype(float).where(c.rolling(200).count() == 200)


def trend100(c):
    """Queue 3. Hold while close > SMA100 (between the 50- and 200-day versions already tested)."""
    return (c > c.rolling(100).mean()).astype(float).where(c.rolling(100).count() == 100)


# ---- queue 4 (docs/rounds/auto-research-4.md): walk-forward learners -------------------------------------
# Both decide at each month-end close using ONLY prices up to that close, then follow that decision until the
# next month-end. Nothing they learn comes from the future; tests/check_no_lookahead.py checks this.
WF_WARMUP = 756          # 3 years of history before the first decision
WF_SWITCH = 0.001        # cost charged per switch inside the learners' own scoring (not the backtest's cost)


def _month_ends(idx):
    s = pd.Series(np.arange(len(idx)), index=idx)
    return s.groupby([idx.year, idx.month]).max().values


def _menu(c):
    """The candidate rules a learner may pick from (all tested earlier, all causal)."""
    return {"BUYHOLD": pd.Series(1.0, index=c.index).where(c.notna()), "TREND200": trend200(c), "TREND100": trend100(c),
            "TREND50": trend50(c), "GOLDEN": golden(c), "TSMOM": tsmom(c), "RSI2": rsi2_dip(c),
            "FASTBACK": fastback(c), "VOLFILT": volfilt(c)}


def wfsel_path(c):
    """Month-by-month choice of WFSEL: (decision index, chosen rule name)."""
    menu = _menu(c)
    r = c.pct_change()
    score_ret = {}
    for k, pos in menu.items():
        p = pos.shift(1)
        score_ret[k] = (p * r - p.diff().abs() * WF_SWITCH).where(p.notna())
    out = []
    for i in _month_ends(c.index):
        if i < WF_WARMUP:
            continue
        best, best_s = None, -np.inf
        for k, sr in score_ret.items():
            w = sr.iloc[i - WF_WARMUP + 1:i + 1]
            if w.notna().sum() < WF_WARMUP * 0.9 or w.std() == 0:
                continue
            sh = w.mean() / w.std()
            if sh > best_s:
                best, best_s = k, sh
        if best:
            out.append((i, best))
    return out, menu


def wfsel(c):
    """Walk-forward selector: each month-end, pick the rule from the menu with the best Sharpe over the last
    3 years (cash = 0, 0.1% per switch), and follow that rule's own daily signal until the next month-end."""
    path, menu = wfsel_path(c)
    out = pd.Series(np.nan, index=c.index)
    for n, (i, k) in enumerate(path):
        j = path[n + 1][0] if n + 1 < len(path) else len(c) - 1
        out.iloc[i:j + 1] = menu[k].iloc[i:j + 1].values
    return out


def _features(c):
    r = c.pct_change()
    f = pd.DataFrame({"r21": c / c.shift(21) - 1, "r63": c / c.shift(63) - 1, "r252": c / c.shift(252) - 1,
                      "d50": c / c.rolling(50).mean() - 1, "d200": c / c.rolling(200).mean() - 1,
                      "vol20": r.rolling(20).std(), "rsi2": rsi2(c) / 100})
    return f


def _logit_fit(X, y, l2=1.0, iters=25):
    """Plain L2-regularised logistic regression by Newton steps (numpy only)."""
    X = np.column_stack([np.ones(len(X)), X])
    w = np.zeros(X.shape[1])
    reg = np.eye(X.shape[1]) * l2
    reg[0, 0] = 0
    for _ in range(iters):
        p = 1 / (1 + np.exp(-np.clip(X @ w, -30, 30)))
        g = X.T @ (p - y) + reg @ w
        H = (X * (p * (1 - p))[:, None]).T @ X + reg
        step = np.linalg.solve(H, g)
        w -= step
        if np.abs(step).max() < 1e-6:
            break
    return w


def wflogit(c):
    """Walk-forward logistic model: each month-end, retrain on all past days whose 21-day-ahead outcome is already
    known (features: 1/3/12-month return, distance to the 50/200-day average, 20-day volatility, RSI(2)); hold
    until the next month-end if the predicted chance of a positive next 21 days beats the training base rate."""
    f = _features(c)
    y = (c.shift(-21) / c - 1 > 0).astype(float)
    ok = f.notna().all(axis=1).values
    F = f.values
    out = pd.Series(np.nan, index=c.index)
    ends = [i for i in _month_ends(c.index) if i >= WF_WARMUP]
    for n, i in enumerate(ends):
        last_label = i - 21                     # the newest day whose 21-day outcome is known at close i
        idx = np.where(ok[:last_label + 1])[0]
        if len(idx) < 500 or not ok[i]:
            continue
        Xtr, ytr = F[idx], y.values[idx]
        mu, sd = Xtr.mean(0), Xtr.std(0)
        sd[sd == 0] = 1
        w = _logit_fit((Xtr - mu) / sd, ytr)
        x = np.concatenate([[1.0], (F[i] - mu) / sd])
        prob = 1 / (1 + np.exp(-x @ w))
        j = ends[n + 1] if n + 1 < len(ends) else len(c)
        out.iloc[i:j] = float(prob > ytr.mean())
    return out


TEMPLATES = {
    "TREND200": (trend200, "trend", "Hold while the close is above its 200-day SMA, else cash"),
    "TREND50": (trend50, "trend", "Hold while the close is above its 50-day SMA, else cash"),
    "GOLDEN": (golden, "trend", "Hold while the 50-day SMA is above the 200-day SMA, else cash"),
    "TSMOM": (tsmom, "momentum", "Hold while the close is above its level 252 trading days ago, else cash"),
    "RSI2": (rsi2_dip, "mean reversion", "Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5"),
    # ---- queue 2 (docs/rounds/auto-research-2.md) ----
    "VOLFILT": (volfilt, "trend + volatility", "Hold while close > SMA200 and 20-day volatility is below its 80th "
                                                "percentile of the past year, else cash"),
    "FASTBACK": (fastback, "trend", "Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash"),
    "SAFE200": (trend200, "trend + safe haven", "Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash"),
    # ---- queue 3 (docs/rounds/auto-research-3.md) ----
    "TREND100": (trend100, "trend", "Hold while the close is above its 100-day SMA, else cash"),
    # ---- queue 4 (docs/rounds/auto-research-4.md): walk-forward learners ----
    "WFSEL": (wfsel, "walk-forward learning", "Each month-end, pick the rule (buy-and-hold or one of 8 tested rules) "
                                              "with the best 3-year trailing Sharpe and follow it for a month"),
    "WFLOGIT": (wflogit, "walk-forward learning", "Each month-end, retrain a logistic model on past data only; hold "
                                                  "for a month if it rates the next 21 days above the usual odds"),
}
ALT = {"SAFE200": "IEF"}          # what a template holds when out of the market (default: cash)

# Specs registered by the idea agent (agent/grammar.py, research/strategy_specs.json): append-only, like the above.
try:
    import grammar as _grammar
except ImportError:                       # imported as a package module
    from . import grammar as _grammar
TEMPLATES.update(_grammar.templates())
