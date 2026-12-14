# Why report (auto-generated 2026-12-14; 29 automated tests, 0 passed)

Descriptive only: this never changes a verdict or a rule. An event listed next to a drawdown was *happening at the time*; that is a hypothesis about the cause, not proof. Any idea from here must be tested as a new, pre-registered queue (`docs/rounds/auto-research.md`). Events come from the fixed list in `research/events.csv`.

## Patterns so far

- Strongest template so far: RSI2 (median t 0.44; the bar is 3.68).
- Asset class where timing works best: crypto (median t 1.73); worst: us (median t -1.01).
- Most common reason to fail: timing edge (t-stat) (29 of 29 tests).
- 18 of 29 strategies cut the drawdown enough but had no real timing edge: they protect in crashes and give the gain back by missing rallies.
- Typical way strategies fall behind buy-and-hold: partly in cash (19 of 29).
- Event that hurt the most strategies: COVID-19 crash (9 tests lost over 5% during it).
- In 12 of 29 tests the strategy's worst crash was deeper than just holding the asset.

### Pass rate and median timing t by template and asset class

| Template | bond | commodity | crypto | india | intl | reit | us |
|---|---|---|---|---|---|---|---|
| GOLDEN | 0/1 · t -0.7 | 0/1 · t 0.8 | 0/1 · t 1.4 | 0/4 · t -0.2 | 0/1 · t 0.5 | – | – |
| RSI2 | – | – | – | 0/1 · t -0.8 | 0/1 · t 1.7 | – | – |
| TREND200 | 0/1 · t 0.0 | – | 0/1 · t 2.0 | 0/2 · t 1.4 | 0/4 · t -0.3 | – | 0/1 · t -1.8 |
| TREND50 | – | – | – | – | 0/3 · t 0.4 | – | 0/1 · t -1.0 |
| TSMOM | 0/2 · t 0.7 | – | – | – | 0/2 · t -0.3 | 0/1 · t -0.7 | 0/1 · t -0.2 |

### Why tests failed (a test can fail several criteria)

| Criterion | Failed |
|---|---|
| timing edge (t-stat) | 29 |
| 2022+ hold-out Sharpe | 21 |
| full-period Sharpe | 19 |
| drawdown cut | 11 |

### What the worst drawdowns looked like

| Kind | Tests |
|---|---|
| crash | 21 |
| whipsaw | 4 |
| grind | 3 |
| volatile | 1 |

### Events during which strategies lost the most (over 5%, inside their worst drawdown)

| Event | Tests |
|---|---|
| COVID-19 crash | 9 |
| Dot-com crash | 6 |
| US credit downgrade and euro debt crisis | 5 |
| Global financial crisis | 4 |
| China stock crash and yuan devaluation | 4 |
| Euro debt crisis (Greece) and US flash crash | 3 |
| Oil price collapse | 3 |
| Crypto winter after the 2017 bubble | 2 |

## This week's tests (2026-12-14)

### A001 · GOLDEN on Nifty Realty → FAIL (t 0.22)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -49%** (2018-01-11 → 2020-03-24, 2.2 years): market crash: the asset fell -53%; the strategy lost -48%, so it protected a little. Biggest losses during: COVID-19 crash (-44%).
- **Worst 12 months vs buy-and-hold (-60%)** (2016-02-26 → 2017-03-07): partly in cash during a rise: asset +57%, strategy -3%.

### A002 · GOLDEN on Nifty Bank → FAIL (t -1.12)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -43%** (2019-06-03 → 2020-03-19, 0.8 years): market crash: the asset fell -36%; the strategy lost -43%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-33%).
- **Worst 12 months vs buy-and-hold (-151%)** (2009-03-12 → 2010-03-25): partly in cash during a rise: asset +179%, strategy +28%.

### A003 · RSI2 on Nifty Bank → FAIL (t -0.82)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -44%** (2020-01-17 → 2020-03-23, 0.2 years): market crash: the asset fell -47%; the strategy lost -44%, so it protected a little. Biggest losses during: COVID-19 crash (-44%).
- **Worst 12 months vs buy-and-hold (-162%)** (2009-03-12 → 2010-03-25): missed the rally: the asset rose +179% but the strategy was in cash 88% of the time (late re-entry after a sell signal).

