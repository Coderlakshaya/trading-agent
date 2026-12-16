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
}
ALT = {"SAFE200": "IEF"}          # what a template holds when out of the market (default: cash)
