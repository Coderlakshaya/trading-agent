# Why report (auto-generated 2026-12-15; 102 automated tests, 0 passed)

Descriptive only: this never changes a verdict or a rule. An event listed next to a drawdown was *happening at the time*; that is a hypothesis about the cause, not proof. Any idea from here must be tested as a new, pre-registered queue (`docs/rounds/auto-research.md`). Events come from the fixed list in `research/events.csv`.

## Patterns so far

- Strongest template so far: RSI2 (median t 1.04; the bars are 3.68 for queue 1 and 3.78 for queue 2).
- Asset class where timing works best: crypto (median t 1.71); worst: us (median t -0.90).
- Most common reason to fail: timing edge (t-stat) (102 of 102 tests).
- 64 of 102 strategies cut the drawdown enough but had no real timing edge: they protect in crashes and give the gain back by missing rallies.
- Typical way strategies fall behind buy-and-hold: partly in cash (73 of 102).
- Event that hurt the most strategies: COVID-19 crash (19 tests lost over 5% during it).
- In 35 of 102 tests the strategy's worst crash was deeper than just holding the asset.

### Pass rate and median timing t by template and asset class

| Template | bond | commodity | crypto | india | intl | reit | us |
|---|---|---|---|---|---|---|---|
| FASTBACK | 0/4 · t 0.1 | 0/3 · t 1.8 | 0/1 · t 2.0 | 0/5 · t 0.2 | 0/5 · t -0.1 | – | 0/1 · t -1.2 |
| GOLDEN | 0/2 · t -0.4 | 0/2 · t 1.0 | 0/1 · t 1.4 | 0/5 · t -0.3 | 0/3 · t 0.5 | – | 0/1 · t 0.6 |
| RSI2 | 0/1 · t 1.0 | – | 0/1 · t 1.1 | 0/2 · t -0.5 | 0/3 · t 1.6 | – | 0/1 · t 1.5 |
| SAFE200 | – | 0/2 · t 0.8 | 0/1 · t 1.4 | – | 0/5 · t -0.1 | 0/1 · t -0.8 | 0/1 · t -0.6 |
| TREND200 | 0/1 · t 0.0 | 0/1 · t 1.5 | 0/1 · t 2.0 | 0/2 · t 1.4 | 0/9 · t -0.4 | – | 0/1 · t -1.8 |
| TREND50 | 0/2 · t 0.1 | 0/2 · t 0.7 | – | – | 0/9 · t -0.2 | – | 0/2 · t -1.0 |
| TSMOM | 0/2 · t 0.7 | 0/1 · t 0.5 | 0/1 · t 2.3 | 0/1 · t 1.8 | 0/3 · t -0.5 | 0/1 · t -0.7 | 0/1 · t -0.2 |
| VOLFILT | 0/1 · t -0.8 | 0/1 · t 1.0 | – | 0/4 · t 0.1 | 0/2 · t -0.1 | – | 0/3 · t -1.1 |

### Why tests failed (a test can fail several criteria)

| Criterion | Failed |
|---|---|
| timing edge (t-stat) | 102 |
| 2022+ hold-out Sharpe | 73 |
| full-period Sharpe | 65 |
| drawdown cut | 38 |

### What the worst drawdowns looked like

| Kind | Tests |
|---|---|
| crash | 67 |
| grind | 20 |
| whipsaw | 11 |
| volatile | 4 |

### Events during which strategies lost the most (over 5%, inside their worst drawdown)

| Event | Tests |
|---|---|
| COVID-19 crash | 19 |
| Global financial crisis | 19 |
| US credit downgrade and euro debt crisis | 18 |
| Oil price collapse | 18 |
| Dot-com crash | 15 |
| China stock crash and yuan devaluation | 15 |
| Fed rate hikes and inflation shock | 11 |
| Euro debt crisis (Greece) and US flash crash | 10 |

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

### A036 · GOLDEN on US 20y+ Treasuries (TLT) → FAIL (t -0.11)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -27%** (2008-12-30 → 2011-07-01, 2.5 years): slow grind down: asset -14%, strategy -26%. Biggest losses during: Global financial crisis (-14%).
- **Worst 12 months vs buy-and-hold (-18%)** (2023-10-20 → 2024-10-21): whipsaw: 3 switches/yr; asset +16%, strategy -2%.

### A037 · TREND50 on China large caps (FXI) → FAIL (t 0.23)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -41%** (2007-10-31 → 2009-03-20, 1.4 years): market crash: the asset fell -61%; the strategy lost -39%, so it protected a little. Biggest losses during: Global financial crisis (-39%).
- **Worst 12 months vs buy-and-hold (-97%)** (2008-10-28 → 2009-10-27): partly in cash during a rise: asset +129%, strategy +32%. Fell furthest behind during: Global financial crisis (-38%), Lehman Brothers collapse (-37%).

