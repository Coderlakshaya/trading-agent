# Why report (auto-generated 2026-12-16; 150 automated tests, 0 passed)

Descriptive only: this never changes a verdict or a rule. An event listed next to a drawdown was *happening at the time*; that is a hypothesis about the cause, not proof. Any idea from here must be tested as a new, pre-registered queue (`docs/rounds/auto-research.md`). Events come from the fixed list in `research/events.csv`.

## Patterns so far

- Strongest template so far: RSI2 (median t 0.76; the bars are 3.68 for queue 1 and 3.78 for queue 2).
- Asset class where timing works best: crypto (median t 1.71); worst: reit (median t -0.77).
- Most common reason to fail: timing edge (t-stat) (150 of 150 tests).
- 95 of 150 strategies cut the drawdown enough but had no real timing edge: they protect in crashes and give the gain back by missing rallies.
- Typical way strategies fall behind buy-and-hold: partly in cash (105 of 150).
- Event that hurt the most strategies: Global financial crisis (29 tests lost over 5% during it).
- In 48 of 150 tests the strategy's worst crash was deeper than just holding the asset.

### Pass rate and median timing t by template and asset class

| Template | bond | commodity | crypto | india | intl | reit | us |
|---|---|---|---|---|---|---|---|
| FASTBACK | 0/4 · t 0.1 | 0/5 · t 1.4 | 0/1 · t 2.0 | 0/6 · t 0.1 | 0/8 · t -0.2 | – | 0/3 · t -0.4 |
| GOLDEN | 0/2 · t -0.4 | 0/2 · t 1.0 | 0/1 · t 1.4 | 0/6 · t -0.4 | 0/5 · t -0.6 | – | 0/1 · t 0.6 |
| RSI2 | 0/2 · t 0.3 | 0/1 · t 0.8 | 0/1 · t 1.1 | 0/4 · t 0.1 | 0/5 · t 1.5 | 0/1 · t 0.5 | 0/1 · t 1.5 |
| SAFE200 | – | 0/3 · t 1.1 | 0/1 · t 1.4 | – | 0/7 · t -0.0 | 0/1 · t -0.8 | 0/1 · t -0.6 |
| TREND200 | 0/2 · t -0.1 | 0/1 · t 1.5 | 0/1 · t 2.0 | 0/2 · t 1.4 | 0/10 · t -0.2 | 0/1 · t -1.0 | 0/1 · t -1.8 |
| TREND50 | 0/2 · t 0.1 | 0/2 · t 0.7 | – | 0/4 · t 1.9 | 0/11 · t -0.2 | 0/1 · t -1.9 | 0/3 · t -0.9 |
| TSMOM | 0/2 · t 0.7 | 0/1 · t 0.5 | 0/1 · t 2.3 | 0/3 · t -0.5 | 0/4 · t -0.3 | 0/1 · t -0.7 | 0/1 · t -0.2 |
| VOLFILT | 0/2 · t -1.5 | 0/2 · t 0.4 | – | 0/6 · t 0.2 | 0/10 · t -0.1 | 0/1 · t -0.0 | 0/3 · t -1.1 |

### Why tests failed (a test can fail several criteria)

| Criterion | Failed |
|---|---|
| timing edge (t-stat) | 150 |
| 2022+ hold-out Sharpe | 109 |
| full-period Sharpe | 95 |
| drawdown cut | 55 |

### What the worst drawdowns looked like

| Kind | Tests |
|---|---|
| crash | 94 |
| grind | 35 |
| whipsaw | 13 |
| volatile | 8 |

### Events during which strategies lost the most (over 5%, inside their worst drawdown)

| Event | Tests |
|---|---|
| Global financial crisis | 29 |
| COVID-19 crash | 27 |
| Dot-com crash | 25 |
| US credit downgrade and euro debt crisis | 25 |
| Oil price collapse | 23 |
| China stock crash and yuan devaluation | 20 |
| Fed rate hikes and inflation shock | 18 |
| Euro debt crisis (Greece) and US flash crash | 16 |

## This week's tests (2026-12-16)

### A066 · RSI2 on Nifty IT → FAIL (t 0.26)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -21%** (2021-11-22 → 2024-04-19, 2.4 years): slow grind down: asset -7%, strategy -21%. Biggest losses during: Fed rate hikes and inflation shock (-15%).
- **Worst 12 months vs buy-and-hold (-198%)** (2009-03-04 → 2010-03-18): missed the rally: the asset rose +208% but the strategy was in cash 92% of the time (late re-entry after a sell signal).

