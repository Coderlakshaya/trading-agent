# Why report (auto-generated 2026-12-14; 14 automated tests, 0 passed)

Descriptive only: this never changes a verdict or a rule. An event listed next to a drawdown was *happening at the time*; that is a hypothesis about the cause, not proof. Any idea from here must be tested as a new, pre-registered queue (`docs/rounds/auto-research.md`). Events come from the fixed list in `research/events.csv`.

## Patterns so far

- Strongest template so far: GOLDEN (median t 0.37; the bar is 3.68).
- Asset class where timing works best: crypto (median t 2.04); worst: us (median t -1.81).
- Most common reason to fail: timing edge (t-stat) (14 of 14 tests).
- 6 of 14 strategies cut the drawdown enough but had no real timing edge: they protect in crashes and give the gain back by missing rallies.
- Typical way strategies fall behind buy-and-hold: partly in cash (9 of 14).
- Event that hurt the most strategies: COVID-19 crash (6 tests lost over 5% during it).
- In 8 of 14 tests the strategy's worst crash was deeper than just holding the asset.

### Pass rate and median timing t by template and asset class

| Template | bond | commodity | crypto | india | intl | us |
|---|---|---|---|---|---|---|
| GOLDEN | 0/1 · t -0.7 | 0/1 · t 0.8 | – | 0/3 · t 0.2 | 0/1 · t 0.5 | – |
| RSI2 | – | – | – | 0/1 · t -0.8 | – | – |
| TREND200 | – | – | 0/1 · t 2.0 | – | 0/2 · t -0.7 | 0/1 · t -1.8 |
| TREND50 | – | – | – | – | 0/1 · t -0.5 | – |
| TSMOM | – | – | – | – | 0/2 · t -0.3 | – |

### Why tests failed (a test can fail several criteria)

| Criterion | Failed |
|---|---|
| timing edge (t-stat) | 14 |
| full-period Sharpe | 11 |
| 2022+ hold-out Sharpe | 10 |
| drawdown cut | 8 |

### What the worst drawdowns looked like

| Kind | Tests |
|---|---|
| crash | 12 |
| whipsaw | 1 |
| grind | 1 |

### Events during which strategies lost the most (over 5%, inside their worst drawdown)

| Event | Tests |
|---|---|
| COVID-19 crash | 6 |
| Dot-com crash | 4 |
| US credit downgrade and euro debt crisis | 2 |
| Oil price collapse | 2 |
| Crypto winter after the 2017 bubble | 1 |
| Russia default and LTCM collapse | 1 |
| Asian financial crisis | 1 |
| Global financial crisis | 1 |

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
