# Round 6: carry what worked to India and to a new asset (pre-registered 2026-12-13, before any run)

**Why these four:** the research log shows that trend, dip-buying and diversification passed, while momentum, calendar effects and ML failed. So this round asks whether the winners **travel**: to Indian markets and to Ethereum. Replication on new data is the strongest evidence there is. A pass here is worth more than a new idea.

## Common rules
- **Significance bar:** 18 tests were done before this round, so tests 19–22 use **t > 3.05**. That's two-sided Bonferroni at 5% over 22 tests, from `research/log.py`.
- **Excess Sharpe:** Sharpe is always measured on returns **above the cash rate** (lesson E6).
- **Cash rate:** India 5.5% a year (liquid fund); US/crypto uses the 13-week T-bill (^IRX).
- **Hold-out:** 2022-01-01 onwards.
- **Dividends:** Nifty returns include a 1.3%/yr dividend approximation.
- **Run once.** Results are recorded below whatever they are.

## I1: RSI(2) dip-buying on Nifty 50 (U4 carried to India)
- **Evidence:** U4 passed on SPY (t = 4.83). Connors' practitioner work, and short-term reversal in index returns.
- **Rules:** identical to U4:
  - buy at the next open when Nifty's close > its 200-day SMA and RSI(2) < 10;
  - sell at the next open after a close > its 5-day SMA;
  - 0.10% per side (an ETF such as NIFTYBEES); cash at 5.5% when out.
- **Data and period:** ^NSEI, 2009→now.
- **PASS needs both:**
  1. net mean trade return t > 3.05 over the full period;
  2. hold-out mean net trade > 0.

## I2: volatility-managed Nifty (Moreira & Muir 2017)
- **Evidence:**
  - *For:* Moreira & Muir (J. Finance 2017): scaling exposure by 1/variance raises Sharpe.
  - *Against:* Cederburg et al. (JFE 2020): mostly fails out of sample across 103 strategies.
  - So this is a fair test.
- **Rules:**
  - At each month-end, Nifty weight = min(1, 15% ÷ the annualized volatility of the last 21 trading days). No leverage.
  - The rest earns cash at 5.5%.
  - 0.10% on the weight traded.
- **Benchmark:** 100% Nifty (TR approximation).
- **Period:** 2009→now.
- **PASS needs all three:**
  1. full excess Sharpe > buy-and-hold's;
  2. hold-out excess Sharpe > buy-and-hold's;
  3. full MaxDD at least 5 points better than buy-and-hold's.

## I3: multi-asset trend for an Indian investor (U1 carried to India)
- **Evidence:** U1 passed. Faber (2007/2018); Hurst-Ooi-Pedersen (2017).
- **Assets, all in INR, one-third each:**
  - Nifty 50 (TR approximation);
  - gold (GLD × USD/INR);
  - S&P 500 (SPY × USD/INR, the way Indian feeder funds hold it).
- **Rules:**
  - At each month-end, hold an asset only if its month-end close > its 10-month SMA of month-end closes; otherwise that third earns cash at 5.5%.
  - Applied from the next day; 0.10% on the weight traded.
- **Benchmark:** the same three assets at equal weight, rebalanced monthly (EW-3), with the same costs.
- **Period:** 2009→now.
- **PASS needs all three (same as U1):**
  1. full MAR > EW-3's;
  2. hold-out MaxDD at least 5 points better than EW-3's;
  3. full CAGR ≥ EW-3's minus 2 points.

## C3: Ethereum 50-day trend (C1 carried to ETH)
- **Evidence:** C1 passed on BTC (t = 3.24). Detzel et al. (2021) on crypto moving averages.
- **Rules:** identical to C1:
  - hold ETH while its daily close > its 50-day SMA, otherwise T-bills;
  - switch at the signal day's close; 0.15% per side.
- **Data and period:** ETH-USD, from the first date with 50 days of history (Yahoo data starts Nov 2017).
- **PASS needs all three:**
  1. Welch t of the next-day return when above vs below the MA: > 3.05;
  2. full excess Sharpe > ETH buy-and-hold's;
  3. hold-out excess Sharpe > buy-and-hold's.
- **Note:** Indian 30% crypto tax is not modelled, same as C1.

## Robustness checks, decided now and run after the result (not tests)
- I1 with tripled costs.
- I2 with targets of 12% and 20%.
- I3 with a 6-month SMA.
- C3 with 20- and 100-day MAs.

---
## RESULT (run 2026-12-13): **0 PASS, 4 FAIL** (output: `backtest/results/round6_output.txt`)

| Test | Key numbers | Verdict |
|---|---|---|
| I1 RSI(2) on Nifty | 154 trades, 62% wins, +0.11% net/trade, **t = 0.81**; hold-out +0.09%; negative with tripled costs | **FAIL**: U4's edge does not carry to India |
| I2 vol-managed Nifty | Excess Sharpe 0.43 vs 0.55; hold-out 0.32 vs 0.36; MaxDD −31.6% vs −38.3%; CAGR 11.1% vs 14.7% | **FAIL**: agrees with Cederburg et al. 2020 |
| I3 India multi-asset trend | MAR 0.91 vs EW-3 0.73 and full DD −13.4% vs −22.4% (good), but CAGR 12.2% vs 16.3% and **no** hold-out DD gain (−12.1% vs −11.8%) | **FAIL** |
| C3 ETH 50-day trend | **t = 2.63** (bar 3.05); excess Sharpe 0.95 vs 0.48; hold-out 0.66 vs 0.01; MaxDD −60% vs −94% | **FAIL (near miss)** |

### Interpretation
- **C3 would have passed Round 4's bar (2.5)** but not the higher bar the registry now requires after 18 earlier tests. That's the bar working as designed.
  - It goes on the **watch list**. It could only be re-tested on new data (for example, 2027+ in paper), never by changing the rules.
  - The 20- and 100-day MAs are weaker (t 2.58 and 1.57), so the result is less robust than C1's.
- **I3's side finding (post-hoc, NOT a test).** The always-invested EW-3 benchmark (Nifty + gold + S&P 500, a third each, in INR) beat Nifty alone:
  - 16.3% vs 14.5% CAGR, MaxDD −22% vs −38%, excess Sharpe 0.86 vs 0.54.

  This agrees with G2: diversification across assets helps. The trend filter added nothing on top.
  - **Caveat:** the rupee fell from about 45 to 92 per dollar over this period, which flatters any foreign asset held in INR. That may not repeat.
- **Pattern so far:** the US-specific edge (U4) didn't travel to India. Trend helps crypto, whose crashes are extreme. Diversification keeps working. Clever timing of Indian indices keeps failing.

