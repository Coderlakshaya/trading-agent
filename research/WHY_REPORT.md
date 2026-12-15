# Why report (auto-generated 2026-12-15; 37 automated tests, 0 passed)

Descriptive only: this never changes a verdict or a rule. An event listed next to a drawdown was *happening at the time*; that is a hypothesis about the cause, not proof. Any idea from here must be tested as a new, pre-registered queue (`docs/rounds/auto-research.md`). Events come from the fixed list in `research/events.csv`.

## Patterns so far

- Strongest template so far: FASTBACK (median t 1.77; the bars are 3.68 for queue 1 and 3.78 for queue 2).
- Asset class where timing works best: crypto (median t 2.02); worst: reit (median t -0.72).
- Most common reason to fail: timing edge (t-stat) (37 of 37 tests).
- 22 of 37 strategies cut the drawdown enough but had no real timing edge: they protect in crashes and give the gain back by missing rallies.
- Typical way strategies fall behind buy-and-hold: partly in cash (24 of 37).
- Event that hurt the most strategies: COVID-19 crash (9 tests lost over 5% during it).
- In 14 of 37 tests the strategy's worst crash was deeper than just holding the asset.

### Pass rate and median timing t by template and asset class

| Template | bond | commodity | crypto | india | intl | reit | us |
|---|---|---|---|---|---|---|---|
| FASTBACK | – | 0/1 · t 1.8 | 0/1 · t 2.0 | 0/1 · t 0.2 | – | – | – |
| GOLDEN | 0/1 · t -0.7 | 0/1 · t 0.8 | 0/1 · t 1.4 | 0/4 · t -0.2 | 0/1 · t 0.5 | – | – |
| RSI2 | – | – | – | 0/1 · t -0.8 | 0/2 · t 1.6 | – | 0/1 · t 1.5 |
| TREND200 | 0/1 · t 0.0 | – | 0/1 · t 2.0 | 0/2 · t 1.4 | 0/5 · t -0.0 | – | 0/1 · t -1.8 |
| TREND50 | – | 0/1 · t 1.0 | – | – | 0/3 · t 0.4 | – | 0/1 · t -1.0 |
| TSMOM | 0/2 · t 0.7 | – | 0/1 · t 2.3 | – | 0/2 · t -0.3 | 0/1 · t -0.7 | 0/1 · t -0.2 |

### Why tests failed (a test can fail several criteria)

| Criterion | Failed |
|---|---|
| timing edge (t-stat) | 37 |
| 2022+ hold-out Sharpe | 23 |
| full-period Sharpe | 22 |
| drawdown cut | 15 |

### What the worst drawdowns looked like

| Kind | Tests |
|---|---|
| crash | 27 |
| whipsaw | 4 |
| grind | 4 |
| volatile | 2 |

### Events during which strategies lost the most (over 5%, inside their worst drawdown)

| Event | Tests |
|---|---|
| COVID-19 crash | 9 |
| Dot-com crash | 7 |
| US credit downgrade and euro debt crisis | 7 |
| Crypto winter after the 2017 bubble | 4 |
| Global financial crisis | 4 |
| Oil price collapse | 4 |
| China stock crash and yuan devaluation | 4 |
| Euro debt crisis (Greece) and US flash crash | 3 |

## This week's tests (2026-12-15)

### A031 · TSMOM on Bitcoin → FAIL (t 2.27)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -70%** (2017-12-16 → 2019-12-17, 2.0 years): market crash: the asset fell -62%; the strategy lost -67%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Crypto winter after the 2017 bubble (-64%).
- **Worst 12 months vs buy-and-hold (-639%)** (2020-03-13 → 2021-03-12): whipsaw: 11 switches/yr; asset +1053%, strategy +414%. Fell furthest behind during: COVID-19 crash (-74%).

### A032 · RSI2 on Russell 2000 (IWM) → FAIL (t 1.52)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -19%** (2011-06-07 → 2011-08-08, 0.2 years): high volatility (32% vs 24% normally); asset -18%. Biggest losses during: US credit downgrade and euro debt crisis (-19%).
- **Worst 12 months vs buy-and-hold (-121%)** (2020-03-19 → 2021-03-18): missed the rally: the asset rose +129% but the strategy was in cash 92% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-31%).

