# Why report (auto-generated 2026-12-19; 369 automated tests, 1 passed)

Descriptive only: this never changes a verdict or a rule. An event listed next to a drawdown was *happening at the time*; that is a hypothesis about the cause, not proof. Any idea from here must be tested as a new, pre-registered queue (`docs/rounds/auto-research.md`). Events come from the fixed list in `research/events.csv`.

## Patterns so far

- Strongest template so far: RSI2 (median t 1.07; the bars are 3.68 for queue 1, 3.78 for queue 2, 3.84 for queue 3 and 3.92 for queue 4).
- Asset class where timing works best: crypto (median t 1.42); worst: reit (median t -0.81).
- Most common reason to fail: timing edge (t-stat) (368 of 369 tests).
- 245 of 369 strategies cut the drawdown enough but had no real timing edge: they protect in crashes and give the gain back by missing rallies.
- Typical way strategies fall behind buy-and-hold: partly in cash (239 of 369).
- Event that hurt the most strategies: US credit downgrade and euro debt crisis (67 tests lost over 5% during it).
- In 98 of 369 tests the strategy's worst crash was deeper than just holding the asset.

### Pass rate and median timing t by template and asset class

| Template | bond | commodity | crypto | india | intl | reit | us |
|---|---|---|---|---|---|---|---|
| FASTBACK | 0/4 · t 0.1 | 0/5 · t 1.4 | 0/1 · t 2.0 | 0/9 · t 0.2 | 0/14 · t -0.1 | 0/1 · t -1.6 | 0/4 · t -0.3 |
| GOLDEN | 0/4 · t -0.2 | 0/5 · t 1.0 | 0/1 · t 1.4 | 0/9 · t -0.4 | 0/14 · t -0.3 | 0/1 · t -0.8 | 0/4 · t -0.1 |
| RSI2 | 0/4 · t 1.1 | 0/5 · t 0.7 | 0/1 · t 1.1 | 0/16 · t -0.2 | 1/30 · t 1.5 | 0/1 · t 0.5 | 0/12 · t 1.5 |
| SAFE200 | – | 0/5 · t 1.1 | 0/1 · t 1.4 | – | 0/14 · t -0.0 | 0/1 · t -0.8 | 0/4 · t -0.4 |
| TREND100 | – | – | – | 0/17 · t 0.8 | – | – | – |
| TREND200 | 0/4 · t -0.1 | 0/5 · t 1.0 | 0/1 · t 2.0 | 0/8 · t 0.3 | 0/14 · t -0.4 | 0/1 · t -1.0 | 0/3 · t -0.7 |
| TREND50 | 0/4 · t 0.4 | 0/5 · t 1.1 | – | 0/17 · t 1.3 | 0/30 · t -0.3 | 0/1 · t -1.9 | 0/13 · t -1.3 |
| TSMOM | 0/4 · t -0.2 | 0/5 · t 0.5 | 0/1 · t 2.3 | 0/9 · t 0.4 | 0/14 · t -0.3 | 0/1 · t -0.7 | 0/4 · t 0.0 |
| VOLFILT | 0/4 · t -0.4 | 0/5 · t 0.3 | 0/1 · t 0.6 | 0/9 · t -0.0 | 0/14 · t -0.2 | 0/1 · t -0.0 | 0/4 · t -0.5 |

### Why tests failed (a test can fail several criteria)

| Criterion | Failed |
|---|---|
| timing edge (t-stat) | 368 |
| 2022+ hold-out Sharpe | 257 |
| full-period Sharpe | 221 |
| drawdown cut | 123 |

### What the worst drawdowns looked like

| Kind | Tests |
|---|---|
| crash | 204 |
| grind | 104 |
| whipsaw | 34 |
| volatile | 27 |

### Events during which strategies lost the most (over 5%, inside their worst drawdown)

