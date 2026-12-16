# Why report (auto-generated 2026-12-16; 316 automated tests, 1 passed)

Descriptive only: this never changes a verdict or a rule. An event listed next to a drawdown was *happening at the time*; that is a hypothesis about the cause, not proof. Any idea from here must be tested as a new, pre-registered queue (`docs/rounds/auto-research.md`). Events come from the fixed list in `research/events.csv`.

## Patterns so far

- Strongest template so far: RSI2 (median t 0.97; the bars are 3.68 for queue 1, 3.78 for queue 2 and 3.84 for queue 3).
- Asset class where timing works best: crypto (median t 1.42); worst: reit (median t -0.81).
- Most common reason to fail: timing edge (t-stat) (315 of 316 tests).
- 211 of 316 strategies cut the drawdown enough but had no real timing edge: they protect in crashes and give the gain back by missing rallies.
- Typical way strategies fall behind buy-and-hold: partly in cash (212 of 316).
- Event that hurt the most strategies: US credit downgrade and euro debt crisis (58 tests lost over 5% during it).
- In 89 of 316 tests the strategy's worst crash was deeper than just holding the asset.

### Pass rate and median timing t by template and asset class

| Template | bond | commodity | crypto | india | intl | reit | us |
|---|---|---|---|---|---|---|---|
| FASTBACK | 0/4 · t 0.1 | 0/5 · t 1.4 | 0/1 · t 2.0 | 0/9 · t 0.2 | 0/14 · t -0.1 | 0/1 · t -1.6 | 0/4 · t -0.3 |
| GOLDEN | 0/4 · t -0.2 | 0/4 · t 0.9 | 0/1 · t 1.4 | 0/9 · t -0.4 | 0/14 · t -0.3 | 0/1 · t -0.8 | 0/3 · t 0.6 |
| RSI2 | 0/4 · t 1.1 | 0/5 · t 0.7 | 0/1 · t 1.1 | 0/12 · t -0.0 | 1/23 · t 1.5 | 0/1 · t 0.5 | 0/5 · t 1.5 |
| SAFE200 | – | 0/5 · t 1.1 | 0/1 · t 1.4 | – | 0/14 · t -0.0 | 0/1 · t -0.8 | 0/4 · t -0.4 |
| TREND100 | – | – | – | 0/9 · t 0.9 | – | – | – |
| TREND200 | 0/4 · t -0.1 | 0/4 · t 1.1 | 0/1 · t 2.0 | 0/7 · t -0.1 | 0/14 · t -0.4 | 0/1 · t -1.0 | 0/3 · t -0.7 |
| TREND50 | 0/4 · t 0.4 | 0/5 · t 1.1 | – | 0/15 · t 1.3 | 0/21 · t -0.3 | 0/1 · t -1.9 | 0/9 · t -1.5 |
| TSMOM | 0/2 · t 0.7 | 0/4 · t 0.3 | 0/1 · t 2.3 | 0/7 · t 0.5 | 0/11 · t -0.3 | 0/1 · t -0.7 | 0/4 · t 0.0 |
| VOLFILT | 0/4 · t -0.4 | 0/5 · t 0.3 | 0/1 · t 0.6 | 0/9 · t -0.0 | 0/14 · t -0.2 | 0/1 · t -0.0 | 0/4 · t -0.5 |

### Why tests failed (a test can fail several criteria)

| Criterion | Failed |
|---|---|
| timing edge (t-stat) | 315 |
| 2022+ hold-out Sharpe | 221 |
| full-period Sharpe | 189 |
| drawdown cut | 104 |

### What the worst drawdowns looked like

| Kind | Tests |
|---|---|
| crash | 181 |
| grind | 83 |
| whipsaw | 29 |
| volatile | 23 |

### Events during which strategies lost the most (over 5%, inside their worst drawdown)

| Event | Tests |
|---|---|
| US credit downgrade and euro debt crisis | 58 |
| Global financial crisis | 58 |
| COVID-19 crash | 51 |
| Dot-com crash | 45 |
| China stock crash and yuan devaluation | 43 |
| Oil price collapse | 40 |
| Euro debt crisis (Greece) and US flash crash | 35 |
| Fed rate hikes and inflation shock | 34 |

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
- **Worst drawdown -37%** (2009-08-20 → 2020-01-31, 10.4 years): slow grind down: asset +112%, strategy -36%. Biggest losses during: Euro debt crisis (Greece) and US flash crash (-6%).
- **Worst 12 months vs buy-and-hold (-106%)** (1998-09-01 → 1999-08-31): missed the rally: the asset rose +119% but the strategy was in cash 87% of the time (late re-entry after a sell signal). Fell furthest behind during: Russia default and LTCM collapse (-61%).

### A089 · TREND50 on Hong Kong (EWH) → FAIL (t -0.65)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -47%** (1999-07-06 → 2003-05-08, 3.8 years): market crash: the asset fell -40%; the strategy lost -47%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-20%).
- **Worst 12 months vs buy-and-hold (-106%)** (1998-09-01 → 1999-08-31): partly in cash during a rise: asset +119%, strategy +13%. Fell furthest behind during: Russia default and LTCM collapse (-61%).

### A090 · TSMOM on Nifty Bank → FAIL (t -1.50)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -32%** (2019-06-03 → 2022-05-13, 2.9 years): slow grind down: asset +6%, strategy -32%. Biggest losses during: Fed rate hikes and inflation shock (-14%), COVID-19 crash (-14%).
- **Worst 12 months vs buy-and-hold (-153%)** (2009-03-12 → 2010-03-25): partly in cash during a rise: asset +179%, strategy +26%.

### A091 · RSI2 on Canada (EWC) → FAIL (t 1.74)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -29%** (2007-07-24 → 2011-08-08, 4.0 years): high volatility (33% vs 22% normally); asset -9%. Biggest losses during: US credit downgrade and euro debt crisis (-13%), Euro debt crisis (Greece) and US flash crash (-11%), Global financial crisis (-6%).
- **Worst 12 months vs buy-and-hold (-102%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +101% but the strategy was in cash 87% of the time (late re-entry after a sell signal).

### A092 · GOLDEN on Agriculture (DBA) → FAIL (t 1.08)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -45%** (2008-02-26 → 2020-10-29, 12.7 years): market crash: the asset fell -64%; the strategy lost -44%, so it protected a little. Biggest losses during: Global financial crisis (-22%), COVID-19 crash (-15%).
- **Worst 12 months vs buy-and-hold (-28%)** (2008-12-08 → 2009-12-07): missed the rally: the asset rose +21% but the strategy was in cash 56% of the time (late re-entry after a sell signal). Fell furthest behind during: Global financial crisis (-8%).

### A093 · RSI2 on US 7-10y Treasuries (IEF) → FAIL (t 1.23)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -4%** (2003-07-10 → 2004-04-15, 0.8 years): slow grind down: asset +2%, strategy -4%.
- **Worst 12 months vs buy-and-hold (-17%)** (2019-04-23 → 2020-04-21): missed the rally: the asset rose +19% but the strategy was in cash 92% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-8%).

