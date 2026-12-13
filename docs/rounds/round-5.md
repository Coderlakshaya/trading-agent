# Round 5: machine learning on the Indian market (pre-registered 2026-12-13, before any run)

**Goal:** test honestly whether a machine-learning model finds a real, tradable edge in Indian markets.

**Prior (written down before running):** academic and practitioner evidence says daily index direction is close to unpredictable after costs. Most published ML "wins" come from look-ahead bias, tuning on the test set, or ignoring costs. **Expect failures.** A pass has to clear a high bar.

## Rules that apply to all three tests
- **One model, fixed in advance, never tuned:** scikit-learn `HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=200, min_samples_leaf=100, l2_regularization=1.0, random_state=0)`.
- **Walk-forward only.** The model is retrained every January on all data before that year and then predicts that year blind. No row is ever predicted by a model that saw it.
- **Features** use only information available at the decision time (listed per test).
- **Hold-out:** 2022-01-01 onwards, the "final exam".
- **Bonferroni:** 3 tests, so the significance bar is **t > 2.4**.
- **Run once.** The results are recorded below whatever they are. Robustness checks after the run are reported but are **not** new tests.

## M1: Nifty 50 next-day direction (daily timing)
- **Decision** at the close of day t (assumes the trade is done near 3:25 pm, at roughly the close price). Long Nifty for day t+1 if the model's P(up) > 0.5, otherwise cash.
- **Features at close t:**
  - Nifty returns over 1, 2, 3, 5, 10, 20 and 60 days;
  - RSI(2) and RSI(14);
  - close vs its 20-, 50- and 200-day averages;
  - 20-day volatility, and the ratio of 5-day to 60-day volatility;
  - India VIX level and its 5-day change;
  - SPY's return on the last completed US session (the one that ended before the Indian session of day t);
  - day of week, and trading days left in the month.
- **Target:** whether the close-to-close return from t to t+1 is above 0.
- **Training data from 2009; out-of-sample (OOS) from 2013.**
- **Costs and income:**
  - 0.05% per side on every switch;
  - cash earns 5.5% a year;
  - both the strategy and buy-and-hold get Nifty's 1.3% dividend yield on the days they're invested.
- **PASS needs all three:**
  1. Welch t of the next-day return on "long" days vs "cash" days, over OOS 2013→now: **> 2.4**;
  2. OOS net Sharpe > buy-and-hold Nifty's Sharpe;
  3. hold-out (2022+) net Sharpe > buy-and-hold's.

## M2: Bank Nifty next-day direction (daily timing)
Identical to M1, with Bank Nifty (^NSEBANK) as the traded index and as the source of the price features. The other inputs stay the same: India VIX, SPY and calendar features.

## M3: Nifty 100 stock picking (monthly ranking)
- **Universe:** point-in-time Nifty 100 members (`backtest/pit/broad_intervals_NIFTY100.csv`), so no survivorship bias.
- **Decision** at each month-end close: score every member with P(next-month return beats that month's median member), buy the **top 10** equal-weight, and hold one month.
- **Features at month-end:**
  - returns over 1, 3 and 6 months, and 12 months skipping the latest month;
  - 20-day and 252-day volatility;
  - distance from the 52-week high;
  - RSI(14);
  - close vs its 200-day average;
  - 252-day beta to Nifty.
- **Training data from 2015 (where membership data starts); OOS from 2019.**
- **Costs:** 0.15% per side on turnover (delivery STT plus charges).
- **Control:** equal-weight all members at the time, rebalanced monthly with the same costs.
- **PASS needs all three:**
  1. t of the monthly excess return (top 10 minus control), OOS 2019→now: **> 2.4**;
  2. mean OOS excess > 0 after costs;
  3. mean hold-out (2022+) excess > 0.

## Robustness checks, decided now and run after the result (not tests)
- M1/M2 with entry at the next open instead of near the close, and with costs at 0.10% per side.
- M1/M2 with a P(up) threshold of 0.55.
- M3 with top 20.
- Feature importance, to see what the model leaned on.

---
## RESULT (run 2026-12-13): **0 PASS, 3 FAIL**

Output: `backtest/results/round5_output.txt` and `round5_m3_rerun.txt`.

| Test | Key numbers (out-of-sample) | Verdict |
|---|---|---|
| M1 Nifty ML timing | Accuracy 53.0% vs 53.5% for "always up". t = 1.00. Sharpe 0.60 vs buy-and-hold 0.83; hold-out 0.69 vs 0.74. CAGR 7.0% vs 12.8%. 89 switches a year | **FAIL** |
| M2 Bank Nifty ML timing | Accuracy 51.4% vs 52.9%. t = −0.65. Sharpe 0.32 vs 0.71; CAGR 4.4% vs 14.2% | **FAIL** |
| M3 Nifty-100 ML top 10 | Monthly excess −0.35% (t = −0.95); hold-out −0.27%; beat the control in 47% of months. CAGR 10.7% vs equal-weight 15.8% | **FAIL** |

**Disclosure: M3 was re-run once.** The first run had a data-alignment bug. The 252-day beta feature was blank for most rows, because one missing day in the Nifty calendar blanked the whole window. Those rows were dropped, and the out-of-sample period started in Oct 2020 instead of 2019. Fixing this didn't change the spec. Both runs FAIL: the first had excess −0.52% (t −1.23), the fixed one −0.35% (t −0.95). M1 and M2 were not re-run.

### Robustness checks (reported, not tests)
- **Costs and entry:** M1/M2 at 0.10% costs or with next-open entry get worse (M1 Sharpe 0.25 and 0.41).
- **M3 top 20:** excess −0.22%/month, t −0.86. Still FAIL.
- **M1 at P(up) > 0.55 looked good at first.** Sharpe 1.13 vs 0.83, t 3.39, getting better at higher thresholds. Bank Nifty didn't show it. Two things undo it:
  1. **The Sharpe was inflated by cash.** The strategy is in cash 64% of the time, earning 5.5% with almost no volatility. Measured against the cash rate (excess-Sharpe), it's 0.59 vs buy-and-hold 0.49 (hold-out 0.39 vs 0.34).
  2. **The edge lives entirely in the overnight gap.** It averages +0.14% from close to next open on long days, with ≈0 intraday. So it needs a fill exactly at the close, and it dies at realistic costs: excess-Sharpe falls to 0.18 at 0.10% per side, and to 0.18 with next-open entry. Its CAGR of 11.6% is also below buy-and-hold's 12.8%.

  This is not a usable edge.
- **What the models leaned on:**
  - M1: yesterday's return, SPY's last session, distance from the 50-day average, VIX.
  - M2: 2- and 5-day returns, VIX change.
  - M3: 3-month return, volatility, beta.

  These are short-term reversal and US follow-through effects, which are known and too small to trade after costs.

### Method lesson for future rounds
Judge timing strategies on **excess-over-cash Sharpe**, not raw Sharpe. A strategy that's mostly in cash looks artificially smooth. Here this doesn't change any verdict.