| Event | Tests |
|---|---|
| US credit downgrade and euro debt crisis | 67 |
| Global financial crisis | 66 |
| COVID-19 crash | 58 |
| Dot-com crash | 51 |
| China stock crash and yuan devaluation | 48 |
| Oil price collapse | 43 |
| Fed rate hikes and inflation shock | 42 |
| Euro debt crisis (Greece) and US flash crash | 38 |

## This week's tests (2026-12-19)

### A186 · RSI2 on Brazil (EWZ) → FAIL (t 1.59)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -30%** (2021-02-24 → 2022-06-23, 1.3 years): slow grind down: asset -10%, strategy -30%. Biggest losses during: Fed rate hikes and inflation shock (-26%).
- **Worst 12 months vs buy-and-hold (-185%)** (2008-11-21 → 2009-11-20): missed the rally: the asset rose +195% but the strategy was in cash 91% of the time (late re-entry after a sell signal). Fell furthest behind during: Lehman Brothers collapse (-31%), Global financial crisis (-28%).

### A187 · TSMOM on Australia (EWA) → FAIL (t -1.30)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -49%** (2011-04-28 → 2023-10-27, 12.5 years): slow grind down: asset +29%, strategy -49%. Biggest losses during: US credit downgrade and euro debt crisis (-24%), COVID-19 crash (-16%), Fed rate hikes and inflation shock (-12%).
- **Worst 12 months vs buy-and-hold (-115%)** (2008-11-21 → 2009-11-20): missed the rally: the asset rose +128% but the strategy was in cash 79% of the time (late re-entry after a sell signal). Fell furthest behind during: Lehman Brothers collapse (-25%).

### A188 · TSMOM on India MSCI (INDA) → FAIL (t -1.08)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -26%** (2015-03-03 → 2016-12-02, 1.8 years): slow grind down: asset -19%, strategy -26%. Biggest losses during: Oil price collapse (-14%), India demonetisation (-9%).
- **Worst 12 months vs buy-and-hold (-82%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +107%, strategy +25%. Fell furthest behind during: COVID-19 crash (-32%).

### A189 · GOLDEN on Dow 30 (DIA) → FAIL (t -0.78)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -39%** (2018-10-03 → 2020-03-23, 1.5 years): market crash: the asset fell -28%; the strategy lost -39%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: COVID-19 crash (-36%), Fed tightening and US-China trade war sell-off (-18%).
- **Worst 12 months vs buy-and-hold (-39%)** (2020-03-24 → 2021-03-23): whipsaw: 2 switches/yr; asset +78%, strategy +38%. Fell furthest behind during: COVID-19 crash (-20%).

### A190 · TREND200 on Oil (USO) → FAIL (t 0.46)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -76%** (2008-07-14 → 2020-12-11, 12.4 years): market crash: the asset fell -97%; the strategy lost -76%, so it protected a little. Biggest losses during: Global financial crisis (-25%), Fed tightening and US-China trade war sell-off (-13%), Oil price collapse (-9%), US credit downgrade and euro debt crisis (-5%).
- **Worst 12 months vs buy-and-hold (-120%)** (2020-04-29 → 2021-04-28): missed the rally: the asset rose +155% but the strategy was in cash 63% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-12%).

### Q057 · TREND100 on Nifty PSE → FAIL (t 0.60)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -30%** (2021-10-18 → 2022-10-11, 1.0 years): whipsaw: 27 switches/yr vs 13 normally, in a sideways market (asset -8%); false signals and costs piled up. Biggest losses during: Fed rate hikes and inflation shock (-15%).
- **Worst 12 months vs buy-and-hold (-38%)** (2020-03-25 → 2021-04-06): partly in cash during a rise: asset +55%, strategy +17%. Fell furthest behind during: COVID-19 crash (-21%).