### A004 · TREND200 on Bitcoin → FAIL (t 2.04)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -70%** (2017-12-16 → 2018-03-15, 0.2 years): market crash: the asset fell -53%; the strategy lost -67%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Crypto winter after the 2017 bubble (-70%).
- **Worst 12 months vs buy-and-hold (-503%)** (2020-03-13 → 2021-03-12): partly in cash during a rise: asset +1053%, strategy +551%. Fell furthest behind during: COVID-19 crash (-76%).

### A005 · TREND200 on UK (EWU) → FAIL (t -0.47)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -42%** (1998-04-14 → 2003-04-25, 5.0 years): market crash: the asset fell -33%; the strategy lost -41%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Russia default and LTCM collapse (-16%), Dot-com crash (-15%).
- **Worst 12 months vs buy-and-hold (-59%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +80%, strategy +21%.

### A006 · TREND200 on Australia (EWA) → FAIL (t -0.96)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -50%** (1997-07-02 → 2003-03-20, 5.7 years): whipsaw: 17 switches/yr vs 9 normally, in a sideways market (asset -8%); false signals and costs piled up. Biggest losses during: Dot-com crash (-15%), Asian financial crisis (-13%).
- **Worst 12 months vs buy-and-hold (-79%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +128%, strategy +49%. Fell furthest behind during: Lehman Brothers collapse (-25%).

### A007 · TREND200 on Dow 30 (DIA) → FAIL (t -1.81)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -52%** (1999-08-25 → 2003-04-25, 3.7 years): market crash: the asset fell -22%; the strategy lost -52%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-42%).
- **Worst 12 months vs buy-and-hold (-66%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +78%, strategy +12%. Fell furthest behind during: COVID-19 crash (-31%).

### A008 · TSMOM on Developed ex-US (EFA) → FAIL (t -0.49)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -36%** (2007-10-31 → 2012-09-05, 4.8 years): market crash: the asset fell -29%; the strategy lost -35%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: US credit downgrade and euro debt crisis (-24%), Global financial crisis (-20%), Euro debt crisis (Greece) and US flash crash (-15%).
- **Worst 12 months vs buy-and-hold (-76%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +78% but the strategy was in cash 56% of the time (late re-entry after a sell signal).

### A010 · TSMOM on Hong Kong (EWH) → FAIL (t -0.08)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -46%** (1999-12-27 → 2003-08-06, 3.6 years): market crash: the asset fell -40%; the strategy lost -45%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-42%).
- **Worst 12 months vs buy-and-hold (-114%)** (1998-09-01 → 1999-08-31): missed the rally: the asset rose +119% but the strategy was in cash 54% of the time (late re-entry after a sell signal). Fell furthest behind during: Russia default and LTCM collapse (-61%).

### A011 · GOLDEN on Gold (GLD) → FAIL (t 0.76)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -35%** (2011-08-22 → 2017-07-07, 5.9 years): market crash: the asset fell -36%; the strategy lost -33%, so it protected a little. Biggest losses during: US credit downgrade and euro debt crisis (-12%), Oil price collapse (-8%).
- **Worst 12 months vs buy-and-hold (-37%)** (2008-11-13 → 2009-11-12): partly in cash during a rise: asset +55%, strategy +17%. Fell furthest behind during: Global financial crisis (-31%), Lehman Brothers collapse (-15%).

### A012 · GOLDEN on Nifty Pharma → FAIL (t 0.90)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -36%** (2015-04-08 → 2020-05-19, 5.1 years): market crash: the asset fell -34%; the strategy lost -36%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-23%), Fed tightening and US-China trade war sell-off (-13%), IL&FS default (India credit scare) (-6%).
- **Worst 12 months vs buy-and-hold (-67%)** (2019-10-09 → 2020-10-13): whipsaw: 3 switches/yr; asset +67%, strategy +0%. Fell furthest behind during: COVID-19 crash (-35%).

### A013 · GOLDEN on US corporate bonds (LQD) → FAIL (t -0.73)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -22%** (2020-03-06 → 2020-03-19, 0.0 years): market crash: the asset fell -21%; the strategy lost -21%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-21%).
- **Worst 12 months vs buy-and-hold (-27%)** (2008-09-30 → 2009-09-29): partly in cash during a rise: asset +38%, strategy +12%. Fell furthest behind during: Global financial crisis (-22%), Lehman Brothers collapse (-11%).

### A014 · TREND50 on India MSCI (INDA) → FAIL (t -0.46)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -28%** (2014-09-05 → 2020-05-19, 5.7 years): slow grind down: asset -14%, strategy -27%. Biggest losses during: Oil price collapse (-24%), China stock crash and yuan devaluation (-13%).
- **Worst 12 months vs buy-and-hold (-78%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +107%, strategy +29%. Fell furthest behind during: COVID-19 crash (-34%).

### A015 · GOLDEN on China large caps (FXI) → FAIL (t 0.52)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -43%** (2018-01-26 → 2024-08-06, 6.5 years): market crash: the asset fell -45%; the strategy lost -41%, so it protected a little. Biggest losses during: COVID-19 crash (-13%), China tech crackdown (-13%).
- **Worst 12 months vs buy-and-hold (-98%)** (2008-10-28 → 2009-10-27): missed the rally: the asset rose +129% but the strategy was in cash 55% of the time (late re-entry after a sell signal). Fell furthest behind during: Lehman Brothers collapse (-37%), Global financial crisis (-23%).

### A016 · TREND50 on Taiwan (EWT) → FAIL (t 0.41)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -37%** (2002-02-14 → 2003-05-19, 1.3 years): market crash: the asset fell -33%; the strategy lost -35%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-11%).
- **Worst 12 months vs buy-and-hold (-102%)** (2008-11-21 → 2009-11-20): whipsaw: 29 switches/yr; asset +104%, strategy +1%. Fell furthest behind during: Global financial crisis (-44%), Lehman Brothers collapse (-18%).

### A017 · TREND200 on Hong Kong (EWH) → FAIL (t 0.06)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -41%** (1999-12-27 → 2002-07-09, 2.5 years): market crash: the asset fell -33%; the strategy lost -39%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-39%).
- **Worst 12 months vs buy-and-hold (-89%)** (1998-09-01 → 1999-08-31): partly in cash during a rise: asset +119%, strategy +30%. Fell furthest behind during: Russia default and LTCM collapse (-61%).

### A018 · TSMOM on US 7-10y Treasuries (IEF) → FAIL (t 1.36)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -10%** (2008-12-30 → 2009-06-10, 0.4 years): high volatility (11% vs 7% normally); asset -10%.
- **Worst 12 months vs buy-and-hold (-11%)** (2023-10-20 → 2024-10-21): whipsaw: 23 switches/yr; asset +11%, strategy -0%.

### A019 · TREND50 on Brazil (EWZ) → FAIL (t 0.84)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -48%** (2009-12-02 → 2016-02-26, 6.2 years): market crash: the asset fell -69%; the strategy lost -47%, so it protected a little. Biggest losses during: Oil price collapse (-26%), China stock crash and yuan devaluation (-15%), Euro debt crisis (Greece) and US flash crash (-11%), US credit downgrade and euro debt crisis (-6%).
- **Worst 12 months vs buy-and-hold (-130%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +195%, strategy +64%. Fell furthest behind during: Global financial crisis (-41%), Lehman Brothers collapse (-31%).

### A020 · TSMOM on Russell 2000 (IWM) → FAIL (t -0.21)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -27%** (2011-04-29 → 2012-01-23, 0.7 years): whipsaw: 16 switches/yr vs 6 normally, in a sideways market (asset -8%); false signals and costs piled up. Biggest losses during: US credit downgrade and euro debt crisis (-22%).
- **Worst 12 months vs buy-and-hold (-87%)** (2020-03-19 → 2021-03-18): partly in cash during a rise: asset +129%, strategy +41%. Fell furthest behind during: COVID-19 crash (-31%).

### A021 · TREND200 on US high yield (HYG) → FAIL (t 0.03)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -11%** (2014-06-25 → 2016-04-08, 1.8 years): whipsaw: 17 switches/yr vs 7 normally, in a sideways market (asset -5%); false signals and costs piled up.
- **Worst 12 months vs buy-and-hold (-32%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +58%, strategy +26%.

### A022 · RSI2 on Japan (EWJ) → FAIL (t 1.70)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -17%** (2011-02-01 → 2013-07-29, 2.5 years): slow grind down: asset +7%, strategy -15%. Biggest losses during: US credit downgrade and euro debt crisis (-6%).
- **Worst 12 months vs buy-and-hold (-72%)** (1998-10-02 → 1999-10-01): missed the rally: the asset rose +86% but the strategy was in cash 83% of the time (late re-entry after a sell signal). Fell furthest behind during: Russia default and LTCM collapse (-23%).

### A023 · TSMOM on US real estate (VNQ) → FAIL (t -0.72)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -42%** (2007-02-07 → 2009-10-28, 2.7 years): market crash: the asset fell -48%; the strategy lost -41%, so it protected a little. Biggest losses during: Global financial crisis (-15%).
- **Worst 12 months vs buy-and-hold (-124%)** (2009-03-09 → 2010-03-08): missed the rally: the asset rose +135% but the strategy was in cash 62% of the time (late re-entry after a sell signal).

### A024 · GOLDEN on Nifty Energy → FAIL (t -0.66)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -33%** (2014-06-09 → 2016-02-12, 1.7 years): market crash: the asset fell -29%; the strategy lost -33%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: China stock crash and yuan devaluation (-18%).
- **Worst 12 months vs buy-and-hold (-62%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +85%, strategy +23%. Fell furthest behind during: COVID-19 crash (-33%).

### A025 · TSMOM on US high yield (HYG) → FAIL (t -0.06)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -9%** (2008-05-01 → 2009-09-10, 1.4 years): whipsaw: 11 switches/yr vs 3 normally, in a sideways market (asset -3%); false signals and costs piled up.
- **Worst 12 months vs buy-and-hold (-50%)** (2009-03-10 → 2010-03-09): whipsaw: 5 switches/yr; asset +58%, strategy +8%.

### A026 · TREND200 on Nifty Metal → FAIL (t 2.11)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -25%** (2014-06-09 → 2014-11-20, 0.4 years): slow grind down: asset -19%, strategy -24%.
- **Worst 12 months vs buy-and-hold (-95%)** (2020-03-25 → 2021-04-06): partly in cash during a rise: asset +185%, strategy +91%. Fell furthest behind during: COVID-19 crash (-23%).

### A027 · GOLDEN on Bitcoin → FAIL (t 1.42)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -68%** (2017-12-16 → 2020-03-12, 2.2 years): market crash: the asset fell -72%; the strategy lost -65%, so it protected a little. Biggest losses during: Crypto winter after the 2017 bubble (-64%), COVID-19 crash (-48%).
- **Worst 12 months vs buy-and-hold (-340%)** (2020-03-30 → 2021-03-29): partly in cash during a rise: asset +875%, strategy +535%. Fell furthest behind during: COVID-19 crash (-46%).

### A028 · TREND200 on Nifty Pharma → FAIL (t 0.72)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -35%** (2015-04-08 → 2020-03-11, 4.9 years): market crash: the asset fell -45%; the strategy lost -35%, so it protected a little. Biggest losses during: Fed tightening and US-China trade war sell-off (-16%), IL&FS default (India credit scare) (-11%), COVID-19 crash (-9%).
- **Worst 12 months vs buy-and-hold (-41%)** (2020-03-24 → 2021-03-26): partly in cash during a rise: asset +85%, strategy +44%. Fell furthest behind during: COVID-19 crash (-30%).

### A029 · TREND200 on China large caps (FXI) → FAIL (t -0.04)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -62%** (2007-10-31 → 2023-08-14, 15.8 years): market crash: the asset fell -44%; the strategy lost -61%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Global financial crisis (-40%), China tech crackdown (-22%), China stock crash and yuan devaluation (-13%), Euro debt crisis (Greece) and US flash crash (-8%), COVID-19 crash (-7%).
- **Worst 12 months vs buy-and-hold (-101%)** (2008-10-28 → 2009-10-27): partly in cash during a rise: asset +129%, strategy +28%. Fell furthest behind during: Lehman Brothers collapse (-37%), Global financial crisis (-23%).

### A030 · TREND50 on Dow 30 (DIA) → FAIL (t -1.01)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -33%** (2007-07-19 → 2009-03-31, 1.7 years): market crash: the asset fell -43%; the strategy lost -33%, so it protected a little. Biggest losses during: Global financial crisis (-29%), Lehman Brothers collapse (-7%).
- **Worst 12 months vs buy-and-hold (-51%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +78%, strategy +26%. Fell furthest behind during: COVID-19 crash (-30%).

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
