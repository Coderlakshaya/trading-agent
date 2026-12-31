"""Queue 2 portfolio strategies (docs/rounds/auto-research-2.md). Shared by the backtest and paper trading.

Each strategy is rebalanced at the last close of every month, equal weight, fully invested. Its benchmark is
an equal-weight portfolio of every eligible member of the same universe, rebalanced the same way.
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
PIT = ROOT / "backtest" / "pit" / "broad_intervals_NIFTY100.csv"

PORTFOLIOS = {
    "ROT_COUNTRY": {"label": "Top-3 country rotation (13 country ETFs)", "family": "cross-sectional momentum",
                    "cls": "intl", "pick": 3, "rule": "momentum",
                    "universe": ["SPY", "EWJ", "EWG", "EWU", "EWZ", "FXI", "INDA", "EWY", "EWT", "EWA", "EWC", "EWH", "EWW"],
                    "desc": "Each month hold the 3 country ETFs with the best 12-1 month return, equal weight"},
    "ROT_INDIA_SECTOR": {"label": "Top-3 Indian sector rotation (8 Nifty sectors)", "family": "cross-sectional momentum",
                         "cls": "india", "pick": 3, "rule": "momentum",
                         "universe": ["^NSEBANK", "^CNXIT", "^CNXPHARMA", "^CNXAUTO", "^CNXFMCG", "^CNXMETAL",
                                      "^CNXENERGY", "^CNXREALTY"],
                         "desc": "Each month hold the 3 Nifty sector indices with the best 12-1 month return, equal weight"},
    "LOWVOL_N100": {"label": "Low-volatility 20 of the Nifty 100 (point-in-time)", "family": "low volatility",
                    "cls": "india", "pick": 20, "rule": "lowvol", "universe": "PIT_NIFTY100",
                    "desc": "Each month hold the 20 Nifty 100 members (as of that date) with the lowest 1-year "
                            "daily volatility, equal weight"},
    # ---- queue 3 (docs/rounds/auto-research-3.md): low-risk portfolios, judged on risk-adjusted return ----
    "RISKPAR_GLOBAL": {"label": "Inverse-volatility mix of 8 asset-class ETFs", "family": "low risk", "cls": "us",
                       "pick": 0, "rule": "invvol", "test": "lowrisk",
                       "universe": ["SPY", "EFA", "EEM", "TLT", "IEF", "GLD", "DBC", "VNQ"],
                       "desc": "Each month weight every eligible ETF by 1 / its 1-year daily volatility"},
    "RISKPAR_INDIA_SECTOR": {"label": "Inverse-volatility mix of 14 Nifty sectors", "family": "low risk", "cls": "india",
                             "pick": 0, "rule": "invvol", "test": "lowrisk", "universe": ['^NSEBANK', '^CNXIT', '^CNXPHARMA', '^CNXAUTO', '^CNXFMCG', '^CNXMETAL', '^CNXENERGY', '^CNXREALTY', '^CNXPSUBANK', '^CNXINFRA', '^CNXPSE', '^CNXCONSUM', '^CNXMNC', 'NIFTY_FIN_SERVICE.NS'],
                             "desc": "Each month weight every eligible Nifty sector index by 1 / its 1-year daily volatility"},
    "LOWVOL_INDIA_SECTOR": {"label": "4 lowest-volatility of 14 Nifty sectors", "family": "low risk", "cls": "india",
                            "pick": 4, "rule": "lowvol", "test": "lowrisk", "universe": ['^NSEBANK', '^CNXIT', '^CNXPHARMA', '^CNXAUTO', '^CNXFMCG', '^CNXMETAL', '^CNXENERGY', '^CNXREALTY', '^CNXPSUBANK', '^CNXINFRA', '^CNXPSE', '^CNXCONSUM', '^CNXMNC', 'NIFTY_FIN_SERVICE.NS'],
                            "desc": "Each month hold the 4 Nifty sector indices with the lowest 1-year daily volatility, equal weight"},
    "LOWVOL_US_SECTOR": {"label": "3 lowest-volatility of 9 US sector ETFs", "family": "low risk", "cls": "us",
                         "pick": 3, "rule": "lowvol", "test": "lowrisk", "universe": ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLB', 'XLU'],
                         "desc": "Each month hold the 3 US sector ETFs with the lowest 1-year daily volatility, equal weight"},
    # ---- India event research (docs/rounds/india-events.md) ----
    "HIGH52_N100": {"label": "52-week-high 20 of the Nifty 100 (point-in-time)", "family": "momentum (52-week high)",
                    "cls": "india", "pick": 20, "rule": "high52", "universe": "PIT_NIFTY100",
                    "desc": "Each month hold the 20 Nifty 100 members (as of that date) whose close is nearest their "
                            "252-day high, equal weight"},
    # ---- queue L (docs/rounds/legends.md): ideas taken from the great investors, benchmark SPY where "bench" is set ----
    "QUALITY_US": {"label": "US quality stocks (SPHQ) against the S&P 500", "family": "quality", "cls": "us",
                   "pick": 0, "rule": "mix", "test": "lowrisk", "weights": {"SPHQ": 1.0}, "bench": {"SPY": 1.0},
                   "universe": ["SPHQ", "SPY"], "desc": "Hold SPHQ (high-quality US companies) all the time"},
    "BUFFETT_MIX": {"label": "Quality + safe + cheap US stocks (SPHQ, SPLV, VTV)", "family": "quality, safety and value",
                    "cls": "us", "pick": 0, "rule": "mix", "test": "lowrisk",
                    "weights": {"SPHQ": 1 / 3, "SPLV": 1 / 3, "VTV": 1 / 3}, "bench": {"SPY": 1.0},
                    "universe": ["SPHQ", "SPLV", "VTV", "SPY"],
                    "desc": "One third each in SPHQ (quality), SPLV (low volatility) and VTV (value), rebalanced monthly"},
    "LOWVOL_COUNTRY": {"label": "5 calmest of 27 country ETFs", "family": "low volatility", "cls": "intl",
                       "pick": 5, "rule": "lowvol", "test": "lowrisk",
                       "universe": ["SPY", "EWJ", "EWG", "EWU", "EWZ", "FXI", "INDA", "EWY", "EWT", "EWA", "EWC", "EWH",
                                    "EWW", "EWQ", "EWI", "EWP", "EWL", "EWN", "EWD", "EWK", "EWS", "EWM", "EZA", "THD",
                                    "ECH", "TUR", "EIDO"],
                       "desc": "Each month hold the 5 country ETFs with the lowest 1-year daily volatility, equal weight"},
    "LET_WINNERS_RUN_N100": {"label": "Never trim a winner, Nifty 100 (point-in-time)", "family": "buy and hold",
                             "cls": "india", "pick": 0, "rule": "drift", "universe": "PIT_NIFTY100",
                             "desc": "One equal stake in each Nifty 100 member when it joins, never trimmed, sold only when "
                                     "it leaves the index (weight = growth since it joined)"},
    "DIP_BREADTH_N100": {"label": "20 biggest one-month losers in an uptrend, Nifty 100 (point-in-time)",
                         "family": "mean reversion", "cls": "india", "pick": 20, "rule": "dip", "universe": "PIT_NIFTY100",
                         "desc": "Each month, among Nifty 100 members above their 200-day average, hold the 20 with the "
                                 "worst return over the last 21 trading days, equal weight"},
}
MIN_HISTORY = 253
MIN_ELIGIBLE = 6


def pit_members():
    iv = pd.read_csv(PIT, parse_dates=["start", "end"])
    iv["end"] = iv["end"].fillna(pd.Timestamp("2099-01-01"))
    m = {}
    for r in iv.itertuples():
        m.setdefault(r.current_symbol, []).append((r.start, r.end))
    alias = dict(zip(iv.current_symbol, iv.symbol_at_entry))
    return m, alias


def universe(name):
    u = PORTFOLIOS[name]["universe"]
    if u == "PIT_NIFTY100":
        return sorted(pit_members()[0])
    return list(u)


def eligible(name, closes, t, members=None):
    hist = closes.loc[:t]
    ok = [s for s in closes.columns if hist[s].notna().sum() >= MIN_HISTORY and pd.notna(hist[s].iloc[-1])]
    if PORTFOLIOS[name]["universe"] == "PIT_NIFTY100":
        members = members or pit_members()[0]
        ok = [s for s in ok if any(a <= t < b for a, b in members.get(s, []))]
    return ok


def pick(name, closes, t, members=None):
    """(strategy weights, benchmark weights) decided at the close of t, or (None, None) if too few eligible."""
    p = PORTFOLIOS[name]
    ok = eligible(name, closes, t, members)
    if p["rule"] == "mix":                                       # queue L: fixed weights against a named benchmark
        return (dict(p["weights"]), dict(p["bench"])) if set(p["universe"]) <= set(ok) else (None, None)
    if len(ok) < max(MIN_ELIGIBLE, p["pick"] + 1):
        return None, None
    hist = closes.loc[:t, ok].ffill()
    if p["rule"] == "momentum":
        score = hist.iloc[-22] / hist.iloc[-253] - 1            # 12-1 month: skip the latest month
        top = score.sort_values(ascending=False).index[:p["pick"]]
    elif p["rule"] == "high52":                                  # India event research: nearest the 1-year high
        score = hist.iloc[-1] / hist.iloc[-252:].max()
        top = score.sort_values(ascending=False).index[:p["pick"]]
    elif p["rule"] == "invvol":                                  # queue 3: weight by 1 / volatility
        inv = 1 / hist.pct_change().iloc[-252:].std()
        return (inv / inv.sum()).to_dict(), {s: 1 / len(ok) for s in ok}
    elif p["rule"] == "drift":                                   # queue L: growth since joining the index
        members = members or pit_members()[0]
        grown = {}
        for s in ok:
            a = max(a for a, b in members[s] if a <= t < b)
            c = closes.loc[a:t, s].dropna()
            grown[s] = c.iloc[-1] / c.iloc[0]
        tot = sum(grown.values())
        return {s: v / tot for s, v in grown.items()}, {s: 1 / len(ok) for s in ok}
    elif p["rule"] == "dip":                                     # queue L: one-month losers in a long uptrend
        up = hist.iloc[-1] > hist.iloc[-200:].mean()
        score = (hist.iloc[-1] / hist.iloc[-22] - 1)[up]
        if len(score) < p["pick"]:                               # too few uptrends: hold the benchmark
            return {s: 1 / len(ok) for s in ok}, {s: 1 / len(ok) for s in ok}
        top = score.sort_values().index[:p["pick"]]
    else:
        score = hist.pct_change().iloc[-252:].std()
        top = score.sort_values().index[:p["pick"]]
    return {s: 1 / len(top) for s in top}, {s: 1 / len(ok) for s in ok}


def month_ends(idx):
    s = pd.Series(idx, index=idx)
    return set(s.groupby([idx.year, idx.month]).max())


def simulate(name, closes, cost, members=None):
    """Daily returns of the strategy and its benchmark from the first rebalance, with turnover costs."""
    closes = closes.sort_index()
    rets = closes.pct_change()
    ends = month_ends(closes.index)
    w_s = w_b = None
    out_s, out_b, dates, holds = [], [], [], {}
    for t in closes.index:
        if w_s is not None:
            r = rets.loc[t]
            rs = sum(w * (r[s] if pd.notna(r[s]) else 0.0) for s, w in w_s.items())
            rb = sum(w * (r[s] if pd.notna(r[s]) else 0.0) for s, w in w_b.items())
            w_s = {s: w * (1 + (r[s] if pd.notna(r[s]) else 0.0)) / (1 + rs) for s, w in w_s.items()}
            w_b = {s: w * (1 + (r[s] if pd.notna(r[s]) else 0.0)) / (1 + rb) for s, w in w_b.items()}
            out_s.append(rs)
            out_b.append(rb)
            dates.append(t)
        if t in ends:
            ns, nb = pick(name, closes, t, members)
            if ns is None:
                continue
            turn_s = sum(abs(ns.get(s, 0) - (w_s or {}).get(s, 0)) for s in set(ns) | set(w_s or {}))
            turn_b = sum(abs(nb.get(s, 0) - (w_b or {}).get(s, 0)) for s in set(nb) | set(w_b or {}))
            if out_s:
                out_s[-1] -= turn_s * cost
                out_b[-1] -= turn_b * cost
            w_s, w_b = ns, nb
            holds[t] = sorted(ns)
    return pd.Series(out_s, index=dates), pd.Series(out_b, index=dates), holds


def load_closes(name, loader):
    """loader(symbol) -> daily Close series or None. For the PIT universe, falls back to the symbol at entry."""
    cols = {}
    if PORTFOLIOS[name]["universe"] == "PIT_NIFTY100":
        members, alias = pit_members()
        for s in members:
            for tick in dict.fromkeys([s, alias.get(s, s)]):
                c = loader(f"{tick}.NS")
                if c is not None and len(c) > 300:
                    cols[s] = c
                    break
    else:
        for s in universe(name):
            c = loader(s)
            if c is not None:
                cols[s] = c
    return pd.DataFrame(cols).sort_index()
