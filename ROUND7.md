# Round 7: more of the two families that work (pre-registered 2026-12-13, before any run)

**Why these four:** the registry shows two families that work:
- **trend following on assets prone to crashes** (U1, C1; C3 a near miss);
- **diversification across assets** (G2; I3's side finding).

Momentum, calendar effects, ML and Indian index timing keep failing, so this round doesn't spend tests on them. All four tests use **new data** that no earlier test has touched.

## Common rules
- **Bar:** 22 tests were done before this round, so tests 23–26 use **t > 3.10** wherever a t-test applies (Bonferroni, 5%).
- **Sharpe** is always excess over T-bills (^IRX). MAR = CAGR / |MaxDD|.
- **Costs:** 0.05% per side on the weight traded (US ETFs).
- **Hold-out:** 2022-01-01 onwards.
- **Data:** Yahoo, dividend-adjusted.
- **Run once.** Results go into this file and `research/registry.csv` whatever they are.

## T1: Nasdaq-100 200-day trend
- **Evidence:** Faber (2007); Siegel's 200-day rule. The Nasdaq-100 is very prone to crashes (−83% in 2000–02), which is where trend has helped (C1).
- **Rules:**
  - Hold QQQ for the next day when today's close > its 200-day SMA; otherwise T-bills.
  - Trade at the close (MOC orders); 0.05% per side.
- **Period:** from 2000-01-01 (needs 200 days of QQQ history, which starts March 1999).
- **PASS needs all four:**
  1. full MAR > QQQ buy-and-hold's;
  2. full excess Sharpe > buy-and-hold's;
  3. hold-out MaxDD at least 5 points better than buy-and-hold's;
  4. full CAGR ≥ buy-and-hold's minus 2 points.

## T2: oil + silver trend (crash-prone commodities)
- **Evidence:** commodity time-series momentum (Moskowitz-Ooi-Pedersen 2012; Hurst et al. 2017). Oil (USO) and silver (SLV) both had crashes of −70% to −90%.
- **Rules:**
  - USO and SLV at 50% each. At month-end, hold an asset only if its close > its 10-month SMA of month-end closes; otherwise that half earns T-bills.
  - Applied from the next day.
- **Benchmark:** USO + SLV at 50/50, rebalanced monthly.
- **Period:** from 10 months after both ETFs exist (USO and SLV launched April 2006).
- **PASS needs all three:**
  1. full MAR > benchmark's;
  2. full excess Sharpe > benchmark's;
  3. hold-out MaxDD at least 5 points better than benchmark's.

## D1: risk parity (SPY / TLT / GLD) vs 60/40
- **Evidence:**
  - *For:* Asness-Frazzini-Pedersen (2012), and the case for weighting by risk rather than capital.
  - *Against:* without leverage it's bond-heavy, and bonds crashed in 2022.
  - So the hold-out is a hard exam.
- **Rules:** at each month-end, weights proportional to 1 / (63-day volatility) for SPY, TLT and GLD, applied from the next day. No leverage.
- **Benchmark:** 60% SPY / 40% TLT, rebalanced monthly.
- **Period:** from 2006-01-01 (GLD started Nov 2004).
- **PASS needs all three:**
  1. full excess Sharpe > 60/40's;
  2. full MAR > 60/40's;
  3. hold-out MaxDD at least 5 points better than 60/40's.

## D2: Permanent Portfolio (Harry Browne) vs 60/40
- **Evidence:** Browne (1981): a fixed 25% each in stocks, long bonds, gold and cash, one asset for each economic regime. Practitioner evidence of low drawdowns; little academic testing.
- **Rules:** 25% each in SPY, TLT, GLD and T-bills, rebalanced each January.
- **Benchmark:** 60/40 as in D1.
- **Period:** from 2006-01-01.
- **PASS:** same three criteria as D1.

## Robustness checks, decided now and run after the result (not tests)
- T1 with a 100-day SMA, and with next-open fills.
- T2 with each commodity on its own.
- D1 with a 21-day volatility window.
- D2 rebalanced monthly.

---
## RESULT (run 2026-12-13): **2 PASS (T1, D2), 2 FAIL** (output: `backtest/results/round7_output.txt`)

| Test | Key numbers | Verdict |
|---|---|---|
| **T1 QQQ 200-day trend** | CAGR 7.7% vs 8.2%; **MaxDD −55.8% vs −83.0%**; excess Sharpe 0.41 vs 0.36; hold-out DD −18.9% vs −34.8% | **PASS, but fragile** (see below) |
| T2 oil + silver trend | MAR 0.13 vs 0.03 and Sharpe 0.33 vs 0.18, but hold-out DD −30.3% vs −31.9% (needed 5 points) | FAIL |
| D1 risk parity | Excess Sharpe 0.77 vs 0.59; MAR 0.39 vs 0.25; hold-out DD −21.8% vs −26.8% (5.0 points, just short) | FAIL (near miss) |
| **D2 Permanent Portfolio** | Excess Sharpe 0.70 vs 0.59; **MaxDD −16.9% vs −31.4%**; hold-out DD −16.1% vs −26.8%; CAGR 6.9% vs 8.0% | **PASS** (robust: monthly rebalancing also passes) |

### Checks after the result (not tests)
- **T1's start-date dependence.** The test starts in 2000, at the peak of the dot-com bubble.
  - From 2003 on it would **fail**: CAGR 10.8% vs QQQ's 15.5%, excess Sharpe 0.62 vs 0.69.
  - It wins in crashes (2000–02: −14% vs −36% a year; 2008–09: +4% vs −5%; 2022+: DD −19% vs −35%) and lags badly in bull markets (2010–19: 9.4% vs 17.9%).
  - It's a crash insurance with a real premium, like U1. The 100-day SMA variant is weaker.
- **D2's character.**
  - About 1 point a year less return than 60/40, but half the drawdown.
  - In 2022, when stocks and bonds fell together, it lost −16% vs −27%: gold and cash did their job.
  - Its strong gold runs (2006–11, 2024–26) help. The caveat: gold's long dry spells (2012–18) are where it lagged.
- **D1 missed the hold-out bar by a rounding hair.** It goes on the watch list, never re-tested on this data.

### New process lesson (mistake log E9)
The pre-registration had no sub-period check, so a start date at a crash peak flattered T1. From now on every test pre-registers a **regime table** (5-year blocks and bull/bear periods) as standard robustness.

