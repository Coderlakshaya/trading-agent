# Round 8: an India Permanent Portfolio (pre-registered 2026-12-13, before any run)

**Why:** D2, the US Permanent Portfolio, passed robustly in Round 7. This round tests whether the same idea works in rupees, with instruments an Indian investor can actually buy as ETFs: Nifty BeES, Gold BeES, gilt ETFs and liquid funds.

One test (test 27). No t-test applies, so the criteria are the same three D2 used.

## Data (all checked before writing these rules)
- **Nifty:** ^NSEI plus 1.3% a year of dividends (as in rounds 4 and 6).
- **Gold:** GOLDBEES.NS (Nippon Gold BeES, an INR gold ETF), from January 2009.
- **G-sec bonds:** no Indian bond index or ETF covers 2012+ on free data, so this uses a **yield model**:
  - Inputs: India's 10-year government bond yield (FRED `INDIRLTLT01STM`, monthly, December 2011 onwards).
  - Monthly return = last month's yield ÷ 12 − 7 × (change in yield) − 0.8% a year.
  - **Check done before writing the rules:** against LTGILTBEES (2018–2026, 96 months) the model had correlation 0.74 and volatility 3.9% vs 3.7%. Its CAGR was 7.1% vs 6.3%, so the −0.8% a year haircut removes that gap.
- **Cash:** 5.5% a year (our India convention since Round 4). This is conservative, because Indian T-bills paid 7–9% in 2012–14.
- **Frequency:** **monthly**, because the yield is monthly.
  - Month-end prices for Nifty and gold.
  - Monthly data hides some of the drawdown within a month. That hits both portfolios, so the comparison stays fair, but the absolute MaxDD figures understate daily MaxDD.

## P1: India Permanent Portfolio
- **Rules:** 25% each in Nifty TR, G-sec (model), gold (INR) and cash. Rebalanced back to 25% each at the end of every December. Cost 0.10% on the amount traded.
- **Benchmark:** India 60/40, i.e. 60% Nifty TR and 40% G-sec (model), rebalanced monthly at the same cost.
- **Period:** January 2012 → latest month. Hold-out: 2022-01 onwards.
- **PASS needs all three:**
  1. full excess Sharpe (over the 5.5% cash) > 60/40's;
  2. full MAR > 60/40's;
  3. hold-out MaxDD at least 5 points better than 60/40's.

## Robustness checks, decided now (not tests)
- **Regime table** (new standard from mistake E9): 2012–16, 2017–21, 2022–now; plus the 2020 COVID crash and the 2013 taper-tantrum year.
- Rebalanced monthly instead of yearly.
- Bond duration 6 and 8; no haircut.
- Cash at 6.5%.
- Also shown for reference, not as a benchmark: Nifty alone, and G2 (80% Nifty / 20% gold).

---
## RESULT (run 2026-12-13): **FAIL** (2 of 3 criteria; output: `backtest/results/round8_output.txt`)

| | CAGR | MaxDD (monthly) | Excess Sharpe | MAR |
|---|---|---|---|---|
| **Permanent Portfolio** | 9.4% | **−4.8%** | **0.72** | **1.98** |
| India 60/40 | 10.9% | −17.1% | 0.56 | 0.64 |
| ref: Nifty alone | 12.9% | −29.1% | 0.51 | 0.44 |
| ref: G2 80/20 | 12.8% | −21.1% | 0.59 | 0.60 |
| PP, hold-out 2022+ | 10.7% | −4.8% | 0.88 | 2.25 |
| 60/40, hold-out 2022+ | 6.6% | −8.8% | 0.16 | 0.75 |

- **The criteria:**
  - Excess Sharpe ✔
  - MAR ✔ (three times better)
  - Hold-out drawdown ✘: −4.8% vs −8.8% is 4.0 points better, and the bar was 5 points.
- **Verdict stays FAIL.** P1 goes on the **watch list**: it can't be re-tested on this data and needs new data, for example paper trading from 2027.

### What the numbers say (post-hoc, not a pass)
- **It did what it promises.**
  - Drawdowns were tiny in every period: −2.9%, −4.5%, −4.8%, versus Nifty's −20%, −29%, −14%.
  - In the COVID crash of 2020 it fell −4.5% vs Nifty's −28%.
- **The price is return.** It made 9.4% a year vs Nifty's 12.9%. It lagged badly in strong equity years (2012–21), and its 2013 return was only 2.3%.
- **In the hold-out it beat 60/40 on return too** (10.7% vs 6.6%), thanks to gold's 2024–26 rally. That's lucky timing, so don't count on it.
- **All robustness variants (duration 6/8, no haircut, cash 6.5%, monthly rebalance) give the same picture.** All "fail" only on the 5-point rule.

### New process lesson (mistake log E10)
- **The problem:** the "5 points better" drawdown bar was copied from daily US tests, where drawdowns are 20–50%. On monthly Indian data in a calm hold-out (60/40 fell only −8.8%), 5 points meant "57% smaller". That's a much harder bar than intended.
- **The rule now:** drawdown criteria are pre-registered as **relative** ("at least 30% smaller") or set after looking at the benchmark's typical drawdown in the *training* period, never copied blindly.
- **This lesson does not change P1's verdict.**