### A033 · TREND50 on Silver (SLV) → FAIL (t 1.01)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -54%** (2026-01-28 → 2026-09-29, 0.7 years): market crash: the asset fell -45%; the strategy lost -52%, so it lost MORE than just holding: it sold late and bought back late.
- **Worst 12 months vs buy-and-hold (-87%)** (2025-03-10 → 2026-03-10): partly in cash during a rise: asset +171%, strategy +84%. Fell furthest behind during: US tariff shock (-7%).

### A034 · RSI2 on Australia (EWA) → FAIL (t 1.55)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -21%** (2011-08-01 → 2016-04-05, 4.7 years): slow grind down: asset -8%, strategy -21%. Biggest losses during: US credit downgrade and euro debt crisis (-11%).
- **Worst 12 months vs buy-and-hold (-131%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +133% but the strategy was in cash 86% of the time (late re-entry after a sell signal).

### A035 · TREND200 on Germany (EWG) → FAIL (t 0.26)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -50%** (1998-07-20 → 2003-04-25, 4.8 years): market crash: the asset fell -52%; the strategy lost -50%, so it protected a little. Biggest losses during: Dot-com crash (-28%), Russia default and LTCM collapse (-23%).
- **Worst 12 months vs buy-and-hold (-68%)** (2020-03-19 → 2021-03-18): partly in cash during a rise: asset +90%, strategy +22%. Fell furthest behind during: COVID-19 crash (-31%).

### B001 · FASTBACK on Nifty Auto → FAIL (t 0.22)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -27%** (2017-12-29 → 2019-10-07, 1.8 years): market crash: the asset fell -38%; the strategy lost -26%, so it protected a little.
- **Worst 12 months vs buy-and-hold (-50%)** (2020-04-07 → 2021-04-16): partly in cash during a rise: asset +117%, strategy +67%. Fell furthest behind during: COVID-19 crash (-30%).

### B003 · FASTBACK on Silver (SLV) → FAIL (t 1.77)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -49%** (2011-04-28 → 2019-06-17, 8.1 years): market crash: the asset fell -70%; the strategy lost -49%, so it protected a little. Biggest losses during: Oil price collapse (-14%).
- **Worst 12 months vs buy-and-hold (-46%)** (2020-03-19 → 2021-03-18): partly in cash during a rise: asset +115%, strategy +69%. Fell furthest behind during: COVID-19 crash (-25%).

### B004 · FASTBACK on Bitcoin → FAIL (t 2.00)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -79%** (2017-12-16 → 2019-01-11, 1.1 years): market crash: the asset fell -79%; the strategy lost -77%, so it protected a little. Biggest losses during: Crypto winter after the 2017 bubble (-77%).
- **Worst 12 months vs buy-and-hold (-349%)** (2020-03-13 → 2021-03-12): partly in cash during a rise: asset +1053%, strategy +704%. Fell furthest behind during: COVID-19 crash (-53%).

## All automated tests

| Id | Test | Verdict | t | Worst drawdown | Kind | Fell behind B&H by | How |
|---|---|---|---|---|---|---|---|
| A001 | GOLDEN on Nifty Realty | FAIL | 0.22 | -49% (2018) | crash | -60% (2017) | partly in cash |
| A002 | GOLDEN on Nifty Bank | FAIL | -1.12 | -43% (2019) | crash | -151% (2010) | partly in cash |
| A003 | RSI2 on Nifty Bank | FAIL | -0.82 | -44% (2020) | crash | -162% (2010) | missed rally |
| A004 | TREND200 on Bitcoin | FAIL | 2.04 | -70% (2017) | crash | -503% (2021) | partly in cash |
| A005 | TREND200 on UK (EWU) | FAIL | -0.47 | -42% (1998) | crash | -59% (2010) | partly in cash |
| A006 | TREND200 on Australia (EWA) | FAIL | -0.96 | -50% (1997) | whipsaw | -79% (2009) | partly in cash |
| A007 | TREND200 on Dow 30 (DIA) | FAIL | -1.81 | -52% (1999) | crash | -66% (2021) | partly in cash |
| A008 | TSMOM on Developed ex-US (EFA) | FAIL | -0.49 | -36% (2007) | crash | -76% (2010) | missed rally |
| A010 | TSMOM on Hong Kong (EWH) | FAIL | -0.08 | -46% (1999) | crash | -114% (1999) | missed rally |
| A011 | GOLDEN on Gold (GLD) | FAIL | 0.76 | -35% (2011) | crash | -37% (2009) | partly in cash |
| A012 | GOLDEN on Nifty Pharma | FAIL | 0.90 | -36% (2015) | crash | -67% (2020) | whipsaw |
| A013 | GOLDEN on US corporate bonds (LQD) | FAIL | -0.73 | -22% (2020) | crash | -27% (2009) | partly in cash |
| A014 | TREND50 on India MSCI (INDA) | FAIL | -0.46 | -28% (2014) | grind | -78% (2021) | partly in cash |
| A015 | GOLDEN on China large caps (FXI) | FAIL | 0.52 | -43% (2018) | crash | -98% (2009) | missed rally |
| A016 | TREND50 on Taiwan (EWT) | FAIL | 0.41 | -37% (2002) | crash | -102% (2009) | whipsaw |
| A017 | TREND200 on Hong Kong (EWH) | FAIL | 0.06 | -41% (1999) | crash | -89% (1999) | partly in cash |
| A018 | TSMOM on US 7-10y Treasuries (IEF) | FAIL | 1.36 | -10% (2008) | volatile | -11% (2024) | whipsaw |
| A019 | TREND50 on Brazil (EWZ) | FAIL | 0.84 | -48% (2009) | crash | -130% (2009) | partly in cash |
| A020 | TSMOM on Russell 2000 (IWM) | FAIL | -0.21 | -27% (2011) | whipsaw | -87% (2021) | partly in cash |
| A021 | TREND200 on US high yield (HYG) | FAIL | 0.03 | -11% (2014) | whipsaw | -32% (2010) | partly in cash |
| A022 | RSI2 on Japan (EWJ) | FAIL | 1.70 | -17% (2011) | grind | -72% (1999) | missed rally |
| A023 | TSMOM on US real estate (VNQ) | FAIL | -0.72 | -42% (2007) | crash | -124% (2010) | missed rally |
| A024 | GOLDEN on Nifty Energy | FAIL | -0.66 | -33% (2014) | crash | -62% (2021) | partly in cash |
| A025 | TSMOM on US high yield (HYG) | FAIL | -0.06 | -9% (2008) | whipsaw | -50% (2010) | whipsaw |
| A026 | TREND200 on Nifty Metal | FAIL | 2.11 | -25% (2014) | grind | -95% (2021) | partly in cash |
| A027 | GOLDEN on Bitcoin | FAIL | 1.42 | -68% (2017) | crash | -340% (2021) | partly in cash |
| A028 | TREND200 on Nifty Pharma | FAIL | 0.72 | -35% (2015) | crash | -41% (2021) | partly in cash |
| A029 | TREND200 on China large caps (FXI) | FAIL | -0.04 | -62% (2007) | crash | -101% (2009) | partly in cash |
| A030 | TREND50 on Dow 30 (DIA) | FAIL | -1.01 | -33% (2007) | crash | -51% (2021) | partly in cash |
| A031 | TSMOM on Bitcoin | FAIL | 2.27 | -70% (2017) | crash | -639% (2021) | whipsaw |
| A032 | RSI2 on Russell 2000 (IWM) | FAIL | 1.52 | -19% (2011) | volatile | -121% (2021) | missed rally |
| A033 | TREND50 on Silver (SLV) | FAIL | 1.01 | -54% (2026) | crash | -87% (2026) | partly in cash |
| A034 | RSI2 on Australia (EWA) | FAIL | 1.55 | -21% (2011) | grind | -131% (2010) | missed rally |
| A035 | TREND200 on Germany (EWG) | FAIL | 0.26 | -50% (1998) | crash | -68% (2021) | partly in cash |
| B001 | FASTBACK on Nifty Auto | FAIL | 0.22 | -27% (2017) | crash | -50% (2021) | partly in cash |
| B003 | FASTBACK on Silver (SLV) | FAIL | 1.77 | -49% (2011) | crash | -46% (2021) | partly in cash |
| B004 | FASTBACK on Bitcoin | FAIL | 2.00 | -79% (2017) | crash | -349% (2021) | partly in cash |
