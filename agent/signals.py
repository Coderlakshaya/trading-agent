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


TEMPLATES = {
    "TREND200": (trend200, "trend", "Hold while the close is above its 200-day SMA, else cash"),
    "TREND50": (trend50, "trend", "Hold while the close is above its 50-day SMA, else cash"),
    "GOLDEN": (golden, "trend", "Hold while the 50-day SMA is above the 200-day SMA, else cash"),
    "TSMOM": (tsmom, "momentum", "Hold while the close is above its level 252 trading days ago, else cash"),
    "RSI2": (rsi2_dip, "mean reversion", "Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5"),
}
