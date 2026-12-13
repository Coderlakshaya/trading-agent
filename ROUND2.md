# Round 2 — Three Pre-Registered Ideas (rules fixed BEFORE testing, 2026-12-12)

Chosen from the strongest evidence found, avoiding what failed in round 1 (knowledge/11). Each runs **once**. With 3 trials, the significance bar rises from t > 2.0 to **t > 2.4** (Bonferroni, 5%/3).

Common settings: point-in-time Nifty 100 (same data as before), signals at month-end close, trades at next open, costs ~0.25% buy / ~0.23% sell. Period 2016-now, **hold-out 2022-now**. Cash earns **5.5%/yr** (approx. Indian liquid-fund average; an assumption).

## A. Low-volatility 30 (return + risk idea)
- **Evidence:** Joshipura & Joshipura (2016, 2020): low-volatility NSE stocks earned higher risk-adjusted returns, 2004-2018, robust to liquidity. NSE's Nifty100 Low Vol 30 backtest: +400 bps over its parent. Saraf & Kayal (2022): the effect is strongest over 5-10 year horizons.
- **Rules:** every **quarter** (Mar/Jun/Sep/Dec month-end), rank Nifty 100 members by the standard deviation of daily returns over 252 days; hold the **30 lowest, equal weight**.
- **Pass:** hold-out CAGR > Nifty 50 TR **and** > equal-weight Nifty 100; full-period monthly excess vs EW with t > 2.4; hold-out max DD better than the Nifty's.

## B. Trend-timed Nifty 50 (risk idea; Faber 10-month rule, time-series momentum)
- **Evidence:** Faber (2007, revisited 2018): a 10-month SMA rule gave similar returns with much smaller drawdowns, and 6/8/12-month lookbacks worked similarly. Moskowitz-Ooi-Pedersen (2012): time-series momentum in equity indices.
- **Rules:** at each month-end, if the Nifty 50 close > its **10-month SMA of month-end closes**, hold the Nifty 50 (TR approx); otherwise hold cash at 5.5%. Switching costs apply.
- **Pass (its purpose is drawdown control):** full-period MAR > the Nifty's; hold-out max DD at least 5 points smaller than the Nifty's; full-period CAGR no more than 2 points below the Nifty's.

## C. Low-vol 30 + trend timing (A held only when B says "risk-on")
- **Rationale:** combines the two most robust ideas; the low-vol basket replaces the index.
- **Pass:** same as B, measured against the Nifty 50 TR.

If all three fail, the round-1 conclusion stands: index fund. No further variants.

---
## RESULT (run once, 2026-12-12): all three FAIL their pre-registered criteria

| Full 2016-now | CAGR | Max DD | Sharpe | Hold-out CAGR / DD |
|---|---|---|---|---|
| A low-vol 30 | **13.8%** | **−28.0%** | **1.08** | 11.6% / −15.9% |
| B timed Nifty | 9.0% | −17.0% | 0.84 | 6.4% / −13.9% |
| C low-vol + timing | 8.4% | −16.9% | 0.94 | 8.1% / −12.2% |
| EW Nifty 100 (control) | 13.4% | −39.6% | 0.88 | 12.4% / −21.5% |
| Nifty 50 TR | 13.1% | −38.3% | 0.86 | 9.5% / −16.0% |

- **A fails:** in the hold-out it beat the Nifty 50 (11.6% vs 9.5%) but not EW (12.4%); excess vs EW t = −0.26; hold-out DD only matched the Nifty's.
- **B and C fail:** they improved MAR (0.53 / 0.50 vs 0.34) but cost about 4-5 points of CAGR a year, and in the hold-out they cut drawdown by only 2-4 points, not the required 5. Being in cash during sharp V-shaped recoveries (2019, 2020) is expensive.

### Post-hoc observation (NOT a pass; flagged as after-the-fact)
Low-vol 30 earned about the index return (13.8% vs 13.1%) with a max drawdown of −28% instead of −38% and a Sharpe of 1.08 vs 0.86, and did so in both sub-periods. That fits the literature: the low-volatility effect is about *risk-adjusted*, not raw, outperformance. It wasn't pre-registered as the goal, so it is weaker evidence. It is also **directly investable via existing Nifty100 Low Volatility 30 index funds/ETFs**, with no agent or trading needed.