### Q058 · TREND50 on US Tech (XLK) → FAIL (t 0.10)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -34%** (2000-03-27 → 2003-04-10, 3.0 years): market crash: the asset fell -77%; the strategy lost -33%, so it cushioned the fall. Biggest losses during: Dot-com crash (-28%).
- **Worst 12 months vs buy-and-hold (-69%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +88%, strategy +19%. Fell furthest behind during: COVID-19 crash (-32%).

### Q059 · TREND50 on South Africa (EZA) → FAIL (t -1.53)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -76%** (2007-10-31 → 2020-05-15, 12.5 years): market crash: the asset fell -31%; the strategy lost -76%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Global financial crisis (-44%), Fed tightening and US-China trade war sell-off (-12%), US credit downgrade and euro debt crisis (-12%), Euro debt crisis (Greece) and US flash crash (-9%), China stock crash and yuan devaluation (-7%).
- **Worst 12 months vs buy-and-hold (-106%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +122%, strategy +16%. Fell furthest behind during: Lehman Brothers collapse (-36%), Global financial crisis (-33%).

### Q060 · RSI2 on US Utilities (XLU) → FAIL (t 0.28)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -15%** (2021-02-18 → 2022-09-30, 1.6 years): slow grind down: asset +11%, strategy -15%. Biggest losses during: Fed rate hikes and inflation shock (-11%).
- **Worst 12 months vs buy-and-hold (-51%)** (2002-10-10 → 2003-10-09): missed the rally: the asset rose +51% but the strategy was in cash 96% of the time (late re-entry after a sell signal).

### Q061 · TREND100 on Nifty Energy → FAIL (t 0.02)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -39%** (2012-02-21 → 2014-01-24, 1.9 years): whipsaw: 35 switches/yr vs 13 normally, in a sideways market (asset -5%); false signals and costs piled up. Biggest losses during: Taper tantrum (Fed hints at slower bond buying) (-10%).
- **Worst 12 months vs buy-and-hold (-55%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +85%, strategy +30%. Fell furthest behind during: COVID-19 crash (-33%).

### Q062 · RSI2 on US Energy (XLE) → FAIL (t 1.30)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -24%** (2017-10-20 → 2021-03-23, 3.4 years): high volatility (38% vs 29% normally); asset -16%. Biggest losses during: US volatility shock (Volmageddon) (-11%), Fed tightening and US-China trade war sell-off (-8%).
- **Worst 12 months vs buy-and-hold (-128%)** (2020-03-19 → 2021-03-18): missed the rally: the asset rose +120% but the strategy was in cash 94% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-62%).

### Q063 · TREND50 on Nifty Next 50 → FAIL (t 2.22)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -32%** (2008-01-04 → 2009-03-24, 1.2 years): market crash: the asset fell -69%; the strategy lost -31%, so it cushioned the fall. Biggest losses during: Global financial crisis (-31%).
- **Worst 12 months vs buy-and-hold (-78%)** (2008-11-26 → 2009-12-11): partly in cash during a rise: asset +170%, strategy +92%. Fell furthest behind during: Global financial crisis (-10%).

### Q064 · RSI2 on US Consumer staples (XLP) → FAIL (t 1.81)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -11%** (2018-01-31 → 2018-12-24, 0.9 years): slow grind down: asset -14%, strategy -11%. Biggest losses during: Fed tightening and US-China trade war sell-off (-8%), US volatility shock (Volmageddon) (-7%).
- **Worst 12 months vs buy-and-hold (-43%)** (2020-03-24 → 2021-03-23): missed the rally: the asset rose +42% but the strategy was in cash 87% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-20%).

### Q065 · TREND50 on Netherlands (EWN) → FAIL (t -0.64)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -66%** (1999-01-06 → 2003-04-10, 4.3 years): market crash: the asset fell -52%; the strategy lost -66%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Dot-com crash (-40%).
- **Worst 12 months vs buy-and-hold (-75%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +98%, strategy +24%.

### Q066 · RSI2 on Nifty PSU Bank → FAIL (t -0.45)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -27%** (2021-07-13 → 2022-05-12, 0.8 years): whipsaw: 22 switches/yr vs 13 normally, in a sideways market (asset -3%); false signals and costs piled up. Biggest losses during: Fed rate hikes and inflation shock (-17%).
- **Worst 12 months vs buy-and-hold (-131%)** (2020-10-19 → 2021-11-09): missed the rally: the asset rose +139% but the strategy was in cash 87% of the time (late re-entry after a sell signal).

### Q067 · TREND50 on US Health care (XLV) → FAIL (t -1.47)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -40%** (2000-01-10 → 2009-01-20, 9.0 years): slow grind down: asset -6%, strategy -33%. Biggest losses during: Dot-com crash (-28%), Global financial crisis (-18%).
- **Worst 12 months vs buy-and-hold (-58%)** (2020-03-24 → 2021-03-23): partly in cash during a rise: asset +56%, strategy -2%. Fell furthest behind during: COVID-19 crash (-28%).

### Q068 · TREND50 on Sweden (EWD) → FAIL (t -0.70)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -57%** (2000-03-03 → 2003-03-28, 3.1 years): market crash: the asset fell -66%; the strategy lost -57%, so it protected a little. Biggest losses during: Dot-com crash (-49%).
- **Worst 12 months vs buy-and-hold (-108%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +116%, strategy +8%. Fell furthest behind during: Global financial crisis (-22%), Lehman Brothers collapse (-21%).

### Q070 · TREND100 on Nifty MNC → FAIL (t 0.91)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -18%** (2018-01-29 → 2019-10-04, 1.7 years): slow grind down: asset -12%, strategy -17%.
- **Worst 12 months vs buy-and-hold (-39%)** (2020-03-24 → 2021-04-05): partly in cash during a rise: asset +66%, strategy +28%. Fell furthest behind during: COVID-19 crash (-29%).

### Q071 · RSI2 on US Financials (XLF) → FAIL (t 1.89)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -12%** (2018-03-20 → 2020-02-28, 1.9 years): slow grind down: asset -4%, strategy -12%. Biggest losses during: COVID-19 crash (-11%).
- **Worst 12 months vs buy-and-hold (-134%)** (2009-03-09 → 2010-03-08): missed the rally: the asset rose +152% but the strategy was in cash 94% of the time (late re-entry after a sell signal).

### Q072 · RSI2 on Europe (VGK) → FAIL (t 0.96)

- **Failed on:** timing edge (t-stat), full-period Sharpe
- **Worst drawdown -13%** (2014-07-09 → 2018-05-29, 3.9 years): slow grind down: asset +7%, strategy -13%. Biggest losses during: China stock crash and yuan devaluation (-8%).
- **Worst 12 months vs buy-and-hold (-74%)** (2020-03-19 → 2021-03-18): missed the rally: the asset rose +75% but the strategy was in cash 93% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-25%).

### Q073 · TREND100 on Nifty Auto → FAIL (t 0.42)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -29%** (2021-02-08 → 2022-06-23, 1.4 years): whipsaw: 25 switches/yr vs 11 normally, in a sideways market (asset +6%); false signals and costs piled up. Biggest losses during: Fed rate hikes and inflation shock (-14%).
- **Worst 12 months vs buy-and-hold (-80%)** (2020-04-07 → 2021-04-16): partly in cash during a rise: asset +117%, strategy +37%. Fell furthest behind during: COVID-19 crash (-30%).

### Q074 · TREND100 on Nifty 50 → FAIL (t 1.10)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -16%** (2010-11-09 → 2011-11-11, 1.0 years): slow grind down: asset -18%, strategy -16%.
- **Worst 12 months vs buy-and-hold (-47%)** (2020-03-24 → 2021-03-26): partly in cash during a rise: asset +91%, strategy +43%. Fell furthest behind during: COVID-19 crash (-29%).

### Q075 · TREND100 on Nifty Metal → FAIL (t 1.65)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -33%** (2018-01-15 → 2020-06-29, 2.5 years): market crash: the asset fell -53%; the strategy lost -33%, so it protected a little. Biggest losses during: IL&FS default (India credit scare) (-7%).
- **Worst 12 months vs buy-and-hold (-80%)** (2020-03-25 → 2021-04-06): partly in cash during a rise: asset +185%, strategy +105%. Fell furthest behind during: COVID-19 crash (-23%).

### Q076 · RSI2 on France (EWQ) → FAIL (t 2.26)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -13%** (2018-02-06 → 2020-02-28, 2.1 years): slow grind down: asset -2%, strategy -10%. Biggest losses during: COVID-19 crash (-6%).
- **Worst 12 months vs buy-and-hold (-73%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +77% but the strategy was in cash 87% of the time (late re-entry after a sell signal).

### Q077 · TREND100 on Nifty Bank → FAIL (t 0.78)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -26%** (2008-08-11 → 2009-03-31, 0.6 years): market crash: the asset fell -36%; the strategy lost -22%, so it protected a little. Biggest losses during: Global financial crisis (-15%).
- **Worst 12 months vs buy-and-hold (-90%)** (2009-03-12 → 2010-03-25): partly in cash during a rise: asset +179%, strategy +89%.

### Q079 · TREND50 on Belgium (EWK) → FAIL (t 0.41)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -42%** (1999-01-05 → 2003-04-03, 4.2 years): market crash: the asset fell -52%; the strategy lost -41%, so it protected a little. Biggest losses during: Dot-com crash (-29%).
- **Worst 12 months vs buy-and-hold (-62%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +92%, strategy +30%. Fell furthest behind during: Lehman Brothers collapse (-11%).

### Q080 · RSI2 on US Tech (XLK) → FAIL (t 1.64)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -14%** (2010-05-10 → 2011-08-08, 1.2 years): slow grind down: asset +7%, strategy -10%. Biggest losses during: US credit downgrade and euro debt crisis (-11%).
- **Worst 12 months vs buy-and-hold (-86%)** (2020-03-24 → 2021-03-23): missed the rally: the asset rose +88% but the strategy was in cash 90% of the time (late re-entry after a sell signal). Fell furthest behind during: COVID-19 crash (-30%).

### Q081 · RSI2 on Italy (EWI) → FAIL (t 1.86)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -12%** (2014-03-17 → 2015-08-24, 1.4 years): slow grind down: asset -12%, strategy -9%. Biggest losses during: China stock crash and yuan devaluation (-6%).
- **Worst 12 months vs buy-and-hold (-88%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +91% but the strategy was in cash 86% of the time (late re-entry after a sell signal).

### Q082 · RSI2 on Nifty MNC → FAIL (t -0.51)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -12%** (2016-11-08 → 2016-11-21, 0.0 years): high volatility (24% vs 15% normally); asset -11%. Biggest losses during: India demonetisation (-11%).
- **Worst 12 months vs buy-and-hold (-78%)** (2014-02-14 → 2015-03-03): missed the rally: the asset rose +78% but the strategy was in cash 87% of the time (late re-entry after a sell signal).

### Q083 · TREND50 on France (EWQ) → FAIL (t -1.40)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe, drawdown cut
- **Worst drawdown -50%** (2009-10-15 → 2016-11-11, 7.1 years): slow grind down: asset +7%, strategy -49%. Biggest losses during: China stock crash and yuan devaluation (-11%), Euro debt crisis (Greece) and US flash crash (-6%).
- **Worst 12 months vs buy-and-hold (-56%)** (2009-03-10 → 2010-03-09): partly in cash during a rise: asset +77%, strategy +20%.

### Q084 · TREND50 on Turkey (TUR) → FAIL (t 1.13)

- **Failed on:** timing edge (t-stat)
- **Worst drawdown -47%** (2021-02-19 → 2022-03-21, 1.1 years): market crash: the asset fell -31%; the strategy lost -47%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: Fed rate hikes and inflation shock (-16%).
- **Worst 12 months vs buy-and-hold (-122%)** (2008-11-21 → 2009-11-20): partly in cash during a rise: asset +170%, strategy +48%. Fell furthest behind during: Lehman Brothers collapse (-41%), Global financial crisis (-30%).

### Q085 · TREND50 on Indonesia (EIDO) → FAIL (t -0.22)

- **Failed on:** timing edge (t-stat), full-period Sharpe, drawdown cut
- **Worst drawdown -57%** (2011-08-01 → 2020-05-15, 8.8 years): market crash: the asset fell -48%; the strategy lost -57%, so it lost MORE than just holding: it sold late and bought back late. Biggest losses during: US credit downgrade and euro debt crisis (-16%).
- **Worst 12 months vs buy-and-hold (-61%)** (2015-09-29 → 2016-09-27): partly in cash during a rise: asset +63%, strategy +2%. Fell furthest behind during: China stock crash and yuan devaluation (-38%).

### Q086 · RSI2 on Switzerland (EWL) → FAIL (t 0.98)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -14%** (2010-04-23 → 2012-05-18, 2.1 years): slow grind down: asset +3%, strategy -13%. Biggest losses during: Euro debt crisis (Greece) and US flash crash (-8%).
- **Worst 12 months vs buy-and-hold (-69%)** (2009-03-10 → 2010-03-09): missed the rally: the asset rose +77% but the strategy was in cash 94% of the time (late re-entry after a sell signal).

### Q087 · RSI2 on Nifty Next 50 → FAIL (t 0.99)

- **Failed on:** timing edge (t-stat), full-period Sharpe, 2022+ hold-out Sharpe
- **Worst drawdown -11%** (2022-12-19 → 2023-02-03, 0.1 years): slow grind down: asset -11%, strategy -10%. Biggest losses during: Adani-Hindenburg report (-8%).
- **Worst 12 months vs buy-and-hold (-181%)** (2009-03-12 → 2010-03-25): missed the rally: the asset rose +194% but the strategy was in cash 91% of the time (late re-entry after a sell signal).

### Q088 · TREND50 on Chile (ECH) → FAIL (t 1.20)

- **Failed on:** timing edge (t-stat), 2022+ hold-out Sharpe
- **Worst drawdown -37%** (2021-04-19 → 2023-06-01, 2.1 years): slow grind down: asset -9%, strategy -37%.
- **Worst 12 months vs buy-and-hold (-55%)** (2008-10-13 → 2009-10-12): partly in cash during a rise: asset +94%, strategy +39%. Fell furthest behind during: Global financial crisis (-20%), Lehman Brothers collapse (-16%).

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
| A091 | RSI2 on Canada (EWC) | FAIL | 1.74 | -31% (2007) | volatile | -102% (2010) | missed rally |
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
| A107 | RSI2 on South Korea (EWY) | FAIL | 1.73 | -22% (2011) | grind | -238% (2026) | missed rally |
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
| A176 | TSMOM on US 20y+ Treasuries (TLT) | FAIL | -0.32 | -31% (2020) | crash | -18% (2024) | missed rally |
| A177 | TSMOM on UK (EWU) | FAIL | 0.09 | -34% (2011) | whipsaw | -77% (2010) | missed rally |
| A178 | TSMOM on Nifty FMCG | FAIL | 0.38 | -21% (2015) | grind | -39% (2021) | partly in cash |
| A179 | TSMOM on Silver (SLV) | FAIL | 1.19 | -58% (2026) | crash | -79% (2009) | missed rally |
| A180 | GOLDEN on Silver (SLV) | FAIL | 0.99 | -58% (2011) | crash | -67% (2009) | partly in cash |
| A181 | TSMOM on Nifty Energy | FAIL | -1.44 | -32% (2018) | volatile | -78% (2021) | partly in cash |
| A182 | RSI2 on Dow 30 (DIA) | FAIL | 1.39 | -13% (2011) | volatile | -77% (2021) | missed rally |
| A183 | TSMOM on US corporate bonds (LQD) | FAIL | -0.44 | -18% (2020) | crash | -28% (2009) | missed rally |
| A184 | TREND50 on Nifty 50 | FAIL | 0.94 | -31% (2008) | crash | -71% (2009) | partly in cash |
| A185 | TREND200 on Nifty Realty | FAIL | 0.80 | -42% (2014) | crash | -59% (2021) | partly in cash |
| A186 | RSI2 on Brazil (EWZ) | FAIL | 1.59 | -30% (2021) | grind | -185% (2009) | missed rally |
| A187 | TSMOM on Australia (EWA) | FAIL | -1.30 | -49% (2011) | grind | -115% (2009) | missed rally |
| A188 | TSMOM on India MSCI (INDA) | FAIL | -1.08 | -26% (2015) | grind | -82% (2021) | partly in cash |
| A189 | GOLDEN on Dow 30 (DIA) | FAIL | -0.78 | -39% (2018) | crash | -39% (2021) | whipsaw |
| A190 | TREND200 on Oil (USO) | FAIL | 0.46 | -76% (2008) | crash | -120% (2021) | missed rally |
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
| Q016 | RSI2 on Singapore (EWS) | FAIL | 2.49 | -27% (2012) | grind | -151% (1999) | missed rally |
| Q017 | RSI2 on Belgium (EWK) | FAIL | 0.83 | -25% (2014) | grind | -97% (2004) | missed rally |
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
| Q044 | RSI2 on Chile (ECH) | FAIL | 0.15 | -26% (2012) | crash | -98% (2009) | missed rally |
| Q045 | TREND50 on Switzerland (EWL) | FAIL | -1.40 | -55% (1999) | crash | -55% (2010) | partly in cash |
| Q047 | RSI2 on Indonesia (EIDO) | FAIL | 0.40 | -26% (2011) | grind | -88% (2021) | missed rally |
| Q048 | TREND50 on Europe (VGK) | FAIL | -0.73 | -45% (2009) | grind | -65% (2010) | partly in cash |
| Q049 | RSI2 on Nifty Financial Services | FAIL | -0.29 | -41% (2020) | crash | -75% (2015) | missed rally |
| Q050 | TREND100 on Nifty Consumption | FAIL | 0.59 | -17% (2018) | grind | -41% (2021) | partly in cash |
| Q051 | TREND50 on US Consumer discretionary (XLY) | FAIL | -1.34 | -47% (2007) | crash | -83% (2009) | partly in cash |
| Q052 | RSI2 on South Africa (EZA) | FAIL | 1.10 | -29% (2012) | grind | -123% (2009) | missed rally |
| Q053 | TREND50 on Poland (EPOL) | FAIL | -0.05 | -49% (2010) | crash | -58% (2021) | whipsaw |
| Q054 | RSI2 on US Industrials (XLI) | FAIL | 1.45 | -19% (2011) | crash | -94% (2021) | missed rally |
| Q055 | RSI2 on Sweden (EWD) | FAIL | 2.46 | -15% (1998) | grind | -103% (2021) | missed rally |
| Q056 | TREND50 on US Industrials (XLI) | FAIL | -1.20 | -49% (1999) | crash | -70% (2010) | partly in cash |
| Q057 | TREND100 on Nifty PSE | FAIL | 0.60 | -30% (2021) | whipsaw | -38% (2021) | partly in cash |
| Q058 | TREND50 on US Tech (XLK) | FAIL | 0.10 | -34% (2000) | crash | -69% (2021) | partly in cash |
| Q059 | TREND50 on South Africa (EZA) | FAIL | -1.53 | -76% (2007) | crash | -106% (2009) | partly in cash |
| Q060 | RSI2 on US Utilities (XLU) | FAIL | 0.28 | -15% (2021) | grind | -51% (2003) | missed rally |
| Q061 | TREND100 on Nifty Energy | FAIL | 0.02 | -39% (2012) | whipsaw | -55% (2021) | partly in cash |
| Q062 | RSI2 on US Energy (XLE) | FAIL | 1.30 | -24% (2017) | volatile | -128% (2021) | missed rally |
| Q063 | TREND50 on Nifty Next 50 | FAIL | 2.22 | -32% (2008) | crash | -78% (2009) | partly in cash |
| Q064 | RSI2 on US Consumer staples (XLP) | FAIL | 1.81 | -11% (2018) | grind | -43% (2021) | missed rally |
| Q065 | TREND50 on Netherlands (EWN) | FAIL | -0.64 | -66% (1999) | crash | -75% (2010) | partly in cash |
| Q066 | RSI2 on Nifty PSU Bank | FAIL | -0.45 | -27% (2021) | whipsaw | -131% (2021) | missed rally |
| Q067 | TREND50 on US Health care (XLV) | FAIL | -1.47 | -40% (2000) | grind | -58% (2021) | partly in cash |
| Q068 | TREND50 on Sweden (EWD) | FAIL | -0.70 | -57% (2000) | crash | -108% (2009) | partly in cash |
| Q070 | TREND100 on Nifty MNC | FAIL | 0.91 | -18% (2018) | grind | -39% (2021) | partly in cash |
| Q071 | RSI2 on US Financials (XLF) | FAIL | 1.89 | -12% (2018) | grind | -134% (2010) | missed rally |
| Q072 | RSI2 on Europe (VGK) | FAIL | 0.96 | -13% (2014) | grind | -74% (2021) | missed rally |
| Q073 | TREND100 on Nifty Auto | FAIL | 0.42 | -29% (2021) | whipsaw | -80% (2021) | partly in cash |
| Q074 | TREND100 on Nifty 50 | FAIL | 1.10 | -16% (2010) | grind | -47% (2021) | partly in cash |
| Q075 | TREND100 on Nifty Metal | FAIL | 1.65 | -33% (2018) | crash | -80% (2021) | partly in cash |
| Q076 | RSI2 on France (EWQ) | FAIL | 2.26 | -13% (2018) | grind | -73% (2010) | missed rally |
| Q077 | TREND100 on Nifty Bank | FAIL | 0.78 | -26% (2008) | crash | -90% (2010) | partly in cash |
| Q079 | TREND50 on Belgium (EWK) | FAIL | 0.41 | -42% (1999) | crash | -62% (2009) | partly in cash |
| Q080 | RSI2 on US Tech (XLK) | FAIL | 1.64 | -14% (2010) | grind | -86% (2021) | missed rally |
| Q081 | RSI2 on Italy (EWI) | FAIL | 1.86 | -12% (2014) | grind | -88% (2010) | missed rally |
| Q082 | RSI2 on Nifty MNC | FAIL | -0.51 | -12% (2016) | volatile | -78% (2015) | missed rally |
| Q083 | TREND50 on France (EWQ) | FAIL | -1.40 | -50% (2009) | grind | -56% (2010) | partly in cash |
| Q084 | TREND50 on Turkey (TUR) | FAIL | 1.13 | -47% (2021) | crash | -122% (2009) | partly in cash |
| Q085 | TREND50 on Indonesia (EIDO) | FAIL | -0.22 | -57% (2011) | crash | -61% (2016) | partly in cash |
| Q086 | RSI2 on Switzerland (EWL) | FAIL | 0.98 | -14% (2010) | grind | -69% (2010) | missed rally |
| Q087 | RSI2 on Nifty Next 50 | FAIL | 0.99 | -11% (2022) | grind | -181% (2010) | missed rally |
| Q088 | TREND50 on Chile (ECH) | FAIL | 1.20 | -37% (2021) | grind | -55% (2009) | partly in cash |