### A038 · TREND50 on Developed ex-US (EFA) → FAIL (t -0.12)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -28%** (2011-02-18 → 2016-10-12, 5.6 years): slow grind down: asset +11%, strategy -27%. Biggest losses during: China stock crash and yuan devaluation (-8%), Brexit vote (-6%), US credit downgrade and euro debt crisis (-6%).
- **Worst 12 months vs buy-and-hold (-60%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +78%, strategy +18%.

### A039 · GOLDEN on Mexico (EWW) → FAIL (t -1.10)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -76%** (2013-04-11 → 2020-03-24, 7.0 years): market crash: the asset fell -60%; the strategy lost -75%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-47%), Fed tightening and US-China trade war sell-off (-17%), Taper tantrum (Fed hints at slower bond buying) (-13%), Oil price collapse (-9%).
- **Worst 12 months vs buy-and-hold (-101%)** (1999-01-15 → 2000-01-13): whipsaw: 3 switches/yr; asset +122%, strategy +21%.

### A040 · GOLDEN on Nifty IT → FAIL (t -0.28)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -36%** (2019-04-30 → 2020-03-23, 0.9 years): market crash: the asset fell -32%; the strategy lost -36%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-33%).
- **Worst 12 months vs buy-and-hold (-119%)** (2009-03-04 → 2010-03-18): partly in cash during a rise: asset +208%, strategy +89%.

### A041 · TREND50 on Japan (EWJ) → FAIL (t -0.21)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -34%** (2004-04-12 → 2017-01-19, 12.8 years): slow grind down: asset +35%, strategy -33%. Biggest losses during: Global financial crisis (-16%), China stock crash and yuan devaluation (-9%), US credit downgrade and euro debt crisis (-5%).
- **Worst 12 months vs buy-and-hold (-47%)** (1998-10-02 → 1999-10-01): partly in cash during a rise: asset +86%, strategy +39%. Fell furthest behind during: Russia default and LTCM collapse (-20%).

### A042 · TREND50 on Emerging markets (EEM) → FAIL (t -0.46)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -49%** (2007-07-23 → 2016-02-24, 8.6 years): market crash: the asset fell -23%; the strategy lost -48%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Global financial crisis (-40%), Oil price collapse (-11%), Euro debt crisis (Greece) and US flash crash (-10%), Taper tantrum (Fed hints at slower bond buying) (-7%), US credit downgrade and euro debt crisis (-6%).
- **Worst 12 months vs buy-and-hold (-109%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +128%, strategy +18%. Fell furthest behind during: Global financial crisis (-35%), Lehman Brothers collapse (-26%).

### A043 · TREND200 on Emerging markets (EEM) → FAIL (t -0.40)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -45%** (2010-04-14 → 2016-06-28, 6.2 years): slow grind down: asset -13%, strategy -44%. Biggest losses during: Euro debt crisis (Greece) and US flash crash (-16%), Oil price collapse (-13%), US credit downgrade and euro debt crisis (-8%).
- **Worst 12 months vs buy-and-hold (-83%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +128%, strategy +44%. Fell furthest behind during: Lehman Brothers collapse (-26%), Global financial crisis (-15%).

### A044 · RSI2 on Nifty Pharma → FAIL (t -0.10)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -13%** (2015-04-17 → 2015-11-10, 0.6 years): slow grind down: asset -12%, strategy -13%. Biggest losses during: China stock crash and yuan devaluation (-6%).
- **Worst 12 months vs buy-and-hold (-77%)** (2020-03-24 → 2021-03-26): missed the rally: the asset rose +85% but the strategy was in cash 87% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-44%).

### A045 · TREND200 on Brazil (EWZ) → FAIL (t 0.15)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -59%** (2010-01-06 → 2025-04-07, 15.2 years): market crash: the asset fell -41%; the strategy lost -59%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-19%), Oil price collapse (-19%), Fed tightening and US-China trade war sell-off (-17%), Euro debt crisis (Greece) and US flash crash (-10%), US tariff shock (-7%).
- **Worst 12 months vs buy-and-hold (-127%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +195%, strategy +67%. Fell furthest behind during: Lehman Brothers collapse (-31%), Global financial crisis (-28%).

### A046 · RSI2 on US 20y+ Treasuries (TLT) → FAIL (t 0.97)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -11%** (2003-07-16 → 2004-04-20, 0.8 years): slow grind down: asset -1%, strategy -10%.
- **Worst 12 months vs buy-and-hold (-41%)** (2019-03-11 → 2020-03-09): missed the rally: the asset rose +44% but the strategy was in cash 88% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-18%).

### A047 · TREND50 on UK (EWU) → FAIL (t -2.74)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -72%** (1997-07-16 → 2003-04-01, 5.7 years): market crash: the asset fell -20%; the strategy lost -71%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-47%).
- **Worst 12 months vs buy-and-hold (-49%)** (1998-10-09 → 1999-10-08): whipsaw: 45 switches/yr; asset +30%, strategy -19%. Fell furthest behind during: Russia default and LTCM collapse (-11%).

### A048 · TREND50 on Gold (GLD) → FAIL (t 0.29)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -41%** (2011-08-22 → 2016-01-19, 4.4 years): market crash: the asset fell -42%; the strategy lost -40%, so it protected a little. Biggest losses during: Oil price collapse (-23%), China stock crash and yuan devaluation (-7%), US credit downgrade and euro debt crisis (-6%).
- **Worst 12 months vs buy-and-hold (-42%)** (2008-09-12 → 2009-09-11): whipsaw: 27 switches/yr; asset +35%, strategy -7%. Fell furthest behind during: Global financial crisis (-31%), Lehman Brothers collapse (-19%).

### A049 · TSMOM on Taiwan (EWT) → FAIL (t -1.06)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -61%** (2002-04-17 → 2006-08-28, 4.4 years): whipsaw: 17 switches/yr vs 6 normally, in a sideways market (asset +3%); false signals and costs piled up. Biggest losses during: Dot-com crash (-55%).
- **Worst 12 months vs buy-and-hold (-94%)** (2008-11-21 → 2009-11-20): missed the rally: the asset rose +104% but the strategy was in cash 78% of the time (late re-entry after a sell signal). Fell furthest behind during: Lehman Brothers collapse (-18%), Global financial crisis (-16%).

### A051 · TREND200 on Agriculture (DBA) → FAIL (t 1.48)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -38%** (2008-02-26 → 2020-10-29, 12.7 years): market crash: the asset fell -64%; the strategy lost -37%, so it cushioned the fall. Biggest losses during: Global financial crisis (-19%), Oil price collapse (-6%).
- **Worst 12 months vs buy-and-hold (-37%)** (2008-12-08 → 2009-12-07): missed the rally: the asset rose +21% but the strategy was in cash 61% of the time (late re-entry after a sell signal). Fell furthest behind during: Global financial crisis (-8%).

### A052 · TREND200 on Mexico (EWW) → FAIL (t -0.65)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -59%** (2013-04-11 → 2020-10-29, 7.6 years): market crash: the asset fell -49%; the strategy lost -59%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-15%).
- **Worst 12 months vs buy-and-hold (-97%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +137%, strategy +40%.

### A053 · TREND50 on Russell 2000 (IWM) → FAIL (t -0.90)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -41%** (2007-06-04 → 2009-03-31, 1.8 years): market crash: the asset fell -49%; the strategy lost -41%, so it protected a little. Biggest losses during: Global financial crisis (-36%), Lehman Brothers collapse (-6%).
- **Worst 12 months vs buy-and-hold (-71%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +97%, strategy +26%.

### A054 · TREND50 on US 20y+ Treasuries (TLT) → FAIL (t -0.80)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -35%** (2020-03-09 → 2026-12-02, 6.7 years): market crash: the asset fell -41%; the strategy lost -33%, so it protected a little. Biggest losses during: Fed rate hikes and inflation shock (-8%).
- **Worst 12 months vs buy-and-hold (-30%)** (2011-02-11 → 2012-02-10): partly in cash during a rise: asset +38%, strategy +8%. Fell furthest behind during: US credit downgrade and euro debt crisis (-8%).

### A055 · RSI2 on Bitcoin → FAIL (t 1.10)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -33%** (2018-01-31 → 2019-09-29, 1.7 years): slow grind down: asset -20%, strategy -32%. Biggest losses during: Crypto winter after the 2017 bubble (-21%).
- **Worst 12 months vs buy-and-hold (-2342%)** (2016-12-17 → 2017-12-16): missed the rally: the asset rose +2384% but the strategy was in cash 88% of the time (late re-entry after a sell signal).

### A056 · GOLDEN on Commodities (DBC) → FAIL (t 1.33)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -45%** (2008-07-02 → 2020-10-29, 12.3 years): market crash: the asset fell -71%; the strategy lost -43%, so it protected a little. Biggest losses during: Global financial crisis (-23%), Fed tightening and US-China trade war sell-off (-16%), Euro debt crisis (Greece) and US flash crash (-12%), Oil price collapse (-7%), US credit downgrade and euro debt crisis (-7%), COVID-19 crash (-6%).
- **Worst 12 months vs buy-and-hold (-34%)** (2020-04-28 → 2021-04-27): partly in cash during a rise: asset +71%, strategy +37%.

### A057 · RSI2 on India MSCI (INDA) → FAIL (t 0.88)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -13%** (2014-10-20 → 2015-04-30, 0.5 years): whipsaw: 19 switches/yr vs 12 normally, in a sideways market (asset -1%); false signals and costs piled up. Biggest losses during: Oil price collapse (-11%).
- **Worst 12 months vs buy-and-hold (-95%)** (2020-03-24 → 2021-03-23): missed the rally: the asset rose +107% but the strategy was in cash 94% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-32%).

### A059 · TREND200 on India MSCI (INDA) → FAIL (t -0.86)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -30%** (2018-01-23 → 2020-07-08, 2.5 years): high volatility (32% vs 21% normally); asset -17%.
- **Worst 12 months vs buy-and-hold (-71%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +107%, strategy +36%. Fell furthest behind during: COVID-19 crash (-32%).

### A060 · TSMOM on Agriculture (DBA) → FAIL (t 0.46)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -44%** (2008-02-26 → 2017-02-27, 9.0 years): market crash: the asset fell -51%; the strategy lost -43%, so it protected a little. Biggest losses during: Global financial crisis (-39%), Lehman Brothers collapse (-22%), Oil price collapse (-16%), US credit downgrade and euro debt crisis (-6%).
- **Worst 12 months vs buy-and-hold (-31%)** (2020-06-29 → 2021-06-28): missed the rally: the asset rose +38% but the strategy was in cash 55% of the time (late re-entry after a sell signal).

### A061 · GOLDEN on Japan (EWJ) → FAIL (t 0.67)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -28%** (2006-05-09 → 2012-06-01, 6.1 years): market crash: the asset fell -40%; the strategy lost -28%, so it protected a little. Biggest losses during: Euro debt crisis (Greece) and US flash crash (-7%), Global financial crisis (-5%).
- **Worst 12 months vs buy-and-hold (-44%)** (1998-10-02 → 1999-10-01): partly in cash during a rise: asset +86%, strategy +42%. Fell furthest behind during: Russia default and LTCM collapse (-23%).

### A062 · TSMOM on Nifty Pharma → FAIL (t 1.79)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -23%** (2018-09-07 → 2019-06-10, 0.8 years): market crash: the asset fell -22%; the strategy lost -22%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed tightening and US-China trade war sell-off (-12%), IL&FS default (India credit scare) (-10%).
- **Worst 12 months vs buy-and-hold (-59%)** (2020-03-24 → 2021-03-26): partly in cash during a rise: asset +85%, strategy +26%. Fell furthest behind during: COVID-19 crash (-45%).

### A063 · GOLDEN on S&P 500 (SPY) → FAIL (t 0.60)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -34%** (2020-02-19 → 2020-03-23, 0.1 years): market crash: the asset fell -33%; the strategy lost -33%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-34%).
- **Worst 12 months vs buy-and-hold (-46%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +72%, strategy +26%.

### A064 · TREND50 on US corporate bonds (LQD) → FAIL (t 0.96)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -8%** (2015-02-02 → 2016-02-19, 1.0 years): slow grind down: asset -5%, strategy -8%.
- **Worst 12 months vs buy-and-hold (-20%)** (2020-03-20 → 2021-03-19): partly in cash during a rise: asset +26%, strategy +6%. Fell furthest behind during: COVID-19 crash (-21%).

### A065 · TREND50 on Mexico (EWW) → FAIL (t -0.46)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -49%** (2011-01-18 → 2020-10-06, 9.7 years): market crash: the asset fell -36%; the strategy lost -49%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Oil price collapse (-6%), US credit downgrade and euro debt crisis (-5%), COVID-19 crash (-5%).
- **Worst 12 months vs buy-and-hold (-90%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +137%, strategy +47%.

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

### B005 · SAFE200 on Australia (EWA) → FAIL (t -0.10)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -46%** (2021-06-14 → 2023-10-19, 2.3 years): slow grind down: asset -14%, strategy -46%. Biggest losses during: Fed rate hikes and inflation shock (-24%).
- **Worst 12 months vs buy-and-hold (-78%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +133%, strategy +55%.

### B006 · FASTBACK on US high yield (HYG) → FAIL (t 0.34)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -15%** (2009-01-06 → 2009-04-07, 0.2 years): whipsaw: 16 switches/yr vs 7 normally, in a sideways market (asset -10%); false signals and costs piled up. Biggest losses during: Global financial crisis (-9%).
- **Worst 12 months vs buy-and-hold (-28%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +58%, strategy +31%.

### B007 · SAFE200 on Developed ex-US (EFA) → FAIL (t 0.32)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -26%** (2021-09-07 → 2022-10-20, 1.1 years): market crash: the asset fell -28%; the strategy lost -26%, so it protected a little. Biggest losses during: Fed rate hikes and inflation shock (-15%), Russia invades Ukraine; commodity spike (-7%).
- **Worst 12 months vs buy-and-hold (-64%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +78%, strategy +14%.

### B008 · FASTBACK on China large caps (FXI) → FAIL (t -0.23)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -64%** (2007-10-31 → 2024-02-08, 16.3 years): market crash: the asset fell -54%; the strategy lost -63%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Global financial crisis (-53%), China tech crackdown (-36%), China stock crash and yuan devaluation (-21%), Fed rate hikes and inflation shock (-13%), Fed tightening and US-China trade war sell-off (-8%), COVID-19 crash (-8%), Euro debt crisis (Greece) and US flash crash (-7%).
- **Worst 12 months vs buy-and-hold (-88%)** (2008-10-28 → 2009-10-27): partly in cash during a rise: asset +129%, strategy +41%. Fell furthest behind during: Global financial crisis (-38%), Lehman Brothers collapse (-37%).

### B009 · FASTBACK on Australia (EWA) → FAIL (t -0.14)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -41%** (1997-07-02 → 2003-03-20, 5.7 years): whipsaw: 19 switches/yr vs 11 normally, in a sideways market (asset -8%); false signals and costs piled up. Biggest losses during: Asian financial crisis (-14%), Dot-com crash (-11%), Russia default and LTCM collapse (-5%).
- **Worst 12 months vs buy-and-hold (-66%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +128%, strategy +62%. Fell furthest behind during: Lehman Brothers collapse (-25%), Global financial crisis (-16%).

### B010 · FASTBACK on Nifty Realty → FAIL (t 1.63)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -49%** (2014-06-09 → 2016-03-28, 1.8 years): market crash: the asset fell -45%; the strategy lost -46%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: China stock crash and yuan devaluation (-15%).
- **Worst 12 months vs buy-and-hold (-43%)** (2020-05-20 → 2021-06-04): partly in cash during a rise: asset +118%, strategy +75%.

### B011 · FASTBACK on Commodities (DBC) → FAIL (t 1.89)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -40%** (2022-06-09 → 2025-05-28, 3.0 years): market crash: the asset fell -23%; the strategy lost -39%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-21%), Russia invades Ukraine; commodity spike (-13%), US tariff shock (-7%).
- **Worst 12 months vs buy-and-hold (-26%)** (2020-04-28 → 2021-04-27): partly in cash during a rise: asset +71%, strategy +44%.

### B012 · FASTBACK on US 7-10y Treasuries (IEF) → FAIL (t -0.09)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -14%** (2008-12-30 → 2010-04-15, 1.3 years): whipsaw: 22 switches/yr vs 12 normally, in a sideways market (asset -6%); false signals and costs piled up.
- **Worst 12 months vs buy-and-hold (-13%)** (2009-06-11 → 2010-06-10): whipsaw: 29 switches/yr; asset +10%, strategy -3%.

### B013 · SAFE200 on Nasdaq-100 (QQQ) → FAIL (t -0.56)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -31%** (2021-12-27 → 2022-10-20, 0.8 years): market crash: the asset fell -32%; the strategy lost -29%, so it protected a little. Biggest losses during: Fed rate hikes and inflation shock (-28%).
- **Worst 12 months vs buy-and-hold (-56%)** (2002-10-10 → 2003-10-09): partly in cash during a rise: asset +73%, strategy +17%.

### B014 · FASTBACK on US corporate bonds (LQD) → FAIL (t 0.64)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -10%** (2015-02-02 → 2016-02-19, 1.0 years): whipsaw: 23 switches/yr vs 8 normally, in a sideways market (asset -5%); false signals and costs piled up.
- **Worst 12 months vs buy-and-hold (-18%)** (2020-03-20 → 2021-03-19): partly in cash during a rise: asset +26%, strategy +7%. Fell furthest behind during: COVID-19 crash (-21%).

### B015 · SAFE200 on Gold (GLD) → FAIL (t 1.08)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -35%** (2020-08-06 → 2022-10-20, 2.2 years): market crash: the asset fell -21%; the strategy lost -34%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-11%), Russia invades Ukraine; commodity spike (-6%).
- **Worst 12 months vs buy-and-hold (-28%)** (2008-09-12 → 2009-09-11): whipsaw: 13 switches/yr; asset +35%, strategy +8%. Fell furthest behind during: Global financial crisis (-25%), Lehman Brothers collapse (-13%).

### B016 · VOLFILT on South Korea (EWY) → FAIL (t 0.59)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -36%** (2011-05-02 → 2017-01-03, 5.7 years): slow grind down: asset -15%, strategy -35%. Biggest losses during: US credit downgrade and euro debt crisis (-10%), Oil price collapse (-6%).
- **Worst 12 months vs buy-and-hold (-178%)** (2025-05-30 → 2026-06-01): partly in cash during a rise: asset +259%, strategy +81%.

### B017 · SAFE200 on India MSCI (INDA) → FAIL (t -0.96)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -35%** (2013-02-01 → 2020-02-24, 7.1 years): slow grind down: asset +33%, strategy -34%. Biggest losses during: Taper tantrum (Fed hints at slower bond buying) (-11%), India demonetisation (-10%), Oil price collapse (-8%).
- **Worst 12 months vs buy-and-hold (-70%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +107%, strategy +37%. Fell furthest behind during: COVID-19 crash (-31%).

### B018 · FASTBACK on Nifty Pharma → FAIL (t -0.17)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -46%** (2015-04-08 → 2020-03-11, 4.9 years): market crash: the asset fell -45%; the strategy lost -46%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed tightening and US-China trade war sell-off (-16%), IL&FS default (India credit scare) (-11%), COVID-19 crash (-9%).
- **Worst 12 months vs buy-and-hold (-41%)** (2020-03-24 → 2021-03-26): partly in cash during a rise: asset +85%, strategy +44%. Fell furthest behind during: COVID-19 crash (-30%).

### B019 · FASTBACK on US 20y+ Treasuries (TLT) → FAIL (t -0.37)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -40%** (2020-08-04 → 2026-12-02, 6.3 years): market crash: the asset fell -42%; the strategy lost -39%, so it protected a little. Biggest losses during: Fed rate hikes and inflation shock (-10%).
- **Worst 12 months vs buy-and-hold (-23%)** (2015-06-29 → 2016-06-27): whipsaw: 27 switches/yr; asset +24%, strategy +1%. Fell furthest behind during: China stock crash and yuan devaluation (-22%).

### B020 · VOLFILT on Nifty Energy → FAIL (t -0.18)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -24%** (2024-08-01 → 2026-03-30, 1.7 years): market crash: the asset fell -21%; the strategy lost -22%, so it lost MORE than just holding: it sold late and bought back late.
- **Worst 12 months vs buy-and-hold (-71%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +85%, strategy +14%. Fell furthest behind during: COVID-19 crash (-33%).

### B021 · VOLFILT on Nifty Pharma → FAIL (t 0.81)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -22%** (2015-07-20 → 2018-07-17, 3.0 years): market crash: the asset fell -32%; the strategy lost -22%, so it protected a little. Biggest losses during: China stock crash and yuan devaluation (-11%).
- **Worst 12 months vs buy-and-hold (-55%)** (2020-03-24 → 2021-03-26): partly in cash during a rise: asset +85%, strategy +30%. Fell furthest behind during: COVID-19 crash (-44%).

### B022 · SAFE200 on Mexico (EWW) → FAIL (t 0.33)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -55%** (2013-04-11 → 2020-03-18, 6.9 years): market crash: the asset fell -56%; the strategy lost -55%, so it protected a little. Biggest losses during: COVID-19 crash (-16%), Taper tantrum (Fed hints at slower bond buying) (-11%).
- **Worst 12 months vs buy-and-hold (-98%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +137%, strategy +39%.

### B023 · FASTBACK on Japan (EWJ) → FAIL (t 0.01)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -44%** (2006-05-09 → 2016-07-01, 10.1 years): slow grind down: asset -14%, strategy -44%. Biggest losses during: Global financial crisis (-16%), China stock crash and yuan devaluation (-11%), Euro debt crisis (Greece) and US flash crash (-7%), US credit downgrade and euro debt crisis (-5%).
- **Worst 12 months vs buy-and-hold (-32%)** (1998-09-01 → 1999-08-31): partly in cash during a rise: asset +71%, strategy +39%. Fell furthest behind during: Russia default and LTCM collapse (-23%).

### B024 · VOLFILT on S&P 500 (SPY) → FAIL (t 0.11)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -21%** (1999-07-16 → 2003-04-16, 3.8 years): market crash: the asset fell -34%; the strategy lost -21%, so it protected a little. Biggest losses during: Dot-com crash (-15%).
- **Worst 12 months vs buy-and-hold (-57%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +78%, strategy +20%. Fell furthest behind during: COVID-19 crash (-30%).

### B025 · SAFE200 on US real estate (VNQ) → FAIL (t -0.83)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -48%** (2007-02-07 → 2008-10-14, 1.7 years): market crash: the asset fell -41%; the strategy lost -47%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Global financial crisis (-41%), Lehman Brothers collapse (-29%).
- **Worst 12 months vs buy-and-hold (-91%)** (2009-03-09 → 2010-03-08): partly in cash during a rise: asset +135%, strategy +44%.

### B028 · VOLFILT on US 7-10y Treasuries (IEF) → FAIL (t -0.82)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -14%** (2020-08-04 → 2024-05-30, 3.8 years): slow grind down: asset -19%, strategy -14%.
- **Worst 12 months vs buy-and-hold (-13%)** (2011-02-09 → 2012-02-08): partly in cash during a rise: asset +18%, strategy +5%. Fell furthest behind during: US credit downgrade and euro debt crisis (-6%).

### B029 · VOLFILT on Dow 30 (DIA) → FAIL (t -1.18)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -45%** (1999-08-25 → 2003-04-25, 3.7 years): market crash: the asset fell -22%; the strategy lost -45%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-39%).
- **Worst 12 months vs buy-and-hold (-64%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +78%, strategy +14%. Fell furthest behind during: COVID-19 crash (-31%).

### B030 · FASTBACK on Nifty FMCG → FAIL (t -1.41)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -32%** (2018-08-31 → 2020-05-05, 1.7 years): high volatility (23% vs 17% normally); asset -17%. Biggest losses during: IL&FS default (India credit scare) (-17%), COVID-19 crash (-7%), Fed tightening and US-China trade war sell-off (-7%).
- **Worst 12 months vs buy-and-hold (-35%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +48%, strategy +13%. Fell furthest behind during: COVID-19 crash (-28%).

### B031 · VOLFILT on Nifty 50 → FAIL (t -0.55)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -18%** (2021-10-18 → 2023-03-13, 1.4 years): whipsaw: 14 switches/yr vs 9 normally, in a sideways market (asset -6%); false signals and costs piled up. Biggest losses during: Fed rate hikes and inflation shock (-12%).
- **Worst 12 months vs buy-and-hold (-65%)** (2009-03-12 → 2010-03-25): partly in cash during a rise: asset +104%, strategy +39%.

### B032 · SAFE200 on Bitcoin → FAIL (t 1.36)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -72%** (2021-05-05 → 2023-03-10, 1.8 years): market crash: the asset fell -70%; the strategy lost -70%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-17%).
- **Worst 12 months vs buy-and-hold (-651%)** (2020-03-13 → 2021-08-23): partly in cash during a rise: asset +912%, strategy +261%. Fell furthest behind during: COVID-19 crash (-109%).

### B033 · FASTBACK on Germany (EWG) → FAIL (t 0.91)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -46%** (1998-07-20 → 2003-01-21, 4.5 years): market crash: the asset fell -53%; the strategy lost -46%, so it protected a little. Biggest losses during: Dot-com crash (-35%), Russia default and LTCM collapse (-23%).
- **Worst 12 months vs buy-and-hold (-53%)** (2020-03-19 → 2021-03-18): partly in cash during a rise: asset +90%, strategy +37%. Fell furthest behind during: COVID-19 crash (-33%).

### B034 · FASTBACK on Dow 30 (DIA) → FAIL (t -1.20)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -47%** (1999-08-25 → 2003-04-01, 3.6 years): market crash: the asset fell -24%; the strategy lost -47%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-39%).
- **Worst 12 months vs buy-and-hold (-41%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +78%, strategy +37%. Fell furthest behind during: COVID-19 crash (-30%).

### B035 · VOLFILT on Nifty Bank → FAIL (t 0.35)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -21%** (2013-01-15 → 2014-01-27, 1.0 years): slow grind down: asset -17%, strategy -20%. Biggest losses during: Taper tantrum (Fed hints at slower bond buying) (-9%).
- **Worst 12 months vs buy-and-hold (-118%)** (2009-03-12 → 2010-03-25): partly in cash during a rise: asset +179%, strategy +61%.

### B036 · FASTBACK on Nifty Metal → FAIL (t 2.70)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -42%** (2014-06-09 → 2016-01-08, 1.6 years): market crash: the asset fell -49%; the strategy lost -41%, so it protected a little. Biggest losses during: China stock crash and yuan devaluation (-11%).
- **Worst 12 months vs buy-and-hold (-41%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +182%, strategy +141%. Fell furthest behind during: COVID-19 crash (-24%).

### B037 · VOLFILT on Russell 2000 (IWM) → FAIL (t -1.05)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -30%** (2014-01-22 → 2016-11-03, 2.8 years): slow grind down: asset +2%, strategy -30%. Biggest losses during: China stock crash and yuan devaluation (-6%).
- **Worst 12 months vs buy-and-hold (-79%)** (2020-03-19 → 2021-03-18): partly in cash during a rise: asset +129%, strategy +50%. Fell furthest behind during: COVID-19 crash (-31%).

### B039 · VOLFILT on Australia (EWA) → FAIL (t -0.77)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -43%** (1997-07-02 → 2001-12-17, 4.5 years): slow grind down: asset -12%, strategy -42%. Biggest losses during: Dot-com crash (-15%), Asian financial crisis (-6%).
- **Worst 12 months vs buy-and-hold (-79%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +128%, strategy +49%. Fell furthest behind during: Lehman Brothers collapse (-25%).

### B040 · VOLFILT on Agriculture (DBA) → FAIL (t 0.99)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -39%** (2008-06-26 → 2020-10-29, 12.3 years): market crash: the asset fell -63%; the strategy lost -37%, so it cushioned the fall. Biggest losses during: Oil price collapse (-6%), Global financial crisis (-5%).
- **Worst 12 months vs buy-and-hold (-37%)** (2008-12-08 → 2009-12-07): missed the rally: the asset rose +21% but the strategy was in cash 61% of the time (late re-entry after a sell signal). Fell furthest behind during: Global financial crisis (-8%).

### B041 · FASTBACK on Gold (GLD) → FAIL (t 0.74)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -49%** (2011-08-22 → 2016-01-19, 4.4 years): market crash: the asset fell -42%; the strategy lost -47%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Oil price collapse (-25%), US credit downgrade and euro debt crisis (-12%), China stock crash and yuan devaluation (-7%).
- **Worst 12 months vs buy-and-hold (-34%)** (2008-09-12 → 2009-09-11): partly in cash during a rise: asset +35%, strategy +2%. Fell furthest behind during: Global financial crisis (-31%), Lehman Brothers collapse (-19%).

### B042 · FASTBACK on Hong Kong (EWH) → FAIL (t -0.27)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -46%** (1997-08-07 → 1998-10-06, 1.2 years): market crash: the asset fell -59%; the strategy lost -45%, so it protected a little. Biggest losses during: Asian financial crisis (-27%), Russia default and LTCM collapse (-22%).
- **Worst 12 months vs buy-and-hold (-89%)** (1998-09-01 → 1999-08-31): partly in cash during a rise: asset +119%, strategy +30%. Fell furthest behind during: Russia default and LTCM collapse (-61%).

### B043 · SAFE200 on Oil (USO) → FAIL (t 0.56)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -69%** (2008-07-14 → 2020-01-22, 11.5 years): market crash: the asset fell -90%; the strategy lost -69%, so it protected a little. Biggest losses during: Global financial crisis (-19%), Fed tightening and US-China trade war sell-off (-10%).
- **Worst 12 months vs buy-and-hold (-122%)** (2020-04-29 → 2021-04-28): missed the rally: the asset rose +155% but the strategy was in cash 63% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-12%).

### B044 · SAFE200 on Taiwan (EWT) → FAIL (t -0.10)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -31%** (2026-10-05 → 2026-11-16, 0.1 years): market crash: the asset fell -22%; the strategy lost -30%, so it lost MORE than just holding: it sold late and bought back late.
- **Worst 12 months vs buy-and-hold (-86%)** (2009-01-21 → 2010-01-20): partly in cash during a rise: asset +106%, strategy +20%. Fell furthest behind during: Global financial crisis (-12%).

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
| A022 | RSI2 on Japan (EWJ) | FAIL | 1.70 | -17% (2011) | grind | -71% (1999) | missed rally |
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
| A036 | GOLDEN on US 20y+ Treasuries (TLT) | FAIL | -0.11 | -27% (2008) | grind | -18% (2024) | whipsaw |
| A037 | TREND50 on China large caps (FXI) | FAIL | 0.23 | -41% (2007) | crash | -97% (2009) | partly in cash |
| A038 | TREND50 on Developed ex-US (EFA) | FAIL | -0.12 | -28% (2011) | grind | -60% (2010) | partly in cash |
| A039 | GOLDEN on Mexico (EWW) | FAIL | -1.10 | -76% (2013) | crash | -101% (2000) | whipsaw |
| A040 | GOLDEN on Nifty IT | FAIL | -0.28 | -36% (2019) | crash | -119% (2010) | partly in cash |
| A041 | TREND50 on Japan (EWJ) | FAIL | -0.21 | -34% (2004) | grind | -47% (1999) | partly in cash |
| A042 | TREND50 on Emerging markets (EEM) | FAIL | -0.46 | -49% (2007) | crash | -109% (2009) | partly in cash |
| A043 | TREND200 on Emerging markets (EEM) | FAIL | -0.40 | -45% (2010) | grind | -83% (2009) | partly in cash |
| A044 | RSI2 on Nifty Pharma | FAIL | -0.10 | -13% (2015) | grind | -77% (2021) | missed rally |
| A045 | TREND200 on Brazil (EWZ) | FAIL | 0.15 | -59% (2010) | crash | -127% (2009) | partly in cash |
| A046 | RSI2 on US 20y+ Treasuries (TLT) | FAIL | 0.97 | -11% (2003) | grind | -41% (2020) | missed rally |
| A047 | TREND50 on UK (EWU) | FAIL | -2.74 | -72% (1997) | crash | -49% (1999) | whipsaw |
| A048 | TREND50 on Gold (GLD) | FAIL | 0.29 | -41% (2011) | crash | -42% (2009) | whipsaw |
| A049 | TSMOM on Taiwan (EWT) | FAIL | -1.06 | -61% (2002) | whipsaw | -94% (2009) | missed rally |
| A051 | TREND200 on Agriculture (DBA) | FAIL | 1.48 | -38% (2008) | crash | -37% (2009) | missed rally |
| A052 | TREND200 on Mexico (EWW) | FAIL | -0.65 | -59% (2013) | crash | -97% (2010) | partly in cash |
| A053 | TREND50 on Russell 2000 (IWM) | FAIL | -0.90 | -41% (2007) | crash | -71% (2010) | partly in cash |
| A054 | TREND50 on US 20y+ Treasuries (TLT) | FAIL | -0.80 | -35% (2020) | crash | -30% (2012) | partly in cash |
| A055 | RSI2 on Bitcoin | FAIL | 1.10 | -33% (2018) | grind | -2342% (2017) | missed rally |
| A056 | GOLDEN on Commodities (DBC) | FAIL | 1.33 | -45% (2008) | crash | -34% (2021) | partly in cash |
| A057 | RSI2 on India MSCI (INDA) | FAIL | 0.88 | -13% (2014) | whipsaw | -95% (2021) | missed rally |
| A059 | TREND200 on India MSCI (INDA) | FAIL | -0.86 | -30% (2018) | volatile | -71% (2021) | partly in cash |
| A060 | TSMOM on Agriculture (DBA) | FAIL | 0.46 | -44% (2008) | crash | -31% (2021) | missed rally |
| A061 | GOLDEN on Japan (EWJ) | FAIL | 0.67 | -28% (2006) | crash | -44% (1999) | partly in cash |
| A062 | TSMOM on Nifty Pharma | FAIL | 1.79 | -23% (2018) | crash | -59% (2021) | partly in cash |
| A063 | GOLDEN on S&P 500 (SPY) | FAIL | 0.60 | -34% (2020) | crash | -46% (2010) | partly in cash |
| A064 | TREND50 on US corporate bonds (LQD) | FAIL | 0.96 | -8% (2015) | grind | -20% (2021) | partly in cash |
| A065 | TREND50 on Mexico (EWW) | FAIL | -0.46 | -49% (2011) | crash | -90% (2010) | partly in cash |
| B001 | FASTBACK on Nifty Auto | FAIL | 0.22 | -27% (2017) | crash | -50% (2021) | partly in cash |
| B003 | FASTBACK on Silver (SLV) | FAIL | 1.77 | -49% (2011) | crash | -46% (2021) | partly in cash |
| B004 | FASTBACK on Bitcoin | FAIL | 2.00 | -79% (2017) | crash | -349% (2021) | partly in cash |
| B005 | SAFE200 on Australia (EWA) | FAIL | -0.10 | -46% (2021) | grind | -78% (2010) | partly in cash |
| B006 | FASTBACK on US high yield (HYG) | FAIL | 0.34 | -15% (2009) | whipsaw | -28% (2010) | partly in cash |
| B007 | SAFE200 on Developed ex-US (EFA) | FAIL | 0.32 | -26% (2021) | crash | -64% (2010) | partly in cash |
| B008 | FASTBACK on China large caps (FXI) | FAIL | -0.23 | -64% (2007) | crash | -88% (2009) | partly in cash |
| B009 | FASTBACK on Australia (EWA) | FAIL | -0.14 | -41% (1997) | whipsaw | -66% (2009) | partly in cash |
| B010 | FASTBACK on Nifty Realty | FAIL | 1.63 | -49% (2014) | crash | -43% (2021) | partly in cash |
| B011 | FASTBACK on Commodities (DBC) | FAIL | 1.89 | -40% (2022) | crash | -26% (2021) | partly in cash |
| B012 | FASTBACK on US 7-10y Treasuries (IEF) | FAIL | -0.09 | -14% (2008) | whipsaw | -13% (2010) | whipsaw |
| B013 | SAFE200 on Nasdaq-100 (QQQ) | FAIL | -0.56 | -31% (2021) | crash | -56% (2003) | partly in cash |
| B014 | FASTBACK on US corporate bonds (LQD) | FAIL | 0.64 | -10% (2015) | whipsaw | -18% (2021) | partly in cash |
| B015 | SAFE200 on Gold (GLD) | FAIL | 1.08 | -35% (2020) | crash | -28% (2009) | whipsaw |
| B016 | VOLFILT on South Korea (EWY) | FAIL | 0.59 | -36% (2011) | grind | -178% (2026) | partly in cash |
| B017 | SAFE200 on India MSCI (INDA) | FAIL | -0.96 | -35% (2013) | grind | -70% (2021) | partly in cash |
| B018 | FASTBACK on Nifty Pharma | FAIL | -0.17 | -46% (2015) | crash | -41% (2021) | partly in cash |
| B019 | FASTBACK on US 20y+ Treasuries (TLT) | FAIL | -0.37 | -40% (2020) | crash | -23% (2016) | whipsaw |
| B020 | VOLFILT on Nifty Energy | FAIL | -0.18 | -24% (2024) | crash | -71% (2021) | partly in cash |
| B021 | VOLFILT on Nifty Pharma | FAIL | 0.81 | -22% (2015) | crash | -55% (2021) | partly in cash |
| B022 | SAFE200 on Mexico (EWW) | FAIL | 0.33 | -55% (2013) | crash | -98% (2010) | partly in cash |
| B023 | FASTBACK on Japan (EWJ) | FAIL | 0.01 | -44% (2006) | grind | -32% (1999) | partly in cash |
| B024 | VOLFILT on S&P 500 (SPY) | FAIL | 0.11 | -21% (1999) | crash | -57% (2021) | partly in cash |
| B025 | SAFE200 on US real estate (VNQ) | FAIL | -0.83 | -48% (2007) | crash | -91% (2010) | partly in cash |
| B028 | VOLFILT on US 7-10y Treasuries (IEF) | FAIL | -0.82 | -14% (2020) | grind | -13% (2012) | partly in cash |
| B029 | VOLFILT on Dow 30 (DIA) | FAIL | -1.18 | -45% (1999) | crash | -64% (2021) | partly in cash |
| B030 | FASTBACK on Nifty FMCG | FAIL | -1.41 | -32% (2018) | volatile | -35% (2021) | partly in cash |
| B031 | VOLFILT on Nifty 50 | FAIL | -0.55 | -18% (2021) | whipsaw | -65% (2010) | partly in cash |
| B032 | SAFE200 on Bitcoin | FAIL | 1.36 | -72% (2021) | crash | -651% (2021) | partly in cash |
| B033 | FASTBACK on Germany (EWG) | FAIL | 0.91 | -46% (1998) | crash | -53% (2021) | partly in cash |
| B034 | FASTBACK on Dow 30 (DIA) | FAIL | -1.20 | -47% (1999) | crash | -41% (2021) | partly in cash |
| B035 | VOLFILT on Nifty Bank | FAIL | 0.35 | -21% (2013) | grind | -118% (2010) | partly in cash |
| B036 | FASTBACK on Nifty Metal | FAIL | 2.70 | -42% (2014) | crash | -41% (2021) | partly in cash |
| B037 | VOLFILT on Russell 2000 (IWM) | FAIL | -1.05 | -30% (2014) | grind | -79% (2021) | partly in cash |
| B039 | VOLFILT on Australia (EWA) | FAIL | -0.77 | -43% (1997) | grind | -79% (2009) | partly in cash |
| B040 | VOLFILT on Agriculture (DBA) | FAIL | 0.99 | -39% (2008) | crash | -37% (2009) | missed rally |
| B041 | FASTBACK on Gold (GLD) | FAIL | 0.74 | -49% (2011) | crash | -34% (2009) | partly in cash |
| B042 | FASTBACK on Hong Kong (EWH) | FAIL | -0.27 | -46% (1997) | crash | -89% (1999) | partly in cash |
| B043 | SAFE200 on Oil (USO) | FAIL | 0.56 | -69% (2008) | crash | -122% (2021) | missed rally |
| B044 | SAFE200 on Taiwan (EWT) | FAIL | -0.10 | -31% (2026) | crash | -86% (2010) | partly in cash |
