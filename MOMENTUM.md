# Strategy v2 — Monthly Momentum Rotation (rules fixed BEFORE testing, 2026-12-12)

Written before any code was run, to avoid tuning to results (knowledge/00 §4-5). One primary test only.

## Basis
Cross-sectional momentum, as in Jegadeesh & Titman (1993) and the Indian replications (NSE / IIM studies, knowledge/00 §3): stocks with the best past 12-month returns, **skipping the most recent month** (short-term reversal), tend to keep outperforming over the next months.

## Rules
- **Universe:** stocks in the Nifty 100 *on the rebalance date* (point-in-time membership, same source as the v1 rerun).
- **Signal:** 12-1 momentum = return from 252 trading days ago to 21 trading days ago, at the month-end close. Needs ≥ 253 days of history.
- **Portfolio:** the top 20 by momentum, equal weight, always fully invested (no market-timing filter; the classic J-T design).
- **Rebalance:** monthly. Signal at the last trading day's close; trades at the next session's open. Sell names that dropped out, buy new ones, re-equalise weights.
- **Costs:** same as v1: ~0.25% buy and ~0.23% sell (charges plus slippage) on traded value.
- **Delisting:** if a held stock stops trading, it is sold at its last close.
- **Period:** 2016-01 to now. **Hold-out: 2022-now.**

## Controls
1. Nifty 50 total return (approx: price index + 1.3%/yr dividends).
2. **Equal-weight point-in-time Nifty 100**, rebalanced monthly with the same costs. This isolates the *momentum* effect from the effects of equal weighting and the wider universe.

## Pass criteria (all required, judged on the hold-out 2022-now)
1. CAGR > Nifty 50 TR *and* > equal-weight Nifty 100, after costs.
2. Max drawdown no more than 10 percentage points worse than the Nifty 50's.
3. Over the full 2016-now period, average monthly return over the EW control has t-stat > 2.

If it fails, the conclusion is: use a low-cost index fund. No variants will be tried.

---
## RESULT (run once, 2026-12-12): **FAIL on all three criteria**

| Period | v2 momentum top-20 | EW Nifty 100 (control) | Nifty 50 TR |
|---|---|---|---|
| 2016-2021 | 15.9% CAGR, −39.0% DD | 14.1%, −39.6% | 15.8%, −38.3% |
| **2022-now (hold-out)** | **6.4%, −33.0%** | 12.4%, −21.5% | 9.5%, −16.0% |
| Full 2016-now | 11.6%, −39.0% | 13.4%, −39.6% | 13.1%, −38.3% |

1. Hold-out CAGR 6.4% vs Nifty 9.5% / EW 12.4% → **FAIL**
2. Hold-out max DD −33.0% vs Nifty −16.0% → **FAIL**
3. Monthly excess vs EW −0.11%, t-stat −0.47 → **FAIL**

- **Even at zero cost:** momentum 13.2% vs EW 13.6% CAGR, excess t = −0.02. There was no momentum premium among Nifty 100 stocks over 2016-2026; costs (one-way turnover of 587%/yr) only made it worse.
- This matches the 2024 Nifty 500 study cited in knowledge/00 §3 (abnormal momentum returns disappear after controlling for the factor). The older 1995-2011 Indian evidence did not carry over to large caps in this period.
- Volatile: +49% in 2017 and 2021, but −12.7% in 2026 YTD while the Nifty was flat (a momentum crash).
- Caveat: 17 past members without price data are excluded (2.3% of membership-days).

**Conclusion (per the rules above): use a low-cost index fund. No variants tried.**