### A094 · GOLDEN on Developed ex-US (EFA) → FAIL (t -0.32)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -35%** (2010-04-14 → 2012-06-01, 2.1 years): slow grind down: asset -14%, strategy -34%. Biggest losses during: US credit downgrade and euro debt crisis (-17%), Euro debt crisis (Greece) and US flash crash (-16%).
- **Worst 12 months vs buy-and-hold (-62%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +78%, strategy +16%.

### A095 · TREND50 on Agriculture (DBA) → FAIL (t 1.25)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -32%** (2008-02-26 → 2020-07-23, 12.4 years): market crash: the asset fell -66%; the strategy lost -31%, so it cushioned the fall. Biggest losses during: Global financial crisis (-14%), Oil price collapse (-12%), Euro debt crisis (Greece) and US flash crash (-7%).
- **Worst 12 months vs buy-and-hold (-35%)** (2008-12-08 → 2009-12-07): partly in cash during a rise: asset +21%, strategy -13%. Fell furthest behind during: Global financial crisis (-12%).

### A096 · TREND50 on S&P 500 (SPY) → FAIL (t -1.53)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -40%** (1999-07-16 → 2009-03-31, 9.7 years): market crash: the asset fell -34%; the strategy lost -39%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Global financial crisis (-32%), Dot-com crash (-25%).
- **Worst 12 months vs buy-and-hold (-54%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +78%, strategy +23%. Fell furthest behind during: COVID-19 crash (-30%).

### A097 · TSMOM on Canada (EWC) → FAIL (t -0.28)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -42%** (2011-04-08 → 2020-10-02, 9.5 years): whipsaw: 7 switches/yr vs 4 normally, in a sideways market (asset -0%); false signals and costs piled up. Biggest losses during: COVID-19 crash (-22%), US credit downgrade and euro debt crisis (-19%).
- **Worst 12 months vs buy-and-hold (-88%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +101% but the strategy was in cash 57% of the time (late re-entry after a sell signal).

### A098 · TREND50 on South Korea (EWY) → FAIL (t 0.07)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -41%** (2002-04-23 → 2003-04-28, 1.0 years): market crash: the asset fell -30%; the strategy lost -39%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-33%).
- **Worst 12 months vs buy-and-hold (-133%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +146%, strategy +13%. Fell furthest behind during: Global financial crisis (-32%), Lehman Brothers collapse (-26%).

### A099 · TREND50 on Commodities (DBC) → FAIL (t 1.68)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -37%** (2011-04-08 → 2017-07-21, 6.3 years): market crash: the asset fell -54%; the strategy lost -35%, so it protected a little. Biggest losses during: Oil price collapse (-16%), China stock crash and yuan devaluation (-5%).
- **Worst 12 months vs buy-and-hold (-30%)** (2009-03-04 → 2010-03-03): partly in cash during a rise: asset +31%, strategy +1%.

### A100 · TREND200 on Commodities (DBC) → FAIL (t 1.24)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -41%** (2008-07-02 → 2020-10-30, 12.3 years): market crash: the asset fell -71%; the strategy lost -40%, so it cushioned the fall. Biggest losses during: Global financial crisis (-19%), Fed tightening and US-China trade war sell-off (-6%), US credit downgrade and euro debt crisis (-6%).
- **Worst 12 months vs buy-and-hold (-45%)** (2020-04-28 → 2021-04-27): partly in cash during a rise: asset +71%, strategy +26%.

### A101 · TREND50 on Oil (USO) → FAIL (t 1.13)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -62%** (2009-06-11 → 2020-06-12, 11.0 years): market crash: the asset fell -92%; the strategy lost -61%, so it protected a little. Biggest losses during: Oil price collapse (-23%), China stock crash and yuan devaluation (-13%), Fed tightening and US-China trade war sell-off (-8%).
- **Worst 12 months vs buy-and-hold (-121%)** (2020-04-29 → 2021-04-28): partly in cash during a rise: asset +155%, strategy +34%. Fell furthest behind during: COVID-19 crash (-12%).

### A102 · TSMOM on Dow 30 (DIA) → FAIL (t -0.70)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -31%** (2000-01-14 → 2003-08-05, 3.6 years): slow grind down: asset -17%, strategy -30%. Biggest losses during: Dot-com crash (-19%).
- **Worst 12 months vs buy-and-hold (-60%)** (2020-03-24 → 2021-03-23): whipsaw: 11 switches/yr; asset +78%, strategy +18%. Fell furthest behind during: COVID-19 crash (-31%).

### A103 · RSI2 on Agriculture (DBA) → FAIL (t 0.66)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -13%** (2008-04-22 → 2011-09-23, 3.4 years): high volatility (26% vs 16% normally); asset -18%. Biggest losses during: US credit downgrade and euro debt crisis (-9%).
- **Worst 12 months vs buy-and-hold (-41%)** (2010-03-29 → 2011-03-25): missed the rally: the asset rose +42% but the strategy was in cash 95% of the time (late re-entry after a sell signal).

### A104 · GOLDEN on UK (EWU) → FAIL (t -0.24)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -47%** (2010-04-15 → 2020-03-16, 9.9 years): whipsaw: 2 switches/yr vs 1 normally, in a sideways market (asset -7%); false signals and costs piled up. Biggest losses during: COVID-19 crash (-36%), Euro debt crisis (Greece) and US flash crash (-18%), US credit downgrade and euro debt crisis (-16%), China stock crash and yuan devaluation (-10%), Brexit vote (-7%).
- **Worst 12 months vs buy-and-hold (-59%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +80%, strategy +21%.

### A105 · TREND50 on Nifty Bank → FAIL (t 0.93)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -47%** (2008-01-14 → 2009-03-31, 1.2 years): market crash: the asset fell -61%; the strategy lost -46%, so it protected a little. Biggest losses during: Global financial crisis (-45%), Lehman Brothers collapse (-8%).
- **Worst 12 months vs buy-and-hold (-94%)** (2009-03-12 → 2010-03-25): partly in cash during a rise: asset +179%, strategy +85%.

### A106 · RSI2 on UK (EWU) → PASS (t 3.84)

- **Failed on:** nothing (passed)
- **Worst drawdown -12%** (2010-04-29 → 2010-05-07, 0.0 years): high volatility (31% vs 22% normally); asset -11%. Biggest losses during: Euro debt crisis (Greece) and US flash crash (-11%).
- **Worst 12 months vs buy-and-hold (-66%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +80% but the strategy was in cash 88% of the time (late re-entry after a sell signal).

### A107 · RSI2 on South Korea (EWY) → FAIL (t 1.73)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -21%** (2011-07-13 → 2013-03-21, 1.7 years): slow grind down: asset -10%, strategy -20%. Biggest losses during: US credit downgrade and euro debt crisis (-12%).
- **Worst 12 months vs buy-and-hold (-238%)** (2025-06-02 → 2026-06-02): missed the rally: the asset rose +262% but the strategy was in cash 92% of the time (late re-entry after a sell signal).

### A108 · TREND200 on Canada (EWC) → FAIL (t -0.40)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -37%** (2000-09-05 → 2003-03-13, 2.5 years): market crash: the asset fell -42%; the strategy lost -37%, so it protected a little. Biggest losses during: Dot-com crash (-31%).
- **Worst 12 months vs buy-and-hold (-70%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +96%, strategy +26%. Fell furthest behind during: COVID-19 crash (-38%).

### A109 · TSMOM on Nifty Auto → FAIL (t 0.49)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -34%** (2024-09-27 → 2026-03-30, 1.5 years): slow grind down: asset -14%, strategy -33%.
- **Worst 12 months vs buy-and-hold (-91%)** (2020-04-07 → 2021-04-16): partly in cash during a rise: asset +117%, strategy +26%. Fell furthest behind during: COVID-19 crash (-30%).

### A110 · RSI2 on Nifty Realty → FAIL (t -1.07)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -46%** (2020-02-13 → 2020-03-24, 0.1 years): market crash: the asset fell -46%; the strategy lost -46%, so it protected a little. Biggest losses during: COVID-19 crash (-44%).
- **Worst 12 months vs buy-and-hold (-152%)** (2023-03-29 → 2024-04-12): missed the rally: the asset rose +156% but the strategy was in cash 87% of the time (late re-entry after a sell signal).

### A111 · TSMOM on Brazil (EWZ) → FAIL (t -0.32)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -72%** (2008-05-20 → 2024-11-01, 16.5 years): market crash: the asset fell -46%; the strategy lost -72%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Global financial crisis (-47%), Fed tightening and US-China trade war sell-off (-14%), Euro debt crisis (Greece) and US flash crash (-13%), Taper tantrum (Fed hints at slower bond buying) (-12%), Lehman Brothers collapse (-9%), US credit downgrade and euro debt crisis (-9%), COVID-19 crash (-8%).
- **Worst 12 months vs buy-and-hold (-173%)** (2008-11-21 → 2009-11-20): missed the rally: the asset rose +195% but the strategy was in cash 79% of the time (late re-entry after a sell signal). Fell furthest behind during: Lehman Brothers collapse (-31%), Global financial crisis (-28%).

### A112 · RSI2 on Nifty Auto → FAIL (t -0.83)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -15%** (2026-01-09 → 2026-09-15, 0.7 years): slow grind down: asset -6%, strategy -15%.
- **Worst 12 months vs buy-and-hold (-102%)** (2020-04-07 → 2021-04-16): missed the rally: the asset rose +117% but the strategy was in cash 87% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-30%).

### A113 · TREND50 on Nifty Pharma → FAIL (t 0.30)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -33%** (2015-04-08 → 2018-05-10, 3.1 years): market crash: the asset fell -38%; the strategy lost -33%, so it protected a little.
- **Worst 12 months vs buy-and-hold (-45%)** (2020-03-24 → 2021-03-26): partly in cash during a rise: asset +85%, strategy +39%. Fell furthest behind during: COVID-19 crash (-30%).

### A114 · TREND50 on Canada (EWC) → FAIL (t -0.33)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -33%** (2021-06-15 → 2023-11-08, 2.4 years): whipsaw: 30 switches/yr vs 19 normally, in a sideways market (asset -9%); false signals and costs piled up. Biggest losses during: Fed rate hikes and inflation shock (-18%).
- **Worst 12 months vs buy-and-hold (-69%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +101%, strategy +32%.

### A115 · RSI2 on Nifty Metal → FAIL (t 1.62)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -14%** (2023-01-24 → 2023-02-07, 0.0 years): slow grind down: asset -15%, strategy -14%. Biggest losses during: Adani-Hindenburg report (-14%).
- **Worst 12 months vs buy-and-hold (-210%)** (2020-04-29 → 2021-05-10): missed the rally: the asset rose +231% but the strategy was in cash 92% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-12%).

### A116 · RSI2 on Germany (EWG) → FAIL (t 2.57)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -20%** (2011-07-15 → 2011-08-10, 0.1 years): market crash: the asset fell -21%; the strategy lost -19%, so it protected a little. Biggest losses during: US credit downgrade and euro debt crisis (-19%).
- **Worst 12 months vs buy-and-hold (-88%)** (2003-03-11 → 2004-03-09): missed the rally: the asset rose +93% but the strategy was in cash 91% of the time (late re-entry after a sell signal).

### A117 · TREND200 on Taiwan (EWT) → FAIL (t -0.44)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -37%** (2002-04-17 → 2003-01-27, 0.8 years): market crash: the asset fell -27%; the strategy lost -35%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-31%).
- **Worst 12 months vs buy-and-hold (-88%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +104%, strategy +16%. Fell furthest behind during: Lehman Brothers collapse (-18%), Global financial crisis (-16%).

### A118 · GOLDEN on Germany (EWG) → FAIL (t 0.37)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -54%** (2011-04-29 → 2020-10-30, 9.5 years): slow grind down: asset +14%, strategy -54%. Biggest losses during: COVID-19 crash (-39%), US credit downgrade and euro debt crisis (-27%), China stock crash and yuan devaluation (-10%), Brexit vote (-8%).
- **Worst 12 months vs buy-and-hold (-75%)** (2020-03-19 → 2021-03-18): partly in cash during a rise: asset +90%, strategy +15%. Fell furthest behind during: COVID-19 crash (-31%).

### A119 · GOLDEN on US high yield (HYG) → FAIL (t -0.38)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -23%** (2020-02-20 → 2020-09-25, 0.6 years): whipsaw: 3 switches/yr vs 1 normally, in a sideways market (asset -3%); false signals and costs piled up. Biggest losses during: COVID-19 crash (-22%).
- **Worst 12 months vs buy-and-hold (-34%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +58%, strategy +24%.

### A120 · TSMOM on Nifty 50 → FAIL (t -1.01)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -22%** (2018-08-28 → 2020-09-25, 2.1 years): slow grind down: asset -5%, strategy -22%. Biggest losses during: COVID-19 crash (-13%), IL&FS default (India credit scare) (-12%).
- **Worst 12 months vs buy-and-hold (-78%)** (2009-03-12 → 2010-03-25): partly in cash during a rise: asset +104%, strategy +27%.

### A121 · GOLDEN on South Korea (EWY) → FAIL (t 0.40)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -51%** (2011-05-02 → 2020-03-23, 8.9 years): market crash: the asset fell -35%; the strategy lost -50%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-36%), Oil price collapse (-21%), US credit downgrade and euro debt crisis (-15%).
- **Worst 12 months vs buy-and-hold (-119%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +146%, strategy +26%. Fell furthest behind during: Lehman Brothers collapse (-26%), Global financial crisis (-17%).

### A122 · TSMOM on Japan (EWJ) → FAIL (t 0.40)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -42%** (2010-04-15 → 2016-09-16, 6.4 years): whipsaw: 13 switches/yr vs 5 normally, in a sideways market (asset +25%); false signals and costs piled up. Biggest losses during: China stock crash and yuan devaluation (-25%), US credit downgrade and euro debt crisis (-16%), Euro debt crisis (Greece) and US flash crash (-12%).
- **Worst 12 months vs buy-and-hold (-60%)** (1998-10-02 → 1999-10-01): whipsaw: 9 switches/yr; asset +86%, strategy +27%. Fell furthest behind during: Russia default and LTCM collapse (-23%).

### A123 · TREND200 on South Korea (EWY) → FAIL (t 0.70)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -37%** (2011-05-02 → 2016-05-31, 5.1 years): market crash: the asset fell -23%; the strategy lost -37%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: US credit downgrade and euro debt crisis (-10%), Oil price collapse (-8%).
- **Worst 12 months vs buy-and-hold (-111%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +146%, strategy +35%. Fell furthest behind during: Lehman Brothers collapse (-26%), Global financial crisis (-17%).

### A124 · TREND200 on US 20y+ Treasuries (TLT) → FAIL (t -1.00)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -42%** (2020-08-04 → 2026-07-01, 5.9 years): market crash: the asset fell -39%; the strategy lost -42%, so it lost MORE than just holding: it sold late and bought back late.
- **Worst 12 months vs buy-and-hold (-25%)** (2015-06-29 → 2016-06-27): whipsaw: 25 switches/yr; asset +24%, strategy -1%. Fell furthest behind during: China stock crash and yuan devaluation (-24%).

### A125 · RSI2 on Commodities (DBC) → FAIL (t -0.66)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -29%** (2009-10-29 → 2020-10-29, 11.0 years): market crash: the asset fell -45%; the strategy lost -27%, so it cushioned the fall. Biggest losses during: US credit downgrade and euro debt crisis (-12%).
- **Worst 12 months vs buy-and-hold (-75%)** (2007-07-05 → 2008-07-02): missed the rally: the asset rose +84% but the strategy was in cash 89% of the time (late re-entry after a sell signal). Fell furthest behind during: Global financial crisis (-69%).

### A126 · TSMOM on Commodities (DBC) → FAIL (t 1.15)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -52%** (2008-07-02 → 2017-05-04, 8.8 years): market crash: the asset fell -68%; the strategy lost -51%, so it protected a little. Biggest losses during: Global financial crisis (-41%), Lehman Brothers collapse (-21%), US credit downgrade and euro debt crisis (-12%), Euro debt crisis (Greece) and US flash crash (-11%).
- **Worst 12 months vs buy-and-hold (-53%)** (2020-04-28 → 2021-04-27): missed the rally: the asset rose +71% but the strategy was in cash 75% of the time (late re-entry after a sell signal).

### A127 · RSI2 on Emerging markets (EEM) → FAIL (t 1.59)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -16%** (2004-04-19 → 2006-05-24, 2.1 years): slow grind down: asset +61%, strategy -16%.
- **Worst 12 months vs buy-and-hold (-130%)** (2008-11-21 → 2009-11-20): missed the rally: the asset rose +128% but the strategy was in cash 92% of the time (late re-entry after a sell signal). Fell furthest behind during: Lehman Brothers collapse (-26%), Global financial crisis (-15%).

### A128 · TSMOM on Emerging markets (EEM) → FAIL (t -0.24)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -52%** (2011-04-26 → 2015-03-13, 3.9 years): slow grind down: asset -16%, strategy -52%. Biggest losses during: US credit downgrade and euro debt crisis (-27%), Oil price collapse (-17%), Taper tantrum (Fed hints at slower bond buying) (-17%).
- **Worst 12 months vs buy-and-hold (-114%)** (2008-11-21 → 2009-11-20): missed the rally: the asset rose +128% but the strategy was in cash 78% of the time (late re-entry after a sell signal). Fell furthest behind during: Lehman Brothers collapse (-26%), Global financial crisis (-15%).

### A129 · RSI2 on Gold (GLD) → FAIL (t 1.07)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -14%** (2008-07-31 → 2009-03-04, 0.6 years): high volatility (39% vs 19% normally); asset -1%. Biggest losses during: Global financial crisis (-14%).
- **Worst 12 months vs buy-and-hold (-80%)** (2025-01-28 → 2026-01-28): missed the rally: the asset rose +95% but the strategy was in cash 93% of the time (late re-entry after a sell signal).

### A131 · TSMOM on Mexico (EWW) → FAIL (t -0.26)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -58%** (2011-04-29 → 2020-12-10, 9.6 years): market crash: the asset fell -20%; the strategy lost -58%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-26%), US credit downgrade and euro debt crisis (-19%), Oil price collapse (-10%), Taper tantrum (Fed hints at slower bond buying) (-10%).
- **Worst 12 months vs buy-and-hold (-118%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +137% but the strategy was in cash 57% of the time (late re-entry after a sell signal).

### A132 · RSI2 on China large caps (FXI) → FAIL (t 0.44)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -22%** (2007-11-06 → 2012-05-18, 4.5 years): market crash: the asset fell -44%; the strategy lost -19%, so it cushioned the fall. Biggest losses during: Global financial crisis (-11%).
- **Worst 12 months vs buy-and-hold (-145%)** (2006-10-31 → 2007-10-31): missed the rally: the asset rose +163% but the strategy was in cash 92% of the time (late re-entry after a sell signal). Fell furthest behind during: Global financial crisis (-16%).

### A133 · RSI2 on Taiwan (EWT) → FAIL (t 2.22)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -18%** (2017-09-21 → 2019-08-05, 1.9 years): slow grind down: asset -4%, strategy -18%.
- **Worst 12 months vs buy-and-hold (-115%)** (2009-01-21 → 2010-01-20): missed the rally: the asset rose +106% but the strategy was in cash 89% of the time (late re-entry after a sell signal). Fell furthest behind during: Global financial crisis (-9%).

### A134 · TSMOM on South Korea (EWY) → FAIL (t 0.52)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -44%** (2026-06-18 → 2026-11-20, 0.4 years): market crash: the asset fell -40%; the strategy lost -40%, so it lost MORE than just holding: it sold late and bought back late.
- **Worst 12 months vs buy-and-hold (-135%)** (2008-11-21 → 2009-11-20): missed the rally: the asset rose +146% but the strategy was in cash 77% of the time (late re-entry after a sell signal). Fell furthest behind during: Lehman Brothers collapse (-26%), Global financial crisis (-17%).

### A135 · TSMOM on Gold (GLD) → FAIL (t 0.12)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -37%** (2011-08-22 → 2016-12-15, 5.3 years): market crash: the asset fell -40%; the strategy lost -35%, so it protected a little. Biggest losses during: US credit downgrade and euro debt crisis (-12%), Oil price collapse (-5%).
- **Worst 12 months vs buy-and-hold (-46%)** (2008-11-13 → 2009-11-12): whipsaw: 17 switches/yr; asset +55%, strategy +8%. Fell furthest behind during: Global financial crisis (-32%), Lehman Brothers collapse (-15%).

### A136 · TREND200 on Silver (SLV) → FAIL (t 1.04)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -62%** (2011-04-28 → 2019-07-08, 8.2 years): market crash: the asset fell -70%; the strategy lost -62%, so it protected a little. Biggest losses during: Oil price collapse (-9%).
- **Worst 12 months vs buy-and-hold (-85%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +106%, strategy +20%. Fell furthest behind during: Global financial crisis (-50%), Lehman Brothers collapse (-15%).

### A137 · TSMOM on China large caps (FXI) → FAIL (t -0.43)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -69%** (2007-10-31 → 2024-06-28, 16.7 years): market crash: the asset fell -45%; the strategy lost -68%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Global financial crisis (-47%), China tech crackdown (-29%), China stock crash and yuan devaluation (-23%), Euro debt crisis (Greece) and US flash crash (-11%), Taper tantrum (Fed hints at slower bond buying) (-10%).
- **Worst 12 months vs buy-and-hold (-126%)** (2008-10-28 → 2009-10-27): missed the rally: the asset rose +129% but the strategy was in cash 83% of the time (late re-entry after a sell signal). Fell furthest behind during: Lehman Brothers collapse (-37%), Global financial crisis (-23%).

### A138 · TSMOM on Nifty Metal → FAIL (t 0.79)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -36%** (2014-06-09 → 2015-03-27, 0.8 years): market crash: the asset fell -34%; the strategy lost -35%, so it lost MORE than just holding: it sold late and bought back late.
- **Worst 12 months vs buy-and-hold (-126%)** (2020-04-29 → 2021-05-10): partly in cash during a rise: asset +231%, strategy +105%. Fell furthest behind during: COVID-19 crash (-12%).

### A139 · GOLDEN on Nifty Metal → FAIL (t 0.92)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -46%** (2018-01-15 → 2020-09-24, 2.7 years): market crash: the asset fell -50%; the strategy lost -46%, so it protected a little. Biggest losses during: COVID-19 crash (-30%).
- **Worst 12 months vs buy-and-hold (-113%)** (2020-04-07 → 2021-04-16): partly in cash during a rise: asset +191%, strategy +78%. Fell furthest behind during: COVID-19 crash (-22%).

### A140 · TREND200 on Nifty FMCG → FAIL (t -2.06)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -43%** (2013-07-23 → 2017-01-16, 3.5 years): whipsaw: 24 switches/yr vs 13 normally, in a sideways market (asset +11%); false signals and costs piled up. Biggest losses during: Taper tantrum (Fed hints at slower bond buying) (-17%), China stock crash and yuan devaluation (-14%), India demonetisation (-7%).
- **Worst 12 months vs buy-and-hold (-37%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +48%, strategy +10%. Fell furthest behind during: COVID-19 crash (-23%).

### A141 · GOLDEN on Oil (USO) → FAIL (t 0.43)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -77%** (2008-07-14 → 2021-01-04, 12.5 years): market crash: the asset fell -97%; the strategy lost -77%, so it protected a little. Biggest losses during: Fed tightening and US-China trade war sell-off (-32%), Global financial crisis (-32%), Euro debt crisis (Greece) and US flash crash (-15%), COVID-19 crash (-13%), Oil price collapse (-12%).
- **Worst 12 months vs buy-and-hold (-123%)** (2020-04-29 → 2021-04-28): missed the rally: the asset rose +155% but the strategy was in cash 66% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-12%).

### A142 · TSMOM on Nasdaq-100 (QQQ) → FAIL (t 0.33)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -41%** (2000-03-27 → 2000-11-17, 0.6 years): market crash: the asset fell -38%; the strategy lost -41%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-41%).
- **Worst 12 months vs buy-and-hold (-72%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +83% but the strategy was in cash 53% of the time (late re-entry after a sell signal).

### A143 · GOLDEN on Canada (EWC) → FAIL (t -0.25)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -44%** (2011-04-08 → 2020-10-30, 9.6 years): slow grind down: asset -4%, strategy -44%. Biggest losses during: COVID-19 crash (-38%), US credit downgrade and euro debt crisis (-10%), Fed tightening and US-China trade war sell-off (-8%).
- **Worst 12 months vs buy-and-hold (-78%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +101%, strategy +23%.

### A144 · GOLDEN on Hong Kong (EWH) → FAIL (t 0.21)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -41%** (1997-01-15 → 1997-10-27, 0.8 years): market crash: the asset fell -29%; the strategy lost -39%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Asian financial crisis (-36%).
- **Worst 12 months vs buy-and-hold (-97%)** (1998-09-01 → 1999-08-31): partly in cash during a rise: asset +119%, strategy +22%. Fell furthest behind during: Russia default and LTCM collapse (-61%).

### A145 · TREND200 on Japan (EWJ) → FAIL (t -0.33)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -50%** (2006-05-09 → 2016-07-25, 10.2 years): slow grind down: asset -12%, strategy -50%. Biggest losses during: China stock crash and yuan devaluation (-12%), Global financial crisis (-9%), Euro debt crisis (Greece) and US flash crash (-7%), US credit downgrade and euro debt crisis (-5%).
- **Worst 12 months vs buy-and-hold (-53%)** (1998-10-02 → 1999-10-01): partly in cash during a rise: asset +86%, strategy +33%. Fell furthest behind during: Russia default and LTCM collapse (-23%).

### A146 · GOLDEN on Nasdaq-100 (QQQ) → FAIL (t 1.22)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -36%** (2000-03-27 → 2000-05-23, 0.2 years): market crash: the asset fell -36%; the strategy lost -36%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-36%).
- **Worst 12 months vs buy-and-hold (-54%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +83%, strategy +29%.

### A147 · TSMOM on Oil (USO) → FAIL (t 0.10)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -79%** (2008-07-14 → 2021-04-12, 12.7 years): market crash: the asset fell -96%; the strategy lost -79%, so it protected a little. Biggest losses during: Global financial crisis (-45%), Fed tightening and US-China trade war sell-off (-33%), Lehman Brothers collapse (-20%), Euro debt crisis (Greece) and US flash crash (-20%), US credit downgrade and euro debt crisis (-17%), Oil price collapse (-9%).
- **Worst 12 months vs buy-and-hold (-154%)** (2020-04-29 → 2021-04-28): missed the rally: the asset rose +155% but the strategy was in cash 91% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-12%).

### A148 · TREND200 on US corporate bonds (LQD) → FAIL (t 0.24)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -9%** (2020-12-31 → 2023-08-11, 2.6 years): slow grind down: asset -18%, strategy -9%.
- **Worst 12 months vs buy-and-hold (-24%)** (2008-09-30 → 2009-09-29): partly in cash during a rise: asset +38%, strategy +14%. Fell furthest behind during: Global financial crisis (-15%), Lehman Brothers collapse (-11%).

### A149 · TSMOM on S&P 500 (SPY) → FAIL (t 0.30)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -31%** (2020-02-19 → 2020-05-13, 0.2 years): high volatility (61% vs 19% normally); asset -16%. Biggest losses during: COVID-19 crash (-29%).
- **Worst 12 months vs buy-and-hold (-63%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +72% but the strategy was in cash 58% of the time (late re-entry after a sell signal).

### A150 · RSI2 on Mexico (EWW) → FAIL (t 1.28)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -20%** (1997-10-23 → 1997-10-27, 0.0 years): market crash: the asset fell -24%; the strategy lost -20%, so it protected a little. Biggest losses during: Asian financial crisis (-20%).
- **Worst 12 months vs buy-and-hold (-130%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +137% but the strategy was in cash 86% of the time (late re-entry after a sell signal).

### A151 · TREND50 on US high yield (HYG) → FAIL (t 0.31)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -15%** (2009-01-06 → 2009-04-07, 0.2 years): high volatility (27% vs 11% normally); asset -10%. Biggest losses during: Global financial crisis (-9%).
- **Worst 12 months vs buy-and-hold (-35%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +58%, strategy +23%.

### A152 · TSMOM on Nifty IT → FAIL (t 0.71)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -32%** (2022-01-04 → 2022-06-30, 0.5 years): market crash: the asset fell -29%; the strategy lost -32%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-32%).
- **Worst 12 months vs buy-and-hold (-157%)** (2009-03-04 → 2010-03-18): whipsaw: 7 switches/yr; asset +208%, strategy +51%.

### A153 · RSI2 on Silver (SLV) → FAIL (t -0.68)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -34%** (2008-07-21 → 2022-05-03, 13.8 years): slow grind down: asset +16%, strategy -33%. Biggest losses during: Global financial crisis (-21%), Russia invades Ukraine; commodity spike (-8%), Fed rate hikes and inflation shock (-8%).
- **Worst 12 months vs buy-and-hold (-276%)** (2025-01-28 → 2026-01-28): missed the rally: the asset rose +285% but the strategy was in cash 91% of the time (late re-entry after a sell signal).

### A154 · TREND200 on Nifty Auto → FAIL (t -0.53)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -29%** (2024-09-27 → 2026-11-18, 2.1 years): whipsaw: 20 switches/yr vs 9 normally, in a sideways market (asset -0%); false signals and costs piled up.
- **Worst 12 months vs buy-and-hold (-80%)** (2020-04-07 → 2021-04-16): partly in cash during a rise: asset +117%, strategy +37%. Fell furthest behind during: COVID-19 crash (-30%).

### A155 · GOLDEN on Brazil (EWZ) → FAIL (t -0.57)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -80%** (2010-01-06 → 2023-03-23, 13.2 years): market crash: the asset fell -46%; the strategy lost -79%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-44%), Fed rate hikes and inflation shock (-26%), Oil price collapse (-16%), Euro debt crisis (Greece) and US flash crash (-16%).
- **Worst 12 months vs buy-and-hold (-148%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +195%, strategy +47%. Fell furthest behind during: Lehman Brothers collapse (-31%), Global financial crisis (-28%).

### A156 · TREND200 on Nifty Bank → FAIL (t -0.12)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -29%** (2010-11-04 → 2012-05-31, 1.6 years): market crash: the asset fell -27%; the strategy lost -28%, so it lost MORE than just holding: it sold late and bought back late.
- **Worst 12 months vs buy-and-hold (-111%)** (2009-03-12 → 2010-03-25): partly in cash during a rise: asset +179%, strategy +68%.

### A157 · RSI2 on US high yield (HYG) → FAIL (t 1.25)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -7%** (2009-12-01 → 2015-06-29, 5.6 years): slow grind down: asset +49%, strategy -6%.
- **Worst 12 months vs buy-and-hold (-52%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +58% but the strategy was in cash 87% of the time (late re-entry after a sell signal).

### A158 · GOLDEN on Nifty 50 → FAIL (t -1.03)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -39%** (2018-08-28 → 2020-09-24, 2.1 years): whipsaw: 3 switches/yr vs 1 normally, in a sideways market (asset -8%); false signals and costs piled up. Biggest losses during: COVID-19 crash (-32%), IL&FS default (India credit scare) (-11%).
- **Worst 12 months vs buy-and-hold (-80%)** (2009-03-12 → 2010-03-25): partly in cash during a rise: asset +104%, strategy +24%.

### A159 · GOLDEN on Taiwan (EWT) → FAIL (t -0.83)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -40%** (2007-10-29 → 2009-06-18, 1.6 years): market crash: the asset fell -41%; the strategy lost -39%, so it protected a little. Biggest losses during: Global financial crisis (-34%).
- **Worst 12 months vs buy-and-hold (-83%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +104%, strategy +21%. Fell furthest behind during: Lehman Brothers collapse (-18%), Global financial crisis (-16%).

### A160 · GOLDEN on India MSCI (INDA) → FAIL (t -1.06)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -52%** (2018-01-23 → 2020-09-24, 2.7 years): high volatility (31% vs 21% normally); asset -12%. Biggest losses during: COVID-19 crash (-32%), IL&FS default (India credit scare) (-12%), Fed tightening and US-China trade war sell-off (-5%).
- **Worst 12 months vs buy-and-hold (-81%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +107%, strategy +26%. Fell furthest behind during: COVID-19 crash (-32%).

### A161 · TREND50 on Nifty Energy → FAIL (t 0.55)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -30%** (2014-06-09 → 2016-06-06, 2.0 years): market crash: the asset fell -21%; the strategy lost -30%, so it lost MORE than just holding: it sold late and bought back late.
- **Worst 12 months vs buy-and-hold (-48%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +85%, strategy +37%. Fell furthest behind during: COVID-19 crash (-29%).

### A162 · GOLDEN on Nifty FMCG → FAIL (t -0.68)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -35%** (2018-08-31 → 2020-09-24, 2.1 years): slow grind down: asset -12%, strategy -35%. Biggest losses during: COVID-19 crash (-19%), IL&FS default (India credit scare) (-13%).
- **Worst 12 months vs buy-and-hold (-35%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +48%, strategy +13%. Fell furthest behind during: COVID-19 crash (-23%).

### A163 · TREND50 on Australia (EWA) → FAIL (t -1.23)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -42%** (1999-04-28 → 2003-03-25, 3.9 years): slow grind down: asset -7%, strategy -41%. Biggest losses during: Dot-com crash (-22%).
- **Worst 12 months vs buy-and-hold (-78%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +128%, strategy +50%. Fell furthest behind during: Lehman Brothers collapse (-25%), Global financial crisis (-16%).

### A164 · GOLDEN on Russell 2000 (IWM) → FAIL (t -1.61)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -50%** (2018-08-31 → 2020-09-23, 2.1 years): slow grind down: asset -14%, strategy -50%. Biggest losses during: COVID-19 crash (-38%), Fed tightening and US-China trade war sell-off (-8%).
- **Worst 12 months vs buy-and-hold (-81%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +120%, strategy +39%. Fell furthest behind during: COVID-19 crash (-31%).

### A165 · RSI2 on Nifty Energy → FAIL (t 0.52)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -15%** (2018-05-16 → 2019-05-13, 1.0 years): slow grind down: asset +8%, strategy -15%. Biggest losses during: Fed tightening and US-China trade war sell-off (-9%), IL&FS default (India credit scare) (-9%).
- **Worst 12 months vs buy-and-hold (-75%)** (2023-02-24 → 2024-03-07): missed the rally: the asset rose +85% but the strategy was in cash 96% of the time (late re-entry after a sell signal).

### A166 · TREND200 on Russell 2000 (IWM) → FAIL (t -0.70)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -27%** (2010-04-23 → 2010-09-16, 0.4 years): high volatility (32% vs 24% normally); asset -11%. Biggest losses during: Euro debt crisis (Greece) and US flash crash (-20%).
- **Worst 12 months vs buy-and-hold (-79%)** (2020-03-19 → 2021-03-18): partly in cash during a rise: asset +129%, strategy +50%. Fell furthest behind during: COVID-19 crash (-31%).

### A167 · GOLDEN on US real estate (VNQ) → FAIL (t -0.80)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -47%** (2020-02-21 → 2020-10-28, 0.7 years): market crash: the asset fell -21%; the strategy lost -47%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-42%).
- **Worst 12 months vs buy-and-hold (-81%)** (2009-03-09 → 2010-03-08): partly in cash during a rise: asset +135%, strategy +54%.

### A168 · TREND200 on Nifty Energy → FAIL (t -0.59)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -29%** (2013-01-21 → 2014-01-24, 1.0 years): slow grind down: asset -11%, strategy -29%. Biggest losses during: Taper tantrum (Fed hints at slower bond buying) (-9%).
- **Worst 12 months vs buy-and-hold (-65%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +85%, strategy +20%. Fell furthest behind during: COVID-19 crash (-33%).

### A169 · TREND50 on US 7-10y Treasuries (IEF) → FAIL (t 0.51)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -14%** (2008-12-30 → 2010-04-26, 1.3 years): whipsaw: 31 switches/yr vs 19 normally, in a sideways market (asset -6%); false signals and costs piled up.
- **Worst 12 months vs buy-and-hold (-14%)** (2009-06-11 → 2010-06-10): whipsaw: 35 switches/yr; asset +10%, strategy -4%.

### A170 · TREND200 on Gold (GLD) → FAIL (t 0.75)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -35%** (2011-08-22 → 2015-10-19, 4.2 years): market crash: the asset fell -38%; the strategy lost -33%, so it protected a little. Biggest losses during: US credit downgrade and euro debt crisis (-12%), Oil price collapse (-12%).
- **Worst 12 months vs buy-and-hold (-41%)** (2008-09-12 → 2009-09-11): whipsaw: 13 switches/yr; asset +35%, strategy -6%. Fell furthest behind during: Global financial crisis (-38%), Lehman Brothers collapse (-21%).

### A171 · TREND200 on Nifty IT → FAIL (t 0.88)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -34%** (2011-01-06 → 2013-07-05, 2.5 years): slow grind down: asset -12%, strategy -34%.
- **Worst 12 months vs buy-and-hold (-100%)** (2009-03-04 → 2010-03-18): partly in cash during a rise: asset +208%, strategy +108%.

### A172 · RSI2 on Nasdaq-100 (QQQ) → FAIL (t 2.24)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -15%** (2000-03-29 → 2000-04-14, 0.0 years): market crash: the asset fell -30%; the strategy lost -15%, so it cushioned the fall. Biggest losses during: Dot-com crash (-15%).
- **Worst 12 months vs buy-and-hold (-90%)** (2020-03-17 → 2021-03-16): missed the rally: the asset rose +90% but the strategy was in cash 92% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-30%).

### A173 · TREND200 on S&P 500 (SPY) → FAIL (t -0.13)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -24%** (1999-07-16 → 2003-04-16, 3.8 years): market crash: the asset fell -34%; the strategy lost -24%, so it protected a little. Biggest losses during: Dot-com crash (-12%).
- **Worst 12 months vs buy-and-hold (-46%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +72%, strategy +26%.

### A174 · TREND50 on Nifty Auto → FAIL (t 1.03)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -26%** (2017-12-29 → 2020-05-19, 2.4 years): market crash: the asset fell -54%; the strategy lost -25%, so it cushioned the fall.
- **Worst 12 months vs buy-and-hold (-57%)** (2020-04-07 → 2021-04-16): partly in cash during a rise: asset +117%, strategy +60%. Fell furthest behind during: COVID-19 crash (-30%).

### A175 · GOLDEN on US 7-10y Treasuries (IEF) → FAIL (t -0.04)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -10%** (2008-12-30 → 2009-12-31, 1.0 years): high volatility (9% vs 7% normally); asset -7%.
- **Worst 12 months vs buy-and-hold (-9%)** (2011-02-09 → 2012-02-08): partly in cash during a rise: asset +18%, strategy +10%.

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
- **Worst drawdown -60%** (1997-10-16 → 2003-03-31, 5.5 years): market crash: the asset fell -23%; the strategy lost -59%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-45%), Asian financial crisis (-41%).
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
- **Worst drawdown -46%** (2008-02-26 → 2020-07-23, 12.4 years): market crash: the asset fell -66%; the strategy lost -45%, so it protected a little. Biggest losses during: Global financial crisis (-23%), Oil price collapse (-17%), Euro debt crisis (Greece) and US flash crash (-7%).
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

### B070 · SAFE200 on Canada (EWC) → FAIL (t -0.33)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -36%** (2010-04-26 → 2014-02-05, 3.8 years): whipsaw: 17 switches/yr vs 9 normally, in a sideways market (asset +5%); false signals and costs piled up. Biggest losses during: Euro debt crisis (Greece) and US flash crash (-24%).
- **Worst 12 months vs buy-and-hold (-69%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +101%, strategy +32%.

### B071 · FASTBACK on Brazil (EWZ) → FAIL (t 0.92)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -58%** (2010-01-06 → 2016-02-26, 6.1 years): market crash: the asset fell -69%; the strategy lost -58%, so it protected a little. Biggest losses during: Oil price collapse (-38%), China stock crash and yuan devaluation (-15%), Euro debt crisis (Greece) and US flash crash (-14%), US credit downgrade and euro debt crisis (-6%).
- **Worst 12 months vs buy-and-hold (-115%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +195%, strategy +80%. Fell furthest behind during: Global financial crisis (-41%), Lehman Brothers collapse (-31%).

### B072 · FASTBACK on Nifty Bank → FAIL (t 0.30)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -35%** (2010-11-04 → 2011-11-14, 1.0 years): market crash: the asset fell -28%; the strategy lost -34%, so it lost MORE than just holding: it sold late and bought back late.
- **Worst 12 months vs buy-and-hold (-59%)** (2009-03-12 → 2010-03-25): partly in cash during a rise: asset +179%, strategy +120%.

### B073 · FASTBACK on India MSCI (INDA) → FAIL (t -0.22)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -32%** (2018-01-23 → 2020-05-19, 2.3 years): market crash: the asset fell -31%; the strategy lost -32%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-6%).
- **Worst 12 months vs buy-and-hold (-57%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +107%, strategy +50%. Fell furthest behind during: COVID-19 crash (-34%).

### B074 · VOLFILT on Gold (GLD) → FAIL (t 0.98)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -32%** (2011-11-07 → 2015-10-19, 3.9 years): market crash: the asset fell -34%; the strategy lost -30%, so it protected a little. Biggest losses during: Oil price collapse (-14%).
- **Worst 12 months vs buy-and-hold (-34%)** (2008-11-13 → 2009-11-12): partly in cash during a rise: asset +55%, strategy +20%. Fell furthest behind during: Global financial crisis (-29%), Lehman Brothers collapse (-15%).

### B075 · SAFE200 on Hong Kong (EWH) → FAIL (t 0.38)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -41%** (2021-05-28 → 2025-04-11, 3.9 years): market crash: the asset fell -35%; the strategy lost -41%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: China tech crackdown (-24%), Fed rate hikes and inflation shock (-17%), US tariff shock (-11%).
- **Worst 12 months vs buy-and-hold (-64%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +96%, strategy +32%. Fell furthest behind during: Lehman Brothers collapse (-20%).

### B076 · SAFE200 on Germany (EWG) → FAIL (t 0.84)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -27%** (2021-06-07 → 2022-10-20, 1.4 years): market crash: the asset fell -40%; the strategy lost -27%, so it protected a little. Biggest losses during: Fed rate hikes and inflation shock (-17%), Russia invades Ukraine; commodity spike (-7%).
- **Worst 12 months vs buy-and-hold (-66%)** (2009-03-06 → 2010-03-05): partly in cash during a rise: asset +71%, strategy +5%.

### B077 · VOLFILT on Nifty IT → FAIL (t 0.55)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -29%** (2015-03-03 → 2017-07-14, 2.4 years): slow grind down: asset -18%, strategy -28%.
- **Worst 12 months vs buy-and-hold (-107%)** (2009-03-04 → 2010-03-18): partly in cash during a rise: asset +208%, strategy +101%.

### B078 · VOLFILT on Silver (SLV) → FAIL (t 0.29)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -59%** (2011-07-18 → 2025-04-07, 13.7 years): market crash: the asset fell -29%; the strategy lost -57%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: US credit downgrade and euro debt crisis (-15%), US tariff shock (-12%), Oil price collapse (-9%), Yen carry-trade unwind (-8%).
- **Worst 12 months vs buy-and-hold (-224%)** (2025-01-28 → 2026-01-28): partly in cash during a rise: asset +285%, strategy +61%. Fell furthest behind during: US tariff shock (-8%).

### B079 · FASTBACK on Nifty Energy → FAIL (t 0.10)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -33%** (2013-01-21 → 2014-01-24, 1.0 years): slow grind down: asset -11%, strategy -32%. Biggest losses during: Taper tantrum (Fed hints at slower bond buying) (-14%).
- **Worst 12 months vs buy-and-hold (-40%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +85%, strategy +45%. Fell furthest behind during: COVID-19 crash (-29%).

### B080 · FASTBACK on Canada (EWC) → FAIL (t 0.25)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -38%** (2010-04-26 → 2016-02-23, 5.8 years): slow grind down: asset -16%, strategy -38%. Biggest losses during: Euro debt crisis (Greece) and US flash crash (-22%).
- **Worst 12 months vs buy-and-hold (-53%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +96%, strategy +44%. Fell furthest behind during: COVID-19 crash (-37%).

### B081 · SAFE200 on UK (EWU) → FAIL (t 0.00)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -33%** (2014-07-03 → 2016-12-20, 2.5 years): market crash: the asset fell -21%; the strategy lost -33%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Brexit vote (-8%).
- **Worst 12 months vs buy-and-hold (-61%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +80%, strategy +19%.

### B082 · VOLFILT on Commodities (DBC) → FAIL (t -0.09)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -36%** (2008-05-09 → 2016-08-02, 8.2 years): market crash: the asset fell -64%; the strategy lost -35%, so it cushioned the fall. Biggest losses during: Global financial crisis (-8%), US credit downgrade and euro debt crisis (-7%).
- **Worst 12 months vs buy-and-hold (-62%)** (2007-07-13 → 2008-07-11): partly in cash during a rise: asset +77%, strategy +14%. Fell furthest behind during: Global financial crisis (-61%).

### B083 · VOLFILT on UK (EWU) → FAIL (t -0.31)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -36%** (1998-04-14 → 2003-04-25, 5.0 years): market crash: the asset fell -33%; the strategy lost -35%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-8%), Russia default and LTCM collapse (-7%).
- **Worst 12 months vs buy-and-hold (-59%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +80%, strategy +21%.

### B084 · VOLFILT on Bitcoin → FAIL (t 0.64)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -71%** (2017-12-07 → 2019-04-25, 1.4 years): market crash: the asset fell -64%; the strategy lost -64%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Crypto winter after the 2017 bubble (-68%).
- **Worst 12 months vs buy-and-hold (-1557%)** (2016-12-17 → 2017-12-16): partly in cash during a rise: asset +2384%, strategy +827%.

### B085 · FASTBACK on Developed ex-US (EFA) → FAIL (t 0.67)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -26%** (2011-05-02 → 2012-08-02, 1.3 years): high volatility (29% vs 21% normally); asset -18%. Biggest losses during: US credit downgrade and euro debt crisis (-7%).
- **Worst 12 months vs buy-and-hold (-43%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +78%, strategy +35%.

### B086 · SAFE200 on Japan (EWJ) → FAIL (t -0.33)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -32%** (2021-09-15 → 2023-01-05, 1.3 years): market crash: the asset fell -25%; the strategy lost -31%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-18%).
- **Worst 12 months vs buy-and-hold (-44%)** (2020-03-17 → 2021-03-16): partly in cash during a rise: asset +63%, strategy +19%. Fell furthest behind during: COVID-19 crash (-19%).

### B087 · SAFE200 on Dow 30 (DIA) → FAIL (t -1.12)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -32%** (2021-11-08 → 2023-03-22, 1.4 years): whipsaw: 21 switches/yr vs 9 normally, in a sideways market (asset -9%); false signals and costs piled up. Biggest losses during: Fed rate hikes and inflation shock (-24%), US regional bank failures (SVB) (-7%).
- **Worst 12 months vs buy-and-hold (-67%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +78%, strategy +11%. Fell furthest behind during: COVID-19 crash (-30%).

### B088 · VOLFILT on Brazil (EWZ) → FAIL (t -0.37)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -56%** (2018-01-26 → 2025-04-07, 7.2 years): market crash: the asset fell -22%; the strategy lost -55%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-25%), Fed tightening and US-China trade war sell-off (-10%), US tariff shock (-7%).
- **Worst 12 months vs buy-and-hold (-127%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +195%, strategy +67%. Fell furthest behind during: Lehman Brothers collapse (-31%), Global financial crisis (-28%).

### B089 · SAFE200 on S&P 500 (SPY) → FAIL (t -0.27)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -27%** (2022-01-03 → 2023-03-17, 1.2 years): slow grind down: asset -16%, strategy -27%. Biggest losses during: Fed rate hikes and inflation shock (-22%), US regional bank failures (SVB) (-6%).
- **Worst 12 months vs buy-and-hold (-50%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +72%, strategy +22%.

### B090 · SAFE200 on Brazil (EWZ) → FAIL (t 0.26)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -51%** (2018-01-26 → 2025-04-11, 7.2 years): slow grind down: asset -20%, strategy -50%. Biggest losses during: Fed tightening and US-China trade war sell-off (-18%), Fed rate hikes and inflation shock (-17%), US tariff shock (-9%).
- **Worst 12 months vs buy-and-hold (-125%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +195%, strategy +70%. Fell furthest behind during: Lehman Brothers collapse (-30%), Global financial crisis (-26%).

### B091 · VOLFILT on US corporate bonds (LQD) → FAIL (t 0.54)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -11%** (2008-05-01 → 2009-02-27, 0.8 years): whipsaw: 18 switches/yr vs 9 normally, in a sideways market (asset -7%); false signals and costs piled up. Biggest losses during: Global financial crisis (-11%).
- **Worst 12 months vs buy-and-hold (-30%)** (2008-09-30 → 2009-09-29): partly in cash during a rise: asset +38%, strategy +9%. Fell furthest behind during: Global financial crisis (-21%), Lehman Brothers collapse (-11%).

### B092 · VOLFILT on US high yield (HYG) → FAIL (t 0.06)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -11%** (2014-06-25 → 2016-04-08, 1.8 years): whipsaw: 16 switches/yr vs 8 normally, in a sideways market (asset -5%); false signals and costs piled up.
- **Worst 12 months vs buy-and-hold (-32%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +58%, strategy +26%.

### B093 · VOLFILT on Nifty Auto → FAIL (t -0.39)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -28%** (2015-01-27 → 2016-05-23, 1.3 years): slow grind down: asset -11%, strategy -28%. Biggest losses during: China stock crash and yuan devaluation (-11%).
- **Worst 12 months vs buy-and-hold (-80%)** (2020-04-07 → 2021-04-16): partly in cash during a rise: asset +117%, strategy +37%. Fell furthest behind during: COVID-19 crash (-30%).

### B094 · FASTBACK on US real estate (VNQ) → FAIL (t -1.55)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -75%** (2007-02-07 → 2009-04-08, 2.2 years): market crash: the asset fell -65%; the strategy lost -74%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Global financial crisis (-69%), Lehman Brothers collapse (-25%).
- **Worst 12 months vs buy-and-hold (-96%)** (2008-11-21 → 2009-11-20): whipsaw: 19 switches/yr; asset +86%, strategy -10%. Fell furthest behind during: Lehman Brothers collapse (-33%), Global financial crisis (-25%).

### B095 · FASTBACK on Emerging markets (EEM) → FAIL (t -0.51)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -49%** (2010-04-14 → 2016-02-24, 5.9 years): market crash: the asset fell -21%; the strategy lost -48%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Oil price collapse (-21%), Euro debt crisis (Greece) and US flash crash (-18%), Taper tantrum (Fed hints at slower bond buying) (-8%), US credit downgrade and euro debt crisis (-8%).
- **Worst 12 months vs buy-and-hold (-87%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +128%, strategy +41%. Fell furthest behind during: Global financial crisis (-35%), Lehman Brothers collapse (-26%).

### B096 · SAFE200 on Silver (SLV) → FAIL (t 1.09)

- **Failed on:** timing edge (t-stat), drawdown cut
- **Worst drawdown -56%** (2011-04-28 → 2019-05-02, 8.0 years): market crash: the asset fell -71%; the strategy lost -56%, so it protected a little.
- **Worst 12 months vs buy-and-hold (-77%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +106%, strategy +28%. Fell furthest behind during: Global financial crisis (-46%), Lehman Brothers collapse (-15%).

### B097 · SAFE200 on Agriculture (DBA) → FAIL (t 1.57)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -33%** (2008-02-26 → 2010-04-05, 2.1 years): market crash: the asset fell -41%; the strategy lost -32%, so it protected a little. Biggest losses during: Global financial crisis (-12%).
- **Worst 12 months vs buy-and-hold (-40%)** (2008-12-08 → 2009-12-07): missed the rally: the asset rose +21% but the strategy was in cash 61% of the time (late re-entry after a sell signal). Fell furthest behind during: Global financial crisis (-8%).

### B098 · VOLFILT on Nifty FMCG → FAIL (t -0.92)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -33%** (2015-02-25 → 2016-05-20, 1.2 years): slow grind down: asset -11%, strategy -33%. Biggest losses during: China stock crash and yuan devaluation (-14%).
- **Worst 12 months vs buy-and-hold (-38%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +48%, strategy +10%. Fell furthest behind during: COVID-19 crash (-23%).

### B099 · SAFE200 on Russell 2000 (IWM) → FAIL (t -0.31)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -38%** (2021-03-15 → 2023-10-19, 2.6 years): market crash: the asset fell -25%; the strategy lost -38%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-21%).
- **Worst 12 months vs buy-and-hold (-76%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +120%, strategy +45%. Fell furthest behind during: COVID-19 crash (-30%).

### B100 · FASTBACK on South Korea (EWY) → FAIL (t 0.75)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -39%** (2007-10-31 → 2009-03-20, 1.4 years): market crash: the asset fell -62%; the strategy lost -37%, so it cushioned the fall. Biggest losses during: Global financial crisis (-36%).
- **Worst 12 months vs buy-and-hold (-100%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +146%, strategy +45%. Fell furthest behind during: Global financial crisis (-32%), Lehman Brothers collapse (-26%).

### B101 · FASTBACK on Russell 2000 (IWM) → FAIL (t -0.25)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -42%** (2007-07-13 → 2009-03-31, 1.7 years): market crash: the asset fell -49%; the strategy lost -42%, so it protected a little. Biggest losses during: Global financial crisis (-36%), Lehman Brothers collapse (-6%).
- **Worst 12 months vs buy-and-hold (-53%)** (2020-03-19 → 2021-03-18): partly in cash during a rise: asset +129%, strategy +76%. Fell furthest behind during: COVID-19 crash (-30%).

### B102 · SAFE200 on Emerging markets (EEM) → FAIL (t -0.32)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -39%** (2010-04-14 → 2016-06-28, 6.2 years): slow grind down: asset -13%, strategy -38%. Biggest losses during: Euro debt crisis (Greece) and US flash crash (-14%), Taper tantrum (Fed hints at slower bond buying) (-9%).
- **Worst 12 months vs buy-and-hold (-81%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +128%, strategy +46%. Fell furthest behind during: Lehman Brothers collapse (-25%), Global financial crisis (-13%).

### B103 · VOLFILT on Nasdaq-100 (QQQ) → FAIL (t 0.60)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -40%** (2000-07-17 → 2003-03-31, 2.7 years): market crash: the asset fell -75%; the strategy lost -40%, so it cushioned the fall. Biggest losses during: Dot-com crash (-30%).
- **Worst 12 months vs buy-and-hold (-54%)** (2002-10-10 → 2003-10-09): partly in cash during a rise: asset +73%, strategy +19%.

### B104 · VOLFILT on China large caps (FXI) → FAIL (t 0.15)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -47%** (2021-02-17 → 2023-08-14, 2.5 years): market crash: the asset fell -46%; the strategy lost -46%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: China tech crackdown (-21%).
- **Worst 12 months vs buy-and-hold (-101%)** (2008-10-28 → 2009-10-27): partly in cash during a rise: asset +129%, strategy +28%. Fell furthest behind during: Lehman Brothers collapse (-37%), Global financial crisis (-23%).

### B105 · FASTBACK on Nifty IT → FAIL (t 1.47)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -34%** (2011-01-06 → 2013-06-25, 2.5 years): slow grind down: asset -17%, strategy -34%. Biggest losses during: Taper tantrum (Fed hints at slower bond buying) (-6%), US credit downgrade and euro debt crisis (-5%).
- **Worst 12 months vs buy-and-hold (-48%)** (2020-03-24 → 2021-03-26): partly in cash during a rise: asset +127%, strategy +79%. Fell furthest behind during: COVID-19 crash (-26%).

### B106 · VOLFILT on Taiwan (EWT) → FAIL (t -0.87)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -34%** (2002-04-17 → 2003-01-27, 0.8 years): market crash: the asset fell -27%; the strategy lost -32%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-28%).
- **Worst 12 months vs buy-and-hold (-88%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +104%, strategy +16%. Fell furthest behind during: Lehman Brothers collapse (-18%), Global financial crisis (-16%).

### Q001 · RSI2 on Malaysia (EWM) → FAIL (t 1.08)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -18%** (2008-01-16 → 2008-03-10, 0.1 years): market crash: the asset fell -23%; the strategy lost -18%, so it protected a little. Biggest losses during: Global financial crisis (-18%).
- **Worst 12 months vs buy-and-hold (-235%)** (1998-10-09 → 1999-10-08): missed the rally: the asset rose +262% but the strategy was in cash 77% of the time (late re-entry after a sell signal). Fell furthest behind during: Russia default and LTCM collapse (-33%).

### Q002 · TREND50 on Singapore (EWS) → FAIL (t 0.16)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -64%** (1999-07-01 → 2003-05-02, 3.8 years): market crash: the asset fell -46%; the strategy lost -64%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-41%).
- **Worst 12 months vs buy-and-hold (-80%)** (1998-09-04 → 1999-09-03): partly in cash during a rise: asset +165%, strategy +84%. Fell furthest behind during: Russia default and LTCM collapse (-32%).

### Q003 · TREND100 on Nifty IT → FAIL (t 1.45)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -32%** (2015-03-03 → 2017-09-06, 2.5 years): slow grind down: asset -18%, strategy -31%. Biggest losses during: China stock crash and yuan devaluation (-8%).
- **Worst 12 months vs buy-and-hold (-52%)** (2020-03-24 → 2021-03-26): partly in cash during a rise: asset +127%, strategy +75%. Fell furthest behind during: COVID-19 crash (-26%).

### Q004 · RSI2 on Turkey (TUR) → FAIL (t -0.25)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -35%** (2010-11-02 → 2015-02-10, 4.3 years): market crash: the asset fell -28%; the strategy lost -35%, so it lost MORE than just holding: it sold late and bought back late.
- **Worst 12 months vs buy-and-hold (-180%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +183% but the strategy was in cash 87% of the time (late re-entry after a sell signal).

### Q005 · RSI2 on Nifty Consumption → FAIL (t -1.76)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -14%** (2014-12-09 → 2016-11-21, 2.0 years): slow grind down: asset -2%, strategy -14%. Biggest losses during: India demonetisation (-9%), China stock crash and yuan devaluation (-7%).
- **Worst 12 months vs buy-and-hold (-49%)** (2020-03-24 → 2021-04-05): missed the rally: the asset rose +61% but the strategy was in cash 90% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-23%).

### Q006 · TREND50 on Nifty Infrastructure → FAIL (t 1.62)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -19%** (2012-02-21 → 2013-09-30, 1.6 years): market crash: the asset fell -22%; the strategy lost -19%, so it protected a little. Biggest losses during: Taper tantrum (Fed hints at slower bond buying) (-10%).
- **Worst 12 months vs buy-and-hold (-55%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +94%, strategy +39%. Fell furthest behind during: COVID-19 crash (-30%).

### Q007 · TREND50 on US Financials (XLF) → FAIL (t -1.53)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -66%** (2000-09-11 → 2009-03-31, 8.6 years): market crash: the asset fell -63%; the strategy lost -65%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Global financial crisis (-56%), Lehman Brothers collapse (-28%), Dot-com crash (-20%).
- **Worst 12 months vs buy-and-hold (-133%)** (2009-03-09 → 2010-03-08): partly in cash during a rise: asset +152%, strategy +19%.

### Q008 · RSI2 on Netherlands (EWN) → FAIL (t 2.74)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -12%** (2006-05-12 → 2006-06-13, 0.1 years): slow grind down: asset -14%, strategy -12%.
- **Worst 12 months vs buy-and-hold (-85%)** (2020-03-23 → 2021-03-22): missed the rally: the asset rose +103% but the strategy was in cash 91% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-26%).

### Q009 · TREND50 on Italy (EWI) → FAIL (t -0.39)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -58%** (2009-10-15 → 2016-11-10, 7.1 years): market crash: the asset fell -38%; the strategy lost -58%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: China stock crash and yuan devaluation (-14%).
- **Worst 12 months vs buy-and-hold (-81%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +91%, strategy +10%.

### Q010 · RSI2 on Spain (EWP) → FAIL (t 1.80)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -14%** (1998-08-21 → 1998-08-31, 0.0 years): high volatility (36% vs 27% normally); asset -18%. Biggest losses during: Russia default and LTCM collapse (-14%).
- **Worst 12 months vs buy-and-hold (-79%)** (2008-11-21 → 2009-11-20): missed the rally: the asset rose +89% but the strategy was in cash 95% of the time (late re-entry after a sell signal). Fell furthest behind during: Lehman Brothers collapse (-19%).

### Q011 · RSI2 on US Health care (XLV) → FAIL (t 1.48)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -17%** (2015-07-28 → 2020-02-28, 4.6 years): slow grind down: asset +34%, strategy -15%. Biggest losses during: Fed tightening and US-China trade war sell-off (-9%), COVID-19 crash (-8%), US volatility shock (Volmageddon) (-6%).
- **Worst 12 months vs buy-and-hold (-45%)** (2020-03-24 → 2021-03-23): missed the rally: the asset rose +56% but the strategy was in cash 88% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-34%).

### Q012 · TREND50 on Nifty PSU Bank → FAIL (t 1.45)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -40%** (2015-01-28 → 2019-11-14, 4.8 years): market crash: the asset fell -46%; the strategy lost -40%, so it protected a little. Biggest losses during: China stock crash and yuan devaluation (-21%), India demonetisation (-14%), IL&FS default (India credit scare) (-9%).
- **Worst 12 months vs buy-and-hold (-65%)** (2016-02-15 → 2017-02-21): whipsaw: 29 switches/yr; asset +68%, strategy +3%. Fell furthest behind during: India demonetisation (-11%).

### Q013 · TREND100 on Nifty Financial Services → FAIL (t -0.20)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -23%** (2015-01-28 → 2016-05-04, 1.3 years): slow grind down: asset -19%, strategy -22%. Biggest losses during: China stock crash and yuan devaluation (-10%).
- **Worst 12 months vs buy-and-hold (-54%)** (2020-05-19 → 2021-06-03): partly in cash during a rise: asset +93%, strategy +39%.

### Q015 · TREND50 on Nifty PSE → FAIL (t 1.61)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -29%** (2014-06-09 → 2016-04-05, 1.8 years): market crash: the asset fell -29%; the strategy lost -28%, so it protected a little. Biggest losses during: China stock crash and yuan devaluation (-6%).
- **Worst 12 months vs buy-and-hold (-45%)** (2020-10-16 → 2021-11-08): partly in cash during a rise: asset +94%, strategy +50%.

### Q016 · RSI2 on Singapore (EWS) → FAIL (t 2.49)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -26%** (2012-04-12 → 2021-12-03, 9.6 years): slow grind down: asset +25%, strategy -25%.
- **Worst 12 months vs buy-and-hold (-151%)** (1998-09-04 → 1999-09-03): missed the rally: the asset rose +165% but the strategy was in cash 83% of the time (late re-entry after a sell signal). Fell furthest behind during: Russia default and LTCM collapse (-53%).

### Q017 · RSI2 on Belgium (EWK) → FAIL (t 0.83)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -22%** (2014-07-16 → 2020-02-28, 5.6 years): slow grind down: asset +15%, strategy -21%. Biggest losses during: COVID-19 crash (-13%), China stock crash and yuan devaluation (-7%).
- **Worst 12 months vs buy-and-hold (-97%)** (2003-03-13 → 2004-03-11): missed the rally: the asset rose +101% but the strategy was in cash 96% of the time (late re-entry after a sell signal).

### Q018 · RSI2 on US Consumer discretionary (XLY) → FAIL (t 3.26)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -15%** (2011-07-19 → 2011-08-08, 0.1 years): high volatility (36% vs 23% normally); asset -15%. Biggest losses during: US credit downgrade and euro debt crisis (-13%).
- **Worst 12 months vs buy-and-hold (-82%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +101% but the strategy was in cash 88% of the time (late re-entry after a sell signal).

### Q019 · TREND50 on US Materials (XLB) → FAIL (t -1.61)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -39%** (2007-07-19 → 2009-03-20, 1.7 years): market crash: the asset fell -49%; the strategy lost -39%, so it protected a little. Biggest losses during: Global financial crisis (-36%).
- **Worst 12 months vs buy-and-hold (-70%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +102%, strategy +32%. Fell furthest behind during: COVID-19 crash (-31%).

### Q021 · TREND100 on Nifty FMCG → FAIL (t -1.17)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -26%** (2018-08-31 → 2020-06-17, 1.8 years): high volatility (22% vs 17% normally); asset -13%. Biggest losses during: IL&FS default (India credit scare) (-11%).
- **Worst 12 months vs buy-and-hold (-36%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +48%, strategy +12%. Fell furthest behind during: COVID-19 crash (-24%).

### Q022 · TREND50 on Nifty Consumption → FAIL (t 0.91)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -20%** (2014-12-04 → 2016-03-15, 1.3 years): whipsaw: 27 switches/yr vs 15 normally, in a sideways market (asset -5%); false signals and costs piled up.
- **Worst 12 months vs buy-and-hold (-34%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +61%, strategy +27%. Fell furthest behind during: COVID-19 crash (-23%).

### Q023 · TREND100 on Nifty PSU Bank → FAIL (t 0.91)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -52%** (2017-05-16 → 2020-11-13, 3.5 years): market crash: the asset fell -62%; the strategy lost -51%, so it protected a little. Biggest losses during: IL&FS default (India credit scare) (-12%).
- **Worst 12 months vs buy-and-hold (-82%)** (2020-05-20 → 2021-06-04): partly in cash during a rise: asset +129%, strategy +47%.

### Q024 · TREND50 on US Utilities (XLU) → FAIL (t -1.53)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -33%** (2000-12-13 → 2002-11-18, 1.9 years): market crash: the asset fell -42%; the strategy lost -32%, so it protected a little. Biggest losses during: Dot-com crash (-28%).
- **Worst 12 months vs buy-and-hold (-49%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +44%, strategy -5%. Fell furthest behind during: COVID-19 crash (-27%).

### Q025 · TREND50 on US Energy (XLE) → FAIL (t -0.92)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -58%** (1999-06-15 → 2003-04-30, 3.9 years): slow grind down: asset -18%, strategy -58%. Biggest losses during: Dot-com crash (-35%).
- **Worst 12 months vs buy-and-hold (-78%)** (2020-03-19 → 2021-03-18): partly in cash during a rise: asset +120%, strategy +43%. Fell furthest behind during: COVID-19 crash (-57%).

### Q026 · TREND50 on US Consumer staples (XLP) → FAIL (t -1.60)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -31%** (2000-12-28 → 2003-04-07, 2.3 years): market crash: the asset fell -31%; the strategy lost -30%, so it protected a little. Biggest losses during: Dot-com crash (-22%).
- **Worst 12 months vs buy-and-hold (-38%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +42%, strategy +4%. Fell furthest behind during: COVID-19 crash (-24%).

### Q027 · TREND50 on Malaysia (EWM) → FAIL (t 2.10)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -38%** (2011-01-12 → 2016-01-27, 5.0 years): slow grind down: asset -19%, strategy -37%. Biggest losses during: China stock crash and yuan devaluation (-14%), US credit downgrade and euro debt crisis (-5%).
- **Worst 12 months vs buy-and-hold (-99%)** (1998-10-09 → 1999-10-08): partly in cash during a rise: asset +262%, strategy +163%. Fell furthest behind during: Russia default and LTCM collapse (-33%).

### Q028 · TREND50 on Nifty Financial Services → FAIL (t 1.33)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -19%** (2015-01-28 → 2016-01-05, 0.9 years): slow grind down: asset -16%, strategy -18%. Biggest losses during: China stock crash and yuan devaluation (-9%).
- **Worst 12 months vs buy-and-hold (-44%)** (2013-08-29 → 2014-09-08): partly in cash during a rise: asset +77%, strategy +34%. Fell furthest behind during: Taper tantrum (Fed hints at slower bond buying) (-11%).

### Q029 · TREND50 on Nifty 500 → FAIL (t 2.31)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -29%** (2008-01-04 → 2009-02-17, 1.1 years): market crash: the asset fell -61%; the strategy lost -28%, so it cushioned the fall. Biggest losses during: Global financial crisis (-28%).
- **Worst 12 months vs buy-and-hold (-60%)** (2008-11-21 → 2009-12-08): partly in cash during a rise: asset +114%, strategy +54%. Fell furthest behind during: Global financial crisis (-11%), Lehman Brothers collapse (-5%).

### Q030 · TREND100 on Nifty Realty → FAIL (t 2.21)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -34%** (2014-06-09 → 2016-04-07, 1.8 years): market crash: the asset fell -42%; the strategy lost -31%, so it protected a little. Biggest losses during: China stock crash and yuan devaluation (-12%).
- **Worst 12 months vs buy-and-hold (-59%)** (2020-05-20 → 2021-06-04): partly in cash during a rise: asset +118%, strategy +60%.

### Q031 · RSI2 on US Materials (XLB) → FAIL (t -0.38)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -22%** (2002-01-10 → 2002-07-23, 0.5 years): slow grind down: asset -14%, strategy -22%. Biggest losses during: Dot-com crash (-22%).
- **Worst 12 months vs buy-and-hold (-99%)** (2020-03-24 → 2021-03-23): missed the rally: the asset rose +102% but the strategy was in cash 93% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-35%).

### Q032 · TREND100 on Nifty Infrastructure → FAIL (t 0.64)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -26%** (2014-06-09 → 2016-05-20, 1.9 years): market crash: the asset fell -25%; the strategy lost -24%, so it protected a little.
- **Worst 12 months vs buy-and-hold (-65%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +94%, strategy +30%. Fell furthest behind during: COVID-19 crash (-30%).

### Q033 · TREND100 on Nifty 500 → FAIL (t 1.68)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -20%** (2008-01-04 → 2008-01-22, 0.0 years): market crash: the asset fell -24%; the strategy lost -19%, so it protected a little. Biggest losses during: Global financial crisis (-19%).
- **Worst 12 months vs buy-and-hold (-49%)** (2020-03-24 → 2021-03-30): partly in cash during a rise: asset +98%, strategy +49%. Fell furthest behind during: COVID-19 crash (-28%).

### Q034 · RSI2 on Nifty PSE → FAIL (t 0.05)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -10%** (2021-01-19 → 2021-03-25, 0.2 years): high volatility (31% vs 21% normally); asset +4%.
- **Worst 12 months vs buy-and-hold (-122%)** (2023-05-22 → 2024-06-03): missed the rally: the asset rose +139% but the strategy was in cash 92% of the time (late re-entry after a sell signal).

### Q035 · TREND50 on Thailand (THD) → FAIL (t 0.09)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -32%** (2021-01-08 → 2024-08-09, 3.6 years): market crash: the asset fell -22%; the strategy lost -31%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-8%).
- **Worst 12 months vs buy-and-hold (-109%)** (2008-12-02 → 2009-12-01): partly in cash during a rise: asset +128%, strategy +20%. Fell furthest behind during: Global financial crisis (-33%).

### Q036 · TREND100 on Nifty Next 50 → FAIL (t 2.33)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -19%** (2024-09-27 → 2026-11-23, 2.2 years): whipsaw: 20 switches/yr vs 9 normally, in a sideways market (asset -6%); false signals and costs piled up.
- **Worst 12 months vs buy-and-hold (-55%)** (2009-03-12 → 2010-03-25): partly in cash during a rise: asset +194%, strategy +139%.

### Q037 · TREND50 on Nifty MNC → FAIL (t 0.44)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -17%** (2018-04-30 → 2020-05-19, 2.1 years): high volatility (22% vs 15% normally); asset -19%.
- **Worst 12 months vs buy-and-hold (-54%)** (2020-03-24 → 2021-04-05): whipsaw: 27 switches/yr; asset +66%, strategy +12%. Fell furthest behind during: COVID-19 crash (-27%).

### Q038 · TREND100 on Nifty Pharma → FAIL (t 0.85)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -22%** (2024-10-09 → 2026-04-24, 1.5 years): whipsaw: 23 switches/yr vs 10 normally, in a sideways market (asset -3%); false signals and costs piled up.
- **Worst 12 months vs buy-and-hold (-46%)** (2020-03-24 → 2021-03-26): partly in cash during a rise: asset +85%, strategy +39%. Fell furthest behind during: COVID-19 crash (-30%).

### Q039 · RSI2 on Nifty Infrastructure → FAIL (t 1.05)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -11%** (2014-12-03 → 2015-02-09, 0.2 years): slow grind down: asset -5%, strategy -10%.
- **Worst 12 months vs buy-and-hold (-75%)** (2020-03-24 → 2021-04-05): missed the rally: the asset rose +94% but the strategy was in cash 91% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-30%).

### Q040 · RSI2 on Poland (EPOL) → FAIL (t 1.22)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -20%** (2017-10-19 → 2022-01-28, 4.3 years): slow grind down: asset -19%, strategy -20%. Biggest losses during: Fed rate hikes and inflation shock (-6%).
- **Worst 12 months vs buy-and-hold (-73%)** (2022-10-17 → 2023-10-17): missed the rally: the asset rose +84% but the strategy was in cash 86% of the time (late re-entry after a sell signal).

### Q041 · RSI2 on Nifty 500 → FAIL (t -0.62)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -23%** (2008-01-14 → 2008-01-22, 0.0 years): market crash: the asset fell -23%; the strategy lost -23%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Global financial crisis (-23%).
- **Worst 12 months vs buy-and-hold (-115%)** (2009-03-12 → 2010-03-25): missed the rally: the asset rose +118% but the strategy was in cash 86% of the time (late re-entry after a sell signal).

### Q042 · RSI2 on Thailand (THD) → FAIL (t -0.35)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -28%** (2009-10-27 → 2016-10-12, 7.0 years): slow grind down: asset +96%, strategy -28%.
- **Worst 12 months vs buy-and-hold (-122%)** (2009-04-02 → 2010-04-01): missed the rally: the asset rose +122% but the strategy was in cash 89% of the time (late re-entry after a sell signal).

### Q043 · TREND50 on Spain (EWP) → FAIL (t -0.60)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -66%** (2011-04-29 → 2022-11-03, 11.5 years): market crash: the asset fell -25%; the strategy lost -66%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-24%), China stock crash and yuan devaluation (-16%), US credit downgrade and euro debt crisis (-6%), COVID-19 crash (-5%).
- **Worst 12 months vs buy-and-hold (-61%)** (2012-05-31 → 2013-06-03): partly in cash during a rise: asset +52%, strategy -9%.

### Q044 · RSI2 on Chile (ECH) → FAIL (t 0.15)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -26%** (2012-04-12 → 2022-07-06, 10.2 years): market crash: the asset fell -55%; the strategy lost -25%, so it cushioned the fall. Biggest losses during: Fed rate hikes and inflation shock (-19%).
- **Worst 12 months vs buy-and-hold (-95%)** (2008-12-08 → 2009-12-07): missed the rally: the asset rose +102% but the strategy was in cash 92% of the time (late re-entry after a sell signal). Fell furthest behind during: Global financial crisis (-20%).

### Q045 · TREND50 on Switzerland (EWL) → FAIL (t -1.40)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -55%** (1999-01-06 → 2003-04-03, 4.2 years): market crash: the asset fell -38%; the strategy lost -54%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-19%).
- **Worst 12 months vs buy-and-hold (-55%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +77%, strategy +21%.

### Q047 · RSI2 on Indonesia (EIDO) → FAIL (t 0.40)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -26%** (2011-08-23 → 2013-06-11, 1.8 years): slow grind down: asset -3%, strategy -24%. Biggest losses during: US credit downgrade and euro debt crisis (-11%).
- **Worst 12 months vs buy-and-hold (-88%)** (2020-03-24 → 2021-03-23): missed the rally: the asset rose +92% but the strategy was in cash 96% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-37%).

### Q048 · TREND50 on Europe (VGK) → FAIL (t -0.73)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -45%** (2009-10-22 → 2016-10-07, 7.0 years): slow grind down: asset +25%, strategy -44%. Biggest losses during: China stock crash and yuan devaluation (-15%), US credit downgrade and euro debt crisis (-5%).
- **Worst 12 months vs buy-and-hold (-65%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +83%, strategy +18%.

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
| A088 | RSI2 on Hong Kong (EWH) | FAIL | -0.02 | -37% (2009) | grind | -106% (1999) | missed rally |
| A089 | TREND50 on Hong Kong (EWH) | FAIL | -0.65 | -47% (1999) | crash | -106% (1999) | partly in cash |
| A090 | TSMOM on Nifty Bank | FAIL | -1.50 | -32% (2019) | grind | -153% (2010) | partly in cash |
| A091 | RSI2 on Canada (EWC) | FAIL | 1.74 | -29% (2007) | volatile | -102% (2010) | missed rally |
| A092 | GOLDEN on Agriculture (DBA) | FAIL | 1.08 | -45% (2008) | crash | -28% (2009) | missed rally |
| A093 | RSI2 on US 7-10y Treasuries (IEF) | FAIL | 1.23 | -4% (2003) | grind | -17% (2020) | missed rally |
| A094 | GOLDEN on Developed ex-US (EFA) | FAIL | -0.32 | -35% (2010) | grind | -62% (2010) | partly in cash |
| A095 | TREND50 on Agriculture (DBA) | FAIL | 1.25 | -32% (2008) | crash | -35% (2009) | partly in cash |
| A096 | TREND50 on S&P 500 (SPY) | FAIL | -1.53 | -40% (1999) | crash | -54% (2021) | partly in cash |
| A097 | TSMOM on Canada (EWC) | FAIL | -0.28 | -42% (2011) | whipsaw | -88% (2010) | missed rally |
| A098 | TREND50 on South Korea (EWY) | FAIL | 0.07 | -41% (2002) | crash | -133% (2009) | partly in cash |
| A099 | TREND50 on Commodities (DBC) | FAIL | 1.68 | -37% (2011) | crash | -30% (2010) | partly in cash |
| A100 | TREND200 on Commodities (DBC) | FAIL | 1.24 | -41% (2008) | crash | -45% (2021) | partly in cash |
| A101 | TREND50 on Oil (USO) | FAIL | 1.13 | -62% (2009) | crash | -121% (2021) | partly in cash |
| A102 | TSMOM on Dow 30 (DIA) | FAIL | -0.70 | -31% (2000) | grind | -60% (2021) | whipsaw |
| A103 | RSI2 on Agriculture (DBA) | FAIL | 0.66 | -13% (2008) | volatile | -41% (2011) | missed rally |
| A104 | GOLDEN on UK (EWU) | FAIL | -0.24 | -47% (2010) | whipsaw | -59% (2010) | partly in cash |
| A105 | TREND50 on Nifty Bank | FAIL | 0.93 | -47% (2008) | crash | -94% (2010) | partly in cash |
| A106 | RSI2 on UK (EWU) | PASS | 3.84 | -12% (2010) | volatile | -66% (2010) | missed rally |
| A107 | RSI2 on South Korea (EWY) | FAIL | 1.73 | -21% (2011) | grind | -238% (2026) | missed rally |
| A108 | TREND200 on Canada (EWC) | FAIL | -0.40 | -37% (2000) | crash | -70% (2021) | partly in cash |
| A109 | TSMOM on Nifty Auto | FAIL | 0.49 | -34% (2024) | grind | -91% (2021) | partly in cash |
| A110 | RSI2 on Nifty Realty | FAIL | -1.07 | -46% (2020) | crash | -152% (2024) | missed rally |
| A111 | TSMOM on Brazil (EWZ) | FAIL | -0.32 | -72% (2008) | crash | -173% (2009) | missed rally |
| A112 | RSI2 on Nifty Auto | FAIL | -0.83 | -15% (2026) | grind | -102% (2021) | missed rally |
| A113 | TREND50 on Nifty Pharma | FAIL | 0.30 | -33% (2015) | crash | -45% (2021) | partly in cash |
| A114 | TREND50 on Canada (EWC) | FAIL | -0.33 | -33% (2021) | whipsaw | -69% (2010) | partly in cash |
| A115 | RSI2 on Nifty Metal | FAIL | 1.62 | -14% (2023) | grind | -210% (2021) | missed rally |
| A116 | RSI2 on Germany (EWG) | FAIL | 2.57 | -20% (2011) | crash | -88% (2004) | missed rally |
| A117 | TREND200 on Taiwan (EWT) | FAIL | -0.44 | -37% (2002) | crash | -88% (2009) | partly in cash |
| A118 | GOLDEN on Germany (EWG) | FAIL | 0.37 | -54% (2011) | grind | -75% (2021) | partly in cash |
| A119 | GOLDEN on US high yield (HYG) | FAIL | -0.38 | -23% (2020) | whipsaw | -34% (2010) | partly in cash |
| A120 | TSMOM on Nifty 50 | FAIL | -1.01 | -22% (2018) | grind | -78% (2010) | partly in cash |
| A121 | GOLDEN on South Korea (EWY) | FAIL | 0.40 | -51% (2011) | crash | -119% (2009) | partly in cash |
| A122 | TSMOM on Japan (EWJ) | FAIL | 0.40 | -42% (2010) | whipsaw | -60% (1999) | whipsaw |
| A123 | TREND200 on South Korea (EWY) | FAIL | 0.70 | -37% (2011) | crash | -111% (2009) | partly in cash |
| A124 | TREND200 on US 20y+ Treasuries (TLT) | FAIL | -1.00 | -42% (2020) | crash | -25% (2016) | whipsaw |
| A125 | RSI2 on Commodities (DBC) | FAIL | -0.66 | -29% (2009) | crash | -75% (2008) | missed rally |
| A126 | TSMOM on Commodities (DBC) | FAIL | 1.15 | -52% (2008) | crash | -53% (2021) | missed rally |
| A127 | RSI2 on Emerging markets (EEM) | FAIL | 1.59 | -16% (2004) | grind | -130% (2009) | missed rally |
| A128 | TSMOM on Emerging markets (EEM) | FAIL | -0.24 | -52% (2011) | grind | -114% (2009) | missed rally |
| A129 | RSI2 on Gold (GLD) | FAIL | 1.07 | -14% (2008) | volatile | -80% (2026) | missed rally |
| A131 | TSMOM on Mexico (EWW) | FAIL | -0.26 | -58% (2011) | crash | -118% (2010) | missed rally |
| A132 | RSI2 on China large caps (FXI) | FAIL | 0.44 | -22% (2007) | crash | -145% (2007) | missed rally |
| A133 | RSI2 on Taiwan (EWT) | FAIL | 2.22 | -18% (2017) | grind | -115% (2010) | missed rally |
| A134 | TSMOM on South Korea (EWY) | FAIL | 0.52 | -44% (2026) | crash | -135% (2009) | missed rally |
| A135 | TSMOM on Gold (GLD) | FAIL | 0.12 | -37% (2011) | crash | -46% (2009) | whipsaw |
| A136 | TREND200 on Silver (SLV) | FAIL | 1.04 | -62% (2011) | crash | -85% (2009) | partly in cash |
| A137 | TSMOM on China large caps (FXI) | FAIL | -0.43 | -69% (2007) | crash | -126% (2009) | missed rally |
| A138 | TSMOM on Nifty Metal | FAIL | 0.79 | -36% (2014) | crash | -126% (2021) | partly in cash |
| A139 | GOLDEN on Nifty Metal | FAIL | 0.92 | -46% (2018) | crash | -113% (2021) | partly in cash |
| A140 | TREND200 on Nifty FMCG | FAIL | -2.06 | -43% (2013) | whipsaw | -37% (2021) | partly in cash |
| A141 | GOLDEN on Oil (USO) | FAIL | 0.43 | -77% (2008) | crash | -123% (2021) | missed rally |
| A142 | TSMOM on Nasdaq-100 (QQQ) | FAIL | 0.33 | -41% (2000) | crash | -72% (2010) | missed rally |
| A143 | GOLDEN on Canada (EWC) | FAIL | -0.25 | -44% (2011) | grind | -78% (2010) | partly in cash |
| A144 | GOLDEN on Hong Kong (EWH) | FAIL | 0.21 | -41% (1997) | crash | -97% (1999) | partly in cash |
| A145 | TREND200 on Japan (EWJ) | FAIL | -0.33 | -50% (2006) | grind | -53% (1999) | partly in cash |
| A146 | GOLDEN on Nasdaq-100 (QQQ) | FAIL | 1.22 | -36% (2000) | crash | -54% (2010) | partly in cash |
| A147 | TSMOM on Oil (USO) | FAIL | 0.10 | -79% (2008) | crash | -154% (2021) | missed rally |
| A148 | TREND200 on US corporate bonds (LQD) | FAIL | 0.24 | -9% (2020) | grind | -24% (2009) | partly in cash |
| A149 | TSMOM on S&P 500 (SPY) | FAIL | 0.30 | -31% (2020) | volatile | -63% (2010) | missed rally |
| A150 | RSI2 on Mexico (EWW) | FAIL | 1.28 | -20% (1997) | crash | -130% (2010) | missed rally |
| A151 | TREND50 on US high yield (HYG) | FAIL | 0.31 | -15% (2009) | volatile | -35% (2010) | partly in cash |
| A152 | TSMOM on Nifty IT | FAIL | 0.71 | -32% (2022) | crash | -157% (2010) | whipsaw |
| A153 | RSI2 on Silver (SLV) | FAIL | -0.68 | -34% (2008) | grind | -276% (2026) | missed rally |
| A154 | TREND200 on Nifty Auto | FAIL | -0.53 | -29% (2024) | whipsaw | -80% (2021) | partly in cash |
| A155 | GOLDEN on Brazil (EWZ) | FAIL | -0.57 | -80% (2010) | crash | -148% (2009) | partly in cash |
| A156 | TREND200 on Nifty Bank | FAIL | -0.12 | -29% (2010) | crash | -111% (2010) | partly in cash |
| A157 | RSI2 on US high yield (HYG) | FAIL | 1.25 | -7% (2009) | grind | -52% (2010) | missed rally |
| A158 | GOLDEN on Nifty 50 | FAIL | -1.03 | -39% (2018) | whipsaw | -80% (2010) | partly in cash |
| A159 | GOLDEN on Taiwan (EWT) | FAIL | -0.83 | -40% (2007) | crash | -83% (2009) | partly in cash |
| A160 | GOLDEN on India MSCI (INDA) | FAIL | -1.06 | -52% (2018) | volatile | -81% (2021) | partly in cash |
| A161 | TREND50 on Nifty Energy | FAIL | 0.55 | -30% (2014) | crash | -48% (2021) | partly in cash |
| A162 | GOLDEN on Nifty FMCG | FAIL | -0.68 | -35% (2018) | grind | -35% (2021) | partly in cash |
| A163 | TREND50 on Australia (EWA) | FAIL | -1.23 | -42% (1999) | grind | -78% (2009) | partly in cash |
| A164 | GOLDEN on Russell 2000 (IWM) | FAIL | -1.61 | -50% (2018) | grind | -81% (2021) | partly in cash |
| A165 | RSI2 on Nifty Energy | FAIL | 0.52 | -15% (2018) | grind | -75% (2024) | missed rally |
| A166 | TREND200 on Russell 2000 (IWM) | FAIL | -0.70 | -27% (2010) | volatile | -79% (2021) | partly in cash |
| A167 | GOLDEN on US real estate (VNQ) | FAIL | -0.80 | -47% (2020) | crash | -81% (2010) | partly in cash |
| A168 | TREND200 on Nifty Energy | FAIL | -0.59 | -29% (2013) | grind | -65% (2021) | partly in cash |
| A169 | TREND50 on US 7-10y Treasuries (IEF) | FAIL | 0.51 | -14% (2008) | whipsaw | -14% (2010) | whipsaw |
| A170 | TREND200 on Gold (GLD) | FAIL | 0.75 | -35% (2011) | crash | -41% (2009) | whipsaw |
| A171 | TREND200 on Nifty IT | FAIL | 0.88 | -34% (2011) | grind | -100% (2010) | partly in cash |
| A172 | RSI2 on Nasdaq-100 (QQQ) | FAIL | 2.24 | -15% (2000) | crash | -90% (2021) | missed rally |
| A173 | TREND200 on S&P 500 (SPY) | FAIL | -0.13 | -24% (1999) | crash | -46% (2010) | partly in cash |
| A174 | TREND50 on Nifty Auto | FAIL | 1.03 | -26% (2017) | crash | -57% (2021) | partly in cash |
| A175 | GOLDEN on US 7-10y Treasuries (IEF) | FAIL | -0.04 | -10% (2008) | volatile | -9% (2012) | partly in cash |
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
| B052 | FASTBACK on Mexico (EWW) | FAIL | -0.66 | -60% (1997) | crash | -72% (2000) | partly in cash |
| B053 | VOLFILT on Emerging markets (EEM) | FAIL | -0.23 | -46% (2010) | grind | -83% (2009) | partly in cash |
| B054 | SAFE200 on South Korea (EWY) | FAIL | 0.81 | -40% (2021) | crash | -109% (2009) | partly in cash |
| B055 | SAFE200 on China large caps (FXI) | FAIL | -0.01 | -57% (2018) | crash | -94% (2009) | partly in cash |
| B056 | VOLFILT on Nifty Realty | FAIL | -0.03 | -39% (2014) | crash | -110% (2024) | partly in cash |
| B057 | FASTBACK on Agriculture (DBA) | FAIL | 1.39 | -46% (2008) | crash | -33% (2009) | whipsaw |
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
| B070 | SAFE200 on Canada (EWC) | FAIL | -0.33 | -36% (2010) | whipsaw | -69% (2010) | partly in cash |
| B071 | FASTBACK on Brazil (EWZ) | FAIL | 0.92 | -58% (2010) | crash | -115% (2009) | partly in cash |
| B072 | FASTBACK on Nifty Bank | FAIL | 0.30 | -35% (2010) | crash | -59% (2010) | partly in cash |
| B073 | FASTBACK on India MSCI (INDA) | FAIL | -0.22 | -32% (2018) | crash | -57% (2021) | partly in cash |
| B074 | VOLFILT on Gold (GLD) | FAIL | 0.98 | -32% (2011) | crash | -34% (2009) | partly in cash |
| B075 | SAFE200 on Hong Kong (EWH) | FAIL | 0.38 | -41% (2021) | crash | -64% (2009) | partly in cash |
| B076 | SAFE200 on Germany (EWG) | FAIL | 0.84 | -27% (2021) | crash | -66% (2010) | partly in cash |
| B077 | VOLFILT on Nifty IT | FAIL | 0.55 | -29% (2015) | grind | -107% (2010) | partly in cash |
| B078 | VOLFILT on Silver (SLV) | FAIL | 0.29 | -59% (2011) | crash | -224% (2026) | partly in cash |
| B079 | FASTBACK on Nifty Energy | FAIL | 0.10 | -33% (2013) | grind | -40% (2021) | partly in cash |
| B080 | FASTBACK on Canada (EWC) | FAIL | 0.25 | -38% (2010) | grind | -53% (2021) | partly in cash |
| B081 | SAFE200 on UK (EWU) | FAIL | 0.00 | -33% (2014) | crash | -61% (2010) | partly in cash |
| B082 | VOLFILT on Commodities (DBC) | FAIL | -0.09 | -36% (2008) | crash | -62% (2008) | partly in cash |
| B083 | VOLFILT on UK (EWU) | FAIL | -0.31 | -36% (1998) | crash | -59% (2010) | partly in cash |
| B084 | VOLFILT on Bitcoin | FAIL | 0.64 | -71% (2017) | crash | -1557% (2017) | partly in cash |
| B085 | FASTBACK on Developed ex-US (EFA) | FAIL | 0.67 | -26% (2011) | volatile | -43% (2010) | partly in cash |
| B086 | SAFE200 on Japan (EWJ) | FAIL | -0.33 | -32% (2021) | crash | -44% (2021) | partly in cash |
| B087 | SAFE200 on Dow 30 (DIA) | FAIL | -1.12 | -32% (2021) | whipsaw | -67% (2021) | partly in cash |
| B088 | VOLFILT on Brazil (EWZ) | FAIL | -0.37 | -56% (2018) | crash | -127% (2009) | partly in cash |
| B089 | SAFE200 on S&P 500 (SPY) | FAIL | -0.27 | -27% (2022) | grind | -50% (2010) | partly in cash |
| B090 | SAFE200 on Brazil (EWZ) | FAIL | 0.26 | -51% (2018) | grind | -125% (2009) | partly in cash |
| B091 | VOLFILT on US corporate bonds (LQD) | FAIL | 0.54 | -11% (2008) | whipsaw | -30% (2009) | partly in cash |
| B092 | VOLFILT on US high yield (HYG) | FAIL | 0.06 | -11% (2014) | whipsaw | -32% (2010) | partly in cash |
| B093 | VOLFILT on Nifty Auto | FAIL | -0.39 | -28% (2015) | grind | -80% (2021) | partly in cash |
| B094 | FASTBACK on US real estate (VNQ) | FAIL | -1.55 | -75% (2007) | crash | -96% (2009) | whipsaw |
| B095 | FASTBACK on Emerging markets (EEM) | FAIL | -0.51 | -49% (2010) | crash | -87% (2009) | partly in cash |
| B096 | SAFE200 on Silver (SLV) | FAIL | 1.09 | -56% (2011) | crash | -77% (2009) | partly in cash |
| B097 | SAFE200 on Agriculture (DBA) | FAIL | 1.57 | -33% (2008) | crash | -40% (2009) | missed rally |
| B098 | VOLFILT on Nifty FMCG | FAIL | -0.92 | -33% (2015) | grind | -38% (2021) | partly in cash |
| B099 | SAFE200 on Russell 2000 (IWM) | FAIL | -0.31 | -38% (2021) | crash | -76% (2021) | partly in cash |
| B100 | FASTBACK on South Korea (EWY) | FAIL | 0.75 | -39% (2007) | crash | -100% (2009) | partly in cash |
| B101 | FASTBACK on Russell 2000 (IWM) | FAIL | -0.25 | -42% (2007) | crash | -53% (2021) | partly in cash |
| B102 | SAFE200 on Emerging markets (EEM) | FAIL | -0.32 | -39% (2010) | grind | -81% (2009) | partly in cash |
| B103 | VOLFILT on Nasdaq-100 (QQQ) | FAIL | 0.60 | -40% (2000) | crash | -54% (2003) | partly in cash |
| B104 | VOLFILT on China large caps (FXI) | FAIL | 0.15 | -47% (2021) | crash | -101% (2009) | partly in cash |
| B105 | FASTBACK on Nifty IT | FAIL | 1.47 | -34% (2011) | grind | -48% (2021) | partly in cash |
| B106 | VOLFILT on Taiwan (EWT) | FAIL | -0.87 | -34% (2002) | crash | -88% (2009) | partly in cash |
| Q001 | RSI2 on Malaysia (EWM) | FAIL | 1.08 | -18% (2008) | crash | -235% (1999) | missed rally |
| Q002 | TREND50 on Singapore (EWS) | FAIL | 0.16 | -64% (1999) | crash | -80% (1999) | partly in cash |
| Q003 | TREND100 on Nifty IT | FAIL | 1.45 | -32% (2015) | grind | -52% (2021) | partly in cash |
| Q004 | RSI2 on Turkey (TUR) | FAIL | -0.25 | -35% (2010) | crash | -180% (2010) | missed rally |
| Q005 | RSI2 on Nifty Consumption | FAIL | -1.76 | -14% (2014) | grind | -49% (2021) | missed rally |
| Q006 | TREND50 on Nifty Infrastructure | FAIL | 1.62 | -19% (2012) | crash | -55% (2021) | partly in cash |
| Q007 | TREND50 on US Financials (XLF) | FAIL | -1.53 | -66% (2000) | crash | -133% (2010) | partly in cash |
| Q008 | RSI2 on Netherlands (EWN) | FAIL | 2.74 | -12% (2006) | grind | -85% (2021) | missed rally |
| Q009 | TREND50 on Italy (EWI) | FAIL | -0.39 | -58% (2009) | crash | -81% (2010) | partly in cash |
| Q010 | RSI2 on Spain (EWP) | FAIL | 1.80 | -14% (1998) | volatile | -79% (2009) | missed rally |
| Q011 | RSI2 on US Health care (XLV) | FAIL | 1.48 | -17% (2015) | grind | -45% (2021) | missed rally |
| Q012 | TREND50 on Nifty PSU Bank | FAIL | 1.45 | -40% (2015) | crash | -65% (2017) | whipsaw |
| Q013 | TREND100 on Nifty Financial Services | FAIL | -0.20 | -23% (2015) | grind | -54% (2021) | partly in cash |
| Q015 | TREND50 on Nifty PSE | FAIL | 1.61 | -29% (2014) | crash | -45% (2021) | partly in cash |
| Q016 | RSI2 on Singapore (EWS) | FAIL | 2.49 | -26% (2012) | grind | -151% (1999) | missed rally |
| Q017 | RSI2 on Belgium (EWK) | FAIL | 0.83 | -22% (2014) | grind | -97% (2004) | missed rally |
| Q018 | RSI2 on US Consumer discretionary (XLY) | FAIL | 3.26 | -15% (2011) | volatile | -82% (2010) | missed rally |
| Q019 | TREND50 on US Materials (XLB) | FAIL | -1.61 | -39% (2007) | crash | -70% (2021) | partly in cash |
| Q021 | TREND100 on Nifty FMCG | FAIL | -1.17 | -26% (2018) | volatile | -36% (2021) | partly in cash |
| Q022 | TREND50 on Nifty Consumption | FAIL | 0.91 | -20% (2014) | whipsaw | -34% (2021) | partly in cash |
| Q023 | TREND100 on Nifty PSU Bank | FAIL | 0.91 | -52% (2017) | crash | -82% (2021) | partly in cash |
| Q024 | TREND50 on US Utilities (XLU) | FAIL | -1.53 | -33% (2000) | crash | -49% (2021) | partly in cash |
| Q025 | TREND50 on US Energy (XLE) | FAIL | -0.92 | -58% (1999) | grind | -78% (2021) | partly in cash |
| Q026 | TREND50 on US Consumer staples (XLP) | FAIL | -1.60 | -31% (2000) | crash | -38% (2021) | partly in cash |
| Q027 | TREND50 on Malaysia (EWM) | FAIL | 2.10 | -38% (2011) | grind | -99% (1999) | partly in cash |
| Q028 | TREND50 on Nifty Financial Services | FAIL | 1.33 | -19% (2015) | grind | -44% (2014) | partly in cash |
| Q029 | TREND50 on Nifty 500 | FAIL | 2.31 | -29% (2008) | crash | -60% (2009) | partly in cash |
| Q030 | TREND100 on Nifty Realty | FAIL | 2.21 | -34% (2014) | crash | -59% (2021) | partly in cash |
| Q031 | RSI2 on US Materials (XLB) | FAIL | -0.38 | -22% (2002) | grind | -99% (2021) | missed rally |
| Q032 | TREND100 on Nifty Infrastructure | FAIL | 0.64 | -26% (2014) | crash | -65% (2021) | partly in cash |
| Q033 | TREND100 on Nifty 500 | FAIL | 1.68 | -20% (2008) | crash | -49% (2021) | partly in cash |
| Q034 | RSI2 on Nifty PSE | FAIL | 0.05 | -10% (2021) | volatile | -122% (2024) | missed rally |
| Q035 | TREND50 on Thailand (THD) | FAIL | 0.09 | -32% (2021) | crash | -109% (2009) | partly in cash |
| Q036 | TREND100 on Nifty Next 50 | FAIL | 2.33 | -19% (2024) | whipsaw | -55% (2010) | partly in cash |
| Q037 | TREND50 on Nifty MNC | FAIL | 0.44 | -17% (2018) | volatile | -54% (2021) | whipsaw |
| Q038 | TREND100 on Nifty Pharma | FAIL | 0.85 | -22% (2024) | whipsaw | -46% (2021) | partly in cash |
| Q039 | RSI2 on Nifty Infrastructure | FAIL | 1.05 | -11% (2014) | grind | -75% (2021) | missed rally |
| Q040 | RSI2 on Poland (EPOL) | FAIL | 1.22 | -20% (2017) | grind | -73% (2023) | missed rally |
| Q041 | RSI2 on Nifty 500 | FAIL | -0.62 | -23% (2008) | crash | -115% (2010) | missed rally |
| Q042 | RSI2 on Thailand (THD) | FAIL | -0.35 | -28% (2009) | grind | -122% (2010) | missed rally |
| Q043 | TREND50 on Spain (EWP) | FAIL | -0.60 | -66% (2011) | crash | -61% (2013) | partly in cash |
| Q044 | RSI2 on Chile (ECH) | FAIL | 0.15 | -26% (2012) | crash | -95% (2009) | missed rally |
| Q045 | TREND50 on Switzerland (EWL) | FAIL | -1.40 | -55% (1999) | crash | -55% (2010) | partly in cash |
| Q047 | RSI2 on Indonesia (EIDO) | FAIL | 0.40 | -26% (2011) | grind | -88% (2021) | missed rally |
| Q048 | TREND50 on Europe (VGK) | FAIL | -0.73 | -45% (2009) | grind | -65% (2010) | partly in cash |