### A067 · GOLDEN on Nifty Auto → FAIL (t -0.44)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -33%** (2020-01-17 → 2020-09-24, 0.7 years): high volatility (42% vs 21% normally); asset -12%. Biggest losses during: COVID-19 crash (-24%).
- **Worst 12 months vs buy-and-hold (-90%)** (2020-04-07 → 2021-04-16): partly in cash during a rise: asset +117%, strategy +27%. Fell furthest behind during: COVID-19 crash (-30%).

### A068 · TREND50 on Nasdaq-100 (QQQ) → FAIL (t 0.31)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -40%** (2000-03-27 → 2001-10-31, 1.6 years): market crash: the asset fell -71%; the strategy lost -39%, so it cushioned the fall. Biggest losses during: Dot-com crash (-39%).
- **Worst 12 months vs buy-and-hold (-67%)** (2020-03-23 → 2021-03-22): partly in cash during a rise: asset +88%, strategy +21%. Fell furthest behind during: COVID-19 crash (-25%).

### A069 · RSI2 on Oil (USO) → FAIL (t 0.76)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -31%** (2008-07-21 → 2020-01-15, 11.5 years): market crash: the asset fell -88%; the strategy lost -30%, so it cushioned the fall. Biggest losses during: Global financial crisis (-11%).
- **Worst 12 months vs buy-and-hold (-149%)** (2020-04-29 → 2021-04-28): missed the rally: the asset rose +155% but the strategy was in cash 97% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-12%).

### A070 · TSMOM on Nifty Realty → FAIL (t -0.49)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -49%** (2018-01-11 → 2021-04-19, 3.3 years): slow grind down: asset -18%, strategy -48%. Biggest losses during: COVID-19 crash (-29%).
- **Worst 12 months vs buy-and-hold (-105%)** (2020-05-20 → 2021-06-04): missed the rally: the asset rose +118% but the strategy was in cash 59% of the time (late re-entry after a sell signal).

### A071 · GOLDEN on Australia (EWA) → FAIL (t -1.58)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -54%** (1997-07-02 → 2003-03-13, 5.7 years): slow grind down: asset -13%, strategy -53%. Biggest losses during: Dot-com crash (-26%), Asian financial crisis (-20%), September 11 attacks (-10%).
- **Worst 12 months vs buy-and-hold (-86%)** (2008-11-21 → 2009-11-20): missed the rally: the asset rose +128% but the strategy was in cash 51% of the time (late re-entry after a sell signal). Fell furthest behind during: Lehman Brothers collapse (-25%).

### A072 · TREND50 on Nifty Metal → FAIL (t 1.66)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -30%** (2021-08-16 → 2022-02-22, 0.5 years): whipsaw: 56 switches/yr vs 16 normally, in a sideways market (asset -4%); false signals and costs piled up.
- **Worst 12 months vs buy-and-hold (-89%)** (2020-09-25 → 2021-10-18): partly in cash during a rise: asset +196%, strategy +107%.

### A073 · TREND50 on Nifty Realty → FAIL (t 3.27)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -34%** (2014-06-09 → 2016-03-28, 1.8 years): market crash: the asset fell -45%; the strategy lost -30%, so it protected a little. Biggest losses during: China stock crash and yuan devaluation (-15%).
- **Worst 12 months vs buy-and-hold (-48%)** (2016-11-22 → 2017-11-23): partly in cash during a rise: asset +106%, strategy +58%. Fell furthest behind during: India demonetisation (-7%).

### A074 · TREND50 on Nifty IT → FAIL (t 2.10)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -22%** (2015-03-03 → 2017-09-26, 2.6 years): slow grind down: asset -17%, strategy -21%. Biggest losses during: China stock crash and yuan devaluation (-8%).
- **Worst 12 months vs buy-and-hold (-64%)** (2020-03-24 → 2021-03-26): partly in cash during a rise: asset +127%, strategy +63%. Fell furthest behind during: COVID-19 crash (-26%).

### A075 · RSI2 on US real estate (VNQ) → FAIL (t 0.45)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -23%** (2011-07-29 → 2020-02-28, 8.6 years): slow grind down: asset +103%, strategy -23%. Biggest losses during: US credit downgrade and euro debt crisis (-10%), COVID-19 crash (-9%), Fed tightening and US-China trade war sell-off (-7%).
- **Worst 12 months vs buy-and-hold (-121%)** (2009-03-09 → 2010-03-08): missed the rally: the asset rose +135% but the strategy was in cash 92% of the time (late re-entry after a sell signal).

### A076 · RSI2 on US corporate bonds (LQD) → FAIL (t -0.35)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -18%** (2020-02-28 → 2020-03-19, 0.1 years): high volatility (44% vs 8% normally); asset -19%. Biggest losses during: COVID-19 crash (-17%).
- **Worst 12 months vs buy-and-hold (-39%)** (2008-09-30 → 2009-09-29): missed the rally: the asset rose +38% but the strategy was in cash 88% of the time (late re-entry after a sell signal). Fell furthest behind during: Global financial crisis (-20%), Lehman Brothers collapse (-11%).

### A078 · TREND50 on Germany (EWG) → FAIL (t 0.15)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -33%** (2009-10-15 → 2012-01-17, 2.3 years): high volatility (33% vs 25% normally); asset -10%. Biggest losses during: US credit downgrade and euro debt crisis (-8%), Euro debt crisis (Greece) and US flash crash (-7%).
- **Worst 12 months vs buy-and-hold (-65%)** (2009-03-06 → 2010-03-05): partly in cash during a rise: asset +71%, strategy +5%.

### A079 · TREND50 on Nifty FMCG → FAIL (t 0.16)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -28%** (2018-08-31 → 2020-05-05, 1.7 years): high volatility (23% vs 17% normally); asset -17%. Biggest losses during: IL&FS default (India credit scare) (-7%), COVID-19 crash (-6%).
- **Worst 12 months vs buy-and-hold (-35%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +48%, strategy +13%. Fell furthest behind during: COVID-19 crash (-28%).

### A080 · TSMOM on Germany (EWG) → FAIL (t 0.30)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -36%** (2007-12-10 → 2011-08-19, 3.7 years): market crash: the asset fell -38%; the strategy lost -35%, so it protected a little. Biggest losses during: US credit downgrade and euro debt crisis (-31%), Euro debt crisis (Greece) and US flash crash (-18%), Global financial crisis (-13%).
- **Worst 12 months vs buy-and-hold (-80%)** (2020-03-19 → 2021-03-18): whipsaw: 11 switches/yr; asset +90%, strategy +10%. Fell furthest behind during: COVID-19 crash (-31%).

### A081 · RSI2 on Nifty FMCG → FAIL (t 0.47)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -10%** (2013-06-17 → 2013-08-21, 0.2 years): whipsaw: 33 switches/yr vs 15 normally, in a sideways market (asset -7%); false signals and costs piled up. Biggest losses during: Taper tantrum (Fed hints at slower bond buying) (-9%).
- **Worst 12 months vs buy-and-hold (-44%)** (2012-07-17 → 2013-07-24): missed the rally: the asset rose +55% but the strategy was in cash 82% of the time (late re-entry after a sell signal). Fell furthest behind during: Taper tantrum (Fed hints at slower bond buying) (-14%).

### A082 · TREND50 on US real estate (VNQ) → FAIL (t -1.94)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -73%** (2007-02-07 → 2009-04-08, 2.2 years): market crash: the asset fell -65%; the strategy lost -73%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Global financial crisis (-69%), Lehman Brothers collapse (-25%).
- **Worst 12 months vs buy-and-hold (-108%)** (2009-03-09 → 2010-03-08): partly in cash during a rise: asset +135%, strategy +27%.

### A083 · GOLDEN on Emerging markets (EEM) → FAIL (t -0.59)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -51%** (2011-04-26 → 2016-05-19, 5.1 years): market crash: the asset fell -29%; the strategy lost -51%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: US credit downgrade and euro debt crisis (-18%), Oil price collapse (-12%), Taper tantrum (Fed hints at slower bond buying) (-9%).
- **Worst 12 months vs buy-and-hold (-100%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +128%, strategy +27%. Fell furthest behind during: Lehman Brothers collapse (-26%), Global financial crisis (-15%).

### A084 · RSI2 on Developed ex-US (EFA) → FAIL (t 1.47)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -14%** (2015-07-10 → 2020-02-28, 4.6 years): slow grind down: asset +14%, strategy -11%. Biggest losses during: COVID-19 crash (-10%).
- **Worst 12 months vs buy-and-hold (-68%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +78% but the strategy was in cash 88% of the time (late re-entry after a sell signal).

### A085 · TREND200 on Developed ex-US (EFA) → FAIL (t 0.21)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -28%** (2018-01-26 → 2020-10-30, 2.8 years): slow grind down: asset -11%, strategy -27%. Biggest losses during: COVID-19 crash (-5%).
- **Worst 12 months vs buy-and-hold (-61%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +78%, strategy +17%.

### A086 · TREND200 on US 7-10y Treasuries (IEF) → FAIL (t -0.27)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -14%** (2020-08-04 → 2024-05-30, 3.8 years): slow grind down: asset -19%, strategy -13%.
- **Worst 12 months vs buy-and-hold (-12%)** (2009-06-11 → 2010-06-10): whipsaw: 25 switches/yr; asset +10%, strategy -3%.

### A087 · TREND200 on US real estate (VNQ) → FAIL (t -0.96)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -51%** (2007-02-07 → 2009-07-21, 2.5 years): market crash: the asset fell -57%; the strategy lost -50%, so it protected a little. Biggest losses during: Global financial crisis (-42%), Lehman Brothers collapse (-25%).
- **Worst 12 months vs buy-and-hold (-86%)** (2009-03-09 → 2010-03-08): partly in cash during a rise: asset +135%, strategy +49%.

### A088 · RSI2 on Hong Kong (EWH) → FAIL (t -0.02)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -36%** (2009-08-20 → 2020-01-31, 10.4 years): slow grind down: asset +112%, strategy -36%. Biggest losses during: Euro debt crisis (Greece) and US flash crash (-6%).
- **Worst 12 months vs buy-and-hold (-110%)** (1998-09-01 → 1999-08-31): missed the rally: the asset rose +119% but the strategy was in cash 86% of the time (late re-entry after a sell signal). Fell furthest behind during: Russia default and LTCM collapse (-61%).

### A089 · TREND50 on Hong Kong (EWH) → FAIL (t -0.65)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -47%** (1999-07-06 → 2003-05-08, 3.8 years): market crash: the asset fell -40%; the strategy lost -47%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-20%).
- **Worst 12 months vs buy-and-hold (-106%)** (1998-09-01 → 1999-08-31): partly in cash during a rise: asset +119%, strategy +13%. Fell furthest behind during: Russia default and LTCM collapse (-61%).

### A090 · TSMOM on Nifty Bank → FAIL (t -1.50)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -32%** (2019-06-03 → 2022-05-13, 2.9 years): slow grind down: asset +6%, strategy -32%. Biggest losses during: Fed rate hikes and inflation shock (-14%), COVID-19 crash (-14%).
- **Worst 12 months vs buy-and-hold (-153%)** (2009-03-12 → 2010-03-25): partly in cash during a rise: asset +179%, strategy +26%.

### B045 · FASTBACK on S&P 500 (SPY) → FAIL (t -0.42)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -39%** (2007-07-19 → 2009-03-31, 1.7 years): market crash: the asset fell -46%; the strategy lost -39%, so it protected a little. Biggest losses during: Global financial crisis (-33%).
- **Worst 12 months vs buy-and-hold (-40%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +78%, strategy +37%. Fell furthest behind during: COVID-19 crash (-30%).

### B046 · SAFE200 on Commodities (DBC) → FAIL (t 1.46)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -43%** (2022-06-09 → 2025-05-21, 2.9 years): market crash: the asset fell -22%; the strategy lost -43%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-24%), Russia invades Ukraine; commodity spike (-13%), US tariff shock (-7%).
- **Worst 12 months vs buy-and-hold (-50%)** (2009-03-03 → 2010-03-02): partly in cash during a rise: asset +30%, strategy -20%. Fell furthest behind during: Global financial crisis (-5%).

### B047 · FASTBACK on Taiwan (EWT) → FAIL (t 0.32)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -51%** (2002-04-17 → 2003-05-19, 1.1 years): market crash: the asset fell -37%; the strategy lost -49%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-31%).
- **Worst 12 months vs buy-and-hold (-85%)** (2008-11-21 → 2009-11-20): whipsaw: 15 switches/yr; asset +104%, strategy +19%. Fell furthest behind during: Global financial crisis (-44%), Lehman Brothers collapse (-18%).

### B048 · VOLFILT on Developed ex-US (EFA) → FAIL (t 0.14)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -26%** (2014-01-21 → 2016-11-25, 2.8 years): slow grind down: asset -8%, strategy -26%. Biggest losses during: China stock crash and yuan devaluation (-6%), Brexit vote (-6%).
- **Worst 12 months vs buy-and-hold (-61%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +78%, strategy +17%.

### B049 · VOLFILT on US real estate (VNQ) → FAIL (t -0.04)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -31%** (2007-02-07 → 2009-07-21, 2.5 years): market crash: the asset fell -57%; the strategy lost -29%, so it cushioned the fall. Biggest losses during: Global financial crisis (-19%), Lehman Brothers collapse (-11%).
- **Worst 12 months vs buy-and-hold (-86%)** (2009-03-09 → 2010-03-08): partly in cash during a rise: asset +135%, strategy +49%.

### B050 · FASTBACK on Nifty 50 → FAIL (t 0.07)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -27%** (2008-08-11 → 2009-02-17, 0.5 years): market crash: the asset fell -39%; the strategy lost -26%, so it protected a little. Biggest losses during: Global financial crisis (-26%).
- **Worst 12 months vs buy-and-hold (-53%)** (2008-10-29 → 2009-11-17): partly in cash during a rise: asset +101%, strategy +48%. Fell furthest behind during: Global financial crisis (-20%), Lehman Brothers collapse (-9%).

### B051 · VOLFILT on India MSCI (INDA) → FAIL (t -0.59)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -32%** (2014-11-21 → 2017-01-26, 2.2 years): slow grind down: asset -9%, strategy -30%. Biggest losses during: Oil price collapse (-22%), India demonetisation (-8%), China stock crash and yuan devaluation (-6%).
- **Worst 12 months vs buy-and-hold (-71%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +107%, strategy +36%. Fell furthest behind during: COVID-19 crash (-32%).

### B052 · FASTBACK on Mexico (EWW) → FAIL (t -0.66)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -59%** (1997-10-16 → 2003-03-31, 5.5 years): market crash: the asset fell -23%; the strategy lost -58%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-45%), Asian financial crisis (-41%).
- **Worst 12 months vs buy-and-hold (-72%)** (1999-01-14 → 2000-01-12): partly in cash during a rise: asset +118%, strategy +46%.

### B053 · VOLFILT on Emerging markets (EEM) → FAIL (t -0.23)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -46%** (2010-04-14 → 2016-12-30, 6.7 years): slow grind down: asset -7%, strategy -46%. Biggest losses during: Oil price collapse (-14%), Euro debt crisis (Greece) and US flash crash (-11%), US credit downgrade and euro debt crisis (-8%).
- **Worst 12 months vs buy-and-hold (-83%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +128%, strategy +44%. Fell furthest behind during: Lehman Brothers collapse (-26%), Global financial crisis (-15%).

### B054 · SAFE200 on South Korea (EWY) → FAIL (t 0.81)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -40%** (2021-01-08 → 2025-01-13, 4.0 years): market crash: the asset fell -37%; the strategy lost -37%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-17%), Yen carry-trade unwind (-11%).
- **Worst 12 months vs buy-and-hold (-109%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +146%, strategy +37%. Fell furthest behind during: Lehman Brothers collapse (-25%), Global financial crisis (-14%).

### B055 · SAFE200 on China large caps (FXI) → FAIL (t -0.01)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -57%** (2018-01-26 → 2023-10-19, 5.7 years): market crash: the asset fell -45%; the strategy lost -56%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: China tech crackdown (-35%), Fed rate hikes and inflation shock (-17%).
- **Worst 12 months vs buy-and-hold (-94%)** (2008-10-28 → 2009-10-27): partly in cash during a rise: asset +129%, strategy +36%. Fell furthest behind during: Lehman Brothers collapse (-31%), Global financial crisis (-15%).

### B056 · VOLFILT on Nifty Realty → FAIL (t -0.03)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -39%** (2014-07-02 → 2017-02-16, 2.6 years): market crash: the asset fell -30%; the strategy lost -39%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: India demonetisation (-11%).
- **Worst 12 months vs buy-and-hold (-110%)** (2023-03-29 → 2024-04-12): partly in cash during a rise: asset +156%, strategy +46%.

### B057 · FASTBACK on Agriculture (DBA) → FAIL (t 1.39)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -47%** (2008-02-26 → 2020-07-23, 12.4 years): market crash: the asset fell -66%; the strategy lost -46%, so it protected a little. Biggest losses during: Global financial crisis (-23%), Oil price collapse (-17%), Euro debt crisis (Greece) and US flash crash (-7%).
- **Worst 12 months vs buy-and-hold (-33%)** (2008-12-08 → 2009-12-07): whipsaw: 25 switches/yr; asset +21%, strategy -11%. Fell furthest behind during: Global financial crisis (-12%).

### B058 · VOLFILT on Mexico (EWW) → FAIL (t -0.40)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -46%** (2013-04-11 → 2019-12-09, 6.7 years): market crash: the asset fell -35%; the strategy lost -46%, so it lost MORE than just holding: it sold late and bought back late.
- **Worst 12 months vs buy-and-hold (-100%)** (1999-01-15 → 2000-01-13): whipsaw: 20 switches/yr; asset +122%, strategy +22%.

### B059 · VOLFILT on Japan (EWJ) → FAIL (t -0.23)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -52%** (2004-04-12 → 2016-07-25, 12.3 years): slow grind down: asset +26%, strategy -51%. Biggest losses during: China stock crash and yuan devaluation (-16%), Euro debt crisis (Greece) and US flash crash (-7%), Global financial crisis (-6%), US credit downgrade and euro debt crisis (-5%).
- **Worst 12 months vs buy-and-hold (-53%)** (1998-10-02 → 1999-10-01): partly in cash during a rise: asset +86%, strategy +33%. Fell furthest behind during: Russia default and LTCM collapse (-23%).

### B060 · VOLFILT on US 20y+ Treasuries (TLT) → FAIL (t -2.19)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -44%** (2020-08-04 → 2026-07-01, 5.9 years): market crash: the asset fell -39%; the strategy lost -44%, so it lost MORE than just holding: it sold late and bought back late.
- **Worst 12 months vs buy-and-hold (-45%)** (2007-12-27 → 2008-12-24): missed the rally: the asset rose +40% but the strategy was in cash 61% of the time (late re-entry after a sell signal). Fell furthest behind during: Global financial crisis (-45%), Lehman Brothers collapse (-15%).

### B061 · VOLFILT on Hong Kong (EWH) → FAIL (t 0.60)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -33%** (1999-12-27 → 2002-06-20, 2.5 years): market crash: the asset fell -34%; the strategy lost -31%, so it protected a little. Biggest losses during: Dot-com crash (-32%).
- **Worst 12 months vs buy-and-hold (-89%)** (1998-09-01 → 1999-08-31): partly in cash during a rise: asset +119%, strategy +30%. Fell furthest behind during: Russia default and LTCM collapse (-61%).

### B062 · VOLFILT on Oil (USO) → FAIL (t -0.21)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -75%** (2008-05-21 → 2020-12-11, 12.6 years): market crash: the asset fell -96%; the strategy lost -74%, so it protected a little. Biggest losses during: Fed tightening and US-China trade war sell-off (-12%), Global financial crisis (-11%), Oil price collapse (-9%), US credit downgrade and euro debt crisis (-5%).
- **Worst 12 months vs buy-and-hold (-127%)** (2020-04-29 → 2021-04-28): missed the rally: the asset rose +155% but the strategy was in cash 65% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-12%).

### B063 · FASTBACK on Oil (USO) → FAIL (t 0.92)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -67%** (2022-06-08 → 2025-12-09, 3.5 years): market crash: the asset fell -22%; the strategy lost -66%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-29%), Russia invades Ukraine; commodity spike (-11%), US tariff shock (-6%), Yen carry-trade unwind (-6%).
- **Worst 12 months vs buy-and-hold (-111%)** (2020-04-29 → 2021-04-28): partly in cash during a rise: asset +155%, strategy +44%. Fell furthest behind during: COVID-19 crash (-12%).

### B064 · VOLFILT on Germany (EWG) → FAIL (t 0.07)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -36%** (1998-07-20 → 2003-04-25, 4.8 years): market crash: the asset fell -52%; the strategy lost -36%, so it protected a little. Biggest losses during: Dot-com crash (-25%), Russia default and LTCM collapse (-6%).
- **Worst 12 months vs buy-and-hold (-71%)** (2020-03-19 → 2021-03-18): partly in cash during a rise: asset +90%, strategy +19%. Fell furthest behind during: COVID-19 crash (-31%).

### B065 · VOLFILT on Nifty Metal → FAIL (t 0.95)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -30%** (2021-10-18 → 2023-02-10, 1.3 years): slow grind down: asset -4%, strategy -28%. Biggest losses during: Fed rate hikes and inflation shock (-19%), Adani-Hindenburg report (-16%).
- **Worst 12 months vs buy-and-hold (-130%)** (2020-04-29 → 2021-05-10): partly in cash during a rise: asset +231%, strategy +102%. Fell furthest behind during: COVID-19 crash (-12%).

### B066 · VOLFILT on Canada (EWC) → FAIL (t 0.26)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -34%** (2000-09-05 → 2003-03-13, 2.5 years): market crash: the asset fell -42%; the strategy lost -34%, so it protected a little. Biggest losses during: Dot-com crash (-27%).
- **Worst 12 months vs buy-and-hold (-70%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +96%, strategy +26%. Fell furthest behind during: COVID-19 crash (-38%).

### B067 · FASTBACK on Nasdaq-100 (QQQ) → FAIL (t 0.82)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -52%** (2000-03-27 → 2001-10-31, 1.6 years): market crash: the asset fell -71%; the strategy lost -51%, so it protected a little. Biggest losses during: Dot-com crash (-51%).
- **Worst 12 months vs buy-and-hold (-39%)** (2002-10-10 → 2003-10-09): partly in cash during a rise: asset +73%, strategy +34%.

### B068 · FASTBACK on UK (EWU) → FAIL (t -0.73)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -66%** (1998-04-14 → 2003-04-01, 5.0 years): market crash: the asset fell -36%; the strategy lost -65%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-48%), Russia default and LTCM collapse (-16%).
- **Worst 12 months vs buy-and-hold (-44%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +61%, strategy +17%. Fell furthest behind during: COVID-19 crash (-31%).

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
| A066 | RSI2 on Nifty IT | FAIL | 0.26 | -21% (2021) | grind | -198% (2010) | missed rally |
| A067 | GOLDEN on Nifty Auto | FAIL | -0.44 | -33% (2020) | volatile | -90% (2021) | partly in cash |
| A068 | TREND50 on Nasdaq-100 (QQQ) | FAIL | 0.31 | -40% (2000) | crash | -67% (2021) | partly in cash |
| A069 | RSI2 on Oil (USO) | FAIL | 0.76 | -31% (2008) | crash | -149% (2021) | missed rally |
| A070 | TSMOM on Nifty Realty | FAIL | -0.49 | -49% (2018) | grind | -105% (2021) | missed rally |
| A071 | GOLDEN on Australia (EWA) | FAIL | -1.58 | -54% (1997) | grind | -86% (2009) | missed rally |
| A072 | TREND50 on Nifty Metal | FAIL | 1.66 | -30% (2021) | whipsaw | -89% (2021) | partly in cash |
| A073 | TREND50 on Nifty Realty | FAIL | 3.27 | -34% (2014) | crash | -48% (2017) | partly in cash |
| A074 | TREND50 on Nifty IT | FAIL | 2.10 | -22% (2015) | grind | -64% (2021) | partly in cash |
| A075 | RSI2 on US real estate (VNQ) | FAIL | 0.45 | -23% (2011) | grind | -121% (2010) | missed rally |
| A076 | RSI2 on US corporate bonds (LQD) | FAIL | -0.35 | -18% (2020) | volatile | -39% (2009) | missed rally |
| A078 | TREND50 on Germany (EWG) | FAIL | 0.15 | -33% (2009) | volatile | -65% (2010) | partly in cash |
| A079 | TREND50 on Nifty FMCG | FAIL | 0.16 | -28% (2018) | volatile | -35% (2021) | partly in cash |
| A080 | TSMOM on Germany (EWG) | FAIL | 0.30 | -36% (2007) | crash | -80% (2021) | whipsaw |
| A081 | RSI2 on Nifty FMCG | FAIL | 0.47 | -10% (2013) | whipsaw | -44% (2013) | missed rally |
| A082 | TREND50 on US real estate (VNQ) | FAIL | -1.94 | -73% (2007) | crash | -108% (2010) | partly in cash |
| A083 | GOLDEN on Emerging markets (EEM) | FAIL | -0.59 | -51% (2011) | crash | -100% (2009) | partly in cash |
| A084 | RSI2 on Developed ex-US (EFA) | FAIL | 1.47 | -14% (2015) | grind | -68% (2010) | missed rally |
| A085 | TREND200 on Developed ex-US (EFA) | FAIL | 0.21 | -28% (2018) | grind | -61% (2010) | partly in cash |
| A086 | TREND200 on US 7-10y Treasuries (IEF) | FAIL | -0.27 | -14% (2020) | grind | -12% (2010) | whipsaw |
| A087 | TREND200 on US real estate (VNQ) | FAIL | -0.96 | -51% (2007) | crash | -86% (2010) | partly in cash |
| A088 | RSI2 on Hong Kong (EWH) | FAIL | -0.02 | -36% (2009) | grind | -110% (1999) | missed rally |
| A089 | TREND50 on Hong Kong (EWH) | FAIL | -0.65 | -47% (1999) | crash | -106% (1999) | partly in cash |
| A090 | TSMOM on Nifty Bank | FAIL | -1.50 | -32% (2019) | grind | -153% (2010) | partly in cash |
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
| B045 | FASTBACK on S&P 500 (SPY) | FAIL | -0.42 | -39% (2007) | crash | -40% (2021) | partly in cash |
| B046 | SAFE200 on Commodities (DBC) | FAIL | 1.46 | -43% (2022) | crash | -50% (2010) | partly in cash |
| B047 | FASTBACK on Taiwan (EWT) | FAIL | 0.32 | -51% (2002) | crash | -85% (2009) | whipsaw |
| B048 | VOLFILT on Developed ex-US (EFA) | FAIL | 0.14 | -26% (2014) | grind | -61% (2010) | partly in cash |
| B049 | VOLFILT on US real estate (VNQ) | FAIL | -0.04 | -31% (2007) | crash | -86% (2010) | partly in cash |
| B050 | FASTBACK on Nifty 50 | FAIL | 0.07 | -27% (2008) | crash | -53% (2009) | partly in cash |
| B051 | VOLFILT on India MSCI (INDA) | FAIL | -0.59 | -32% (2014) | grind | -71% (2021) | partly in cash |
| B052 | FASTBACK on Mexico (EWW) | FAIL | -0.66 | -59% (1997) | crash | -72% (2000) | partly in cash |
| B053 | VOLFILT on Emerging markets (EEM) | FAIL | -0.23 | -46% (2010) | grind | -83% (2009) | partly in cash |
| B054 | SAFE200 on South Korea (EWY) | FAIL | 0.81 | -40% (2021) | crash | -109% (2009) | partly in cash |
| B055 | SAFE200 on China large caps (FXI) | FAIL | -0.01 | -57% (2018) | crash | -94% (2009) | partly in cash |
| B056 | VOLFILT on Nifty Realty | FAIL | -0.03 | -39% (2014) | crash | -110% (2024) | partly in cash |
| B057 | FASTBACK on Agriculture (DBA) | FAIL | 1.39 | -47% (2008) | crash | -33% (2009) | whipsaw |
| B058 | VOLFILT on Mexico (EWW) | FAIL | -0.40 | -46% (2013) | crash | -100% (2000) | whipsaw |
| B059 | VOLFILT on Japan (EWJ) | FAIL | -0.23 | -52% (2004) | grind | -53% (1999) | partly in cash |
| B060 | VOLFILT on US 20y+ Treasuries (TLT) | FAIL | -2.19 | -44% (2020) | crash | -45% (2008) | missed rally |
| B061 | VOLFILT on Hong Kong (EWH) | FAIL | 0.60 | -33% (1999) | crash | -89% (1999) | partly in cash |
| B062 | VOLFILT on Oil (USO) | FAIL | -0.21 | -75% (2008) | crash | -127% (2021) | missed rally |
| B063 | FASTBACK on Oil (USO) | FAIL | 0.92 | -67% (2022) | crash | -111% (2021) | partly in cash |
| B064 | VOLFILT on Germany (EWG) | FAIL | 0.07 | -36% (1998) | crash | -71% (2021) | partly in cash |
| B065 | VOLFILT on Nifty Metal | FAIL | 0.95 | -30% (2021) | grind | -130% (2021) | partly in cash |
| B066 | VOLFILT on Canada (EWC) | FAIL | 0.26 | -34% (2000) | crash | -70% (2021) | partly in cash |
| B067 | FASTBACK on Nasdaq-100 (QQQ) | FAIL | 0.82 | -52% (2000) | crash | -39% (2003) | partly in cash |
| B068 | FASTBACK on UK (EWU) | FAIL | -0.73 | -66% (1998) | crash | -44% (2021) | partly in cash |
