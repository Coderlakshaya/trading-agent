# Research log (auto-generated 2026-12-16 from registry.csv and mistakes.csv; edit those, not this file)

## Scoreboard

- **Tests run:** 238 pre-registered tests in 10 rounds
- **Passed:** 7 (3%): U1 Multi-asset trend (Faber GTAA-5), U4 RSI(2) dip-buying on SPY, C1 Bitcoin 50-day trend, G2 Nifty 80 + gold 20 (INR), T1 Nasdaq-100 200-day trend, D2 Permanent Portfolio (25% SPY/TLT/GLD/cash), A106 RSI2 on UK (EWU)
- **Watch list (post-hoc or near miss, NOT passes):** A Low-volatility 30, U6 Turn-of-month (India), C3 Ethereum 50-day trend, D1 Risk parity SPY/TLT/GLD
- **Bar for the next test:** with 238 tests done, a new single test should clear t > 3.71 (Bonferroni, 5%). At 100 tests that's t > 3.48; at 1,000, t > 4.06; at 100,000, t > 5.03.
  Testing more ideas is fine, but the bar must rise. Otherwise luck starts producing "winners".

## What worked and what didn't, by idea family

| Family | Pass | Fail |
|---|---|---|
| trend | 3 | 114 |
| allocation | 2 | 2 |
| mean reversion | 2 | 27 |
| calendar | 0 | 2 |
| cross-sectional momentum | 0 | 2 |
| low volatility | 0 | 1 |
| low-vol | 0 | 1 |
| low-vol+timing | 0 | 1 |
| machine learning | 0 | 3 |
| momentum | 0 | 25 |
| risk management | 0 | 1 |
| timing | 0 | 1 |
| trend + safe haven | 0 | 19 |
| trend + volatility | 0 | 31 |
| trend/breakout | 0 | 1 |

## Every test

| ID | Round | Date | Name | Market | Result | Verdict | Status | Lesson |
|---|---|---|---|---|---|---|---|---|
| V1 | 1 | 2026-12-12 | Trend breakout on NSE large caps | India stocks | Biased list +0.45R/trade; point-in-time list +0.18R, hold-out CAGR 0.7% vs Nifty 9.5% | FAIL | rejected | About two-thirds of the apparent edge was survivorship bias. Always use point-in-time membership. |
| V2 | 1b | 2026-12-12 | 12-1 momentum, top 20 | India stocks | Hold-out 6.4% vs EW 12.4%; excess t -0.47; even at zero cost t -0.02; turnover 587%/yr | FAIL | rejected | No momentum premium in Nifty 100 over 2016-26, and turnover costs make it worse. |
| A | 2 | 2026-12-12 | Low-volatility 30 | India stocks | 13.8% vs EW 13.4%, DD -28% vs -40%, Sharpe 1.08; excess t -0.26 | FAIL | watch | Post-hoc: same return with smaller drawdown. Already investable through a Nifty100 Low Vol 30 ETF, no agent needed. |
| B | 2 | 2026-12-12 | Timed Nifty (trend filter) | India index | 9.0% vs 13.1% CAGR; hold-out DD only 2-4 pts better | FAIL | rejected | Sitting in cash through V-shaped rebounds (2019, 2020) is expensive. |
| C | 2 | 2026-12-12 | Low-vol + timing | India stocks | 8.4% CAGR; hold-out DD -12.2% vs -16% | FAIL | rejected | Combining two failed ideas does not make a winner. |
| U1 | 3 | 2026-12-12 | Multi-asset trend (Faber GTAA-5) | US multi-asset | CAGR 4.8% vs 5.8%; MaxDD -14.5% vs -47%; hold-out DD -7.4% vs -18.3% | **PASS** | paper trading | A risk reducer, not a return booster. Wins slow bear markets and lags bull years. |
| U2 | 3 | 2026-12-12 | Dual momentum (GEM) | US | 8.6% vs 10.9%; t -1.25 | FAIL | rejected | Famous backtests rely on a lucky lookback. |
| U3 | 3 | 2026-12-12 | Sector momentum top 3 | US sectors | Hold-out 13.2% vs 9.6%, but full t 0.21 | FAIL | rejected | A good recent stretch can be luck. Judge on the full period plus the hold-out. |
| U4 | 3 | 2026-12-12 | RSI(2) dip-buying on SPY | US index | 268 trades, 73% wins, +0.49%/trade, t 4.83; hold-out +0.23%; verified on TradingView | **PASS** | paper trading | A real edge but shrinking over time. Its worst trades come from sudden crashes. |
| U5 | 3 | 2026-12-12 | Turn-of-month (US) | US index | t 1.38 | FAIL | rejected | The famous calendar effect has faded. |
| U6 | 3 | 2026-12-12 | Turn-of-month (India) | India index | 0.130%/day vs 0.021%, t 2.32; hold-out positive | FAIL | watch | Near miss. Re-test only with new data, never by tweaking it. |
| C1 | 4 | 2026-12-12 | Bitcoin 50-day trend | Crypto | Sharpe 1.41 vs 1.01; MaxDD -58% vs -83%; t 3.24; verified on TradingView | **PASS** | paper trading | Indian 30% crypto tax (no loss set-off) erases the return edge; only the smaller drawdown is left. |
| C2 | 4 | 2026-12-12 | Bitcoin weekly momentum | Crypto | t 1.25 | FAIL | rejected | A published RFS result did not hold up out of sample. |
| G1 | 4 | 2026-12-12 | Gold 10-month trend | Gold | Cut hold-out DD but lower MAR and CAGR | FAIL | rejected | Gold's long trends make timing costly. |
| G2 | 4 | 2026-12-12 | Nifty 80 + gold 20 (INR) | India + gold | 14.2% vs 14.1%; MaxDD -29% vs -38%; Sharpe 1.01 vs 0.85; correlation -0.03 | **PASS** | paper trading | Diversification is the one free lunch: same return, smaller crashes. |
| M1 | 5 | 2026-12-13 | ML next-day Nifty | India index | Accuracy 53.0% vs 53.5% base; t 1.00; CAGR 7.0% vs 12.8% | FAIL | rejected | The high-confidence variant looked great only because of cash yield and the overnight gap. |
| M2 | 5 | 2026-12-13 | ML next-day Bank Nifty | India index | Accuracy 51.4% vs 52.9%; t -0.65; CAGR 4.4% vs 14.2% | FAIL | rejected | Worse than a coin flip after costs. |
| M3 | 5 | 2026-12-13 | ML monthly stock ranking | India stocks | Excess -0.35%/month, t -0.95 (re-run once after a data bug) | FAIL | rejected | Feature-calendar misalignment silently dropped data. Check feature coverage before trusting a run. |
| I1 | 6 | 2026-12-13 | RSI(2) dip-buying on Nifty | India index | 154 trades, 62% wins, +0.11%/trade, t 0.81; hold-out +0.09%; negative with tripled costs | FAIL | rejected | U4's US edge doesn't carry to India. An edge in one market is not a law of nature. |
| I2 | 6 | 2026-12-13 | Volatility-managed Nifty | India index | xSharpe 0.43 vs 0.55; hold-out 0.32 vs 0.36; DD -31.6% vs -38.3% | FAIL | rejected | A famous J. Finance result failed out of sample here, matching Cederburg 2020. |
| I3 | 6 | 2026-12-13 | India multi-asset trend (Nifty/gold/S&P in INR) | India + global | MAR 0.91 vs 0.73, but CAGR 12.2% vs 16.3%, hold-out DD no better | FAIL | rejected | Post-hoc: the plain EW-3 mix beat Nifty alone (16.3%, DD -22% vs -38%). Diversification helps; the trend filter adds nothing. INR depreciation flatters it. |
| C3 | 6 | 2026-12-13 | Ethereum 50-day trend | Crypto | t 2.63; xSharpe 0.95 vs 0.48; hold-out 0.66 vs 0.01; DD -60% vs -94% | FAIL | watch | Near miss under the rising bar. Re-test only on new data. Weaker at other MA lengths than C1. |
| T1 | 7 | 2026-12-13 | Nasdaq-100 200-day trend | US index | CAGR 7.7% vs 8.2%; DD -56% vs -83%; xSharpe 0.41 vs 0.36; hold-out DD -19% vs -35% | **PASS** | pass (fragile) | Passes only because the test starts at the 2000 peak; from 2003 it lags QQQ (10.8% vs 15.5%). Crash insurance with a real cost. |
| T2 | 7 | 2026-12-13 | Oil + silver 10-month trend | Commodities | MAR 0.13 vs 0.03; xSharpe 0.33 vs 0.18; hold-out DD -30.3% vs -31.9% | FAIL | rejected | Trend cut the 2008-20 commodity crashes but not the 2022+ drawdown. |
| D1 | 7 | 2026-12-13 | Risk parity SPY/TLT/GLD | US multi-asset | xSharpe 0.77 vs 0.59; MAR 0.39 vs 0.25; hold-out DD -21.8% vs -26.8% | FAIL | watch | Missed the hold-out bar by a hair. Diversification helps again. |
| D2 | 7 | 2026-12-13 | Permanent Portfolio (25% SPY/TLT/GLD/cash) | US multi-asset | xSharpe 0.70 vs 0.59; DD -16.9% vs -31.4%; hold-out DD -16.1% vs -26.8%; CAGR 6.9% vs 8.0% | **PASS** | paper trading | Robust: the monthly-rebalance variant also passes. Half the drawdown of 60/40 for about 1 point less return. Gold and cash saved 2022. |
| P1 | 8 | 2026-12-13 | India Permanent Portfolio (Nifty/G-sec/gold/cash 25% each) | India multi-asset | xSharpe 0.72 vs 0.56; MAR 1.98 vs 0.64; DD -4.8% vs -17.1%; CAGR 9.4% vs 10.9%; hold-out DD -4.8% vs -8.8% (4 pts) | FAIL | watch (paper tracking) | Tiny drawdowns in every period, for about 3.5 pts less return than Nifty. Failed only the absolute 5-point bar (see E10). |
| A001 | auto | 2026-12-14 | GOLDEN on Nifty Realty | Nifty Realty | t 0.22; xSharpe 0.21 vs 0.24; hold-out 0.28 vs 0.45; DD -49% vs -59%; CAGR 8.1% vs 8.6% | FAIL | rejected |  |
| A002 | auto | 2026-12-14 | GOLDEN on Nifty Bank | Nifty Bank | t -1.12; xSharpe 0.26 vs 0.46; hold-out 0.21 vs 0.49; DD -43% vs -50%; CAGR 8.8% vs 15.2% | FAIL | rejected |  |
| A003 | auto | 2026-12-14 | RSI2 on Nifty Bank | Nifty Bank | t -0.82; xSharpe -0.18 vs 0.46; hold-out -0.58 vs 0.49; DD -44% vs -50%; CAGR 3.2% vs 15.2% | FAIL | rejected |  |
| A004 | auto | 2026-12-14 | TREND200 on Bitcoin | Bitcoin | t 2.04; xSharpe 1.10 vs 0.98; hold-out 0.75 vs 0.19; DD -70% vs -83%; CAGR 57.8% vs 56.4% | FAIL | rejected |  |
| A005 | auto | 2026-12-14 | TREND200 on UK (EWU) | UK (EWU) | t -0.47; xSharpe 0.15 vs 0.24; hold-out 0.22 vs 0.46; DD -42% vs -64%; CAGR 3.4% vs 5.3% | FAIL | rejected |  |
| A006 | auto | 2026-12-14 | TREND200 on Australia (EWA) | Australia (EWA) | t -0.96; xSharpe 0.15 vs 0.31; hold-out -0.27 vs 0.17; DD -50% vs -67%; CAGR 3.5% vs 7.3% | FAIL | rejected |  |
| A007 | auto | 2026-12-14 | TREND200 on Dow 30 (DIA) | Dow 30 (DIA) | t -1.81; xSharpe 0.14 vs 0.43; hold-out -0.05 vs 0.33; DD -52% vs -52%; CAGR 3.1% vs 8.6% | FAIL | rejected |  |
| A008 | auto | 2026-12-14 | TSMOM on Developed ex-US (EFA) | Developed ex-US (EFA) | t -0.49; xSharpe 0.27 vs 0.37; hold-out 0.13 vs 0.29; DD -36% vs -61%; CAGR 4.5% vs 7.4% | FAIL | rejected |  |
| A010 | auto | 2026-12-14 | TSMOM on Hong Kong (EWH) | Hong Kong (EWH) | t -0.08; xSharpe 0.20 vs 0.22; hold-out 0.42 vs 0.04; DD -46% vs -66%; CAGR 4.3% vs 4.7% | FAIL | rejected |  |
| A011 | auto | 2026-12-14 | GOLDEN on Gold (GLD) | Gold (GLD) | t 0.76; xSharpe 0.52 vs 0.52; hold-out 0.56 vs 0.61; DD -35% vs -46%; CAGR 8.7% vs 10.1% | FAIL | rejected |  |
| A012 | auto | 2026-12-14 | GOLDEN on Nifty Pharma | Nifty Pharma | t 0.90; xSharpe 0.53 vs 0.49; hold-out 0.94 vs 0.75; DD -36% vs -53%; CAGR 12.9% vs 13.7% | FAIL | rejected |  |
| A013 | auto | 2026-12-14 | GOLDEN on US corporate bonds (LQD) | US corporate bonds (LQD) | t -0.73; xSharpe 0.18 vs 0.29; hold-out -0.57 vs -0.51; DD -22% vs -25%; CAGR 2.7% vs 3.9% | FAIL | rejected |  |
| A014 | auto | 2026-12-14 | TREND50 on India MSCI (INDA) | India MSCI (INDA) | t -0.46; xSharpe 0.14 vs 0.33; hold-out -0.13 vs 0.03; DD -28% vs -45%; CAGR 2.7% vs 6.6% | FAIL | rejected |  |
| A015 | auto | 2026-12-14 | GOLDEN on China large caps (FXI) | China large caps (FXI) | t 0.52; xSharpe 0.30 vs 0.24; hold-out 0.10 vs -0.00; DD -43% vs -73%; CAGR 6.0% vs 4.4% | FAIL | rejected |  |
| A016 | auto | 2026-12-14 | TREND50 on Taiwan (EWT) | Taiwan (EWT) | t 0.41; xSharpe 0.32 vs 0.31; hold-out 0.56 vs 0.40; DD -37% vs -63%; CAGR 6.1% vs 6.8% | FAIL | rejected |  |
| A017 | auto | 2026-12-14 | TREND200 on Hong Kong (EWH) | Hong Kong (EWH) | t 0.06; xSharpe 0.20 vs 0.21; hold-out -0.12 vs 0.02; DD -41% vs -66%; CAGR 4.2% vs 4.3% | FAIL | rejected |  |
| A018 | auto | 2026-12-14 | TSMOM on US 7-10y Treasuries (IEF) | US 7-10y Treasuries (IEF) | t 1.36; xSharpe 0.36 vs 0.26; hold-out -0.52 vs -0.64; DD -10% vs -24%; CAGR 3.7% vs 3.4% | FAIL | rejected |  |
| A019 | auto | 2026-12-14 | TREND50 on Brazil (EWZ) | Brazil (EWZ) | t 0.84; xSharpe 0.34 vs 0.29; hold-out -0.10 vs 0.27; DD -48% vs -77%; CAGR 7.4% vs 5.7% | FAIL | rejected |  |
| A020 | auto | 2026-12-14 | TSMOM on Russell 2000 (IWM) | Russell 2000 (IWM) | t -0.21; xSharpe 0.33 vs 0.37; hold-out 0.01 vs 0.13; DD -27% vs -59%; CAGR 6.0% vs 8.1% | FAIL | rejected |  |
| A021 | auto | 2026-12-14 | TREND200 on US high yield (HYG) | US high yield (HYG) | t 0.03; xSharpe 0.47 vs 0.37; hold-out -0.13 vs -0.09; DD -11% vs -34%; CAGR 4.0% vs 5.0% | FAIL | rejected |  |
| A022 | auto | 2026-12-14 | RSI2 on Japan (EWJ) | Japan (EWJ) | t 1.70; xSharpe 0.25 vs 0.16; hold-out 0.19 vs 0.27; DD -17% vs -59%; CAGR 3.8% vs 3.2% | FAIL | rejected |  |
| A023 | auto | 2026-12-14 | TSMOM on US real estate (VNQ) | US real estate (VNQ) | t -0.72; xSharpe 0.21 vs 0.31; hold-out -0.15 vs -0.13; DD -42% vs -73%; CAGR 3.9% vs 6.7% | FAIL | rejected |  |
| A024 | auto | 2026-12-14 | GOLDEN on Nifty Energy | Nifty Energy | t -0.66; xSharpe 0.18 vs 0.36; hold-out 0.36 vs 0.33; DD -33% vs -41%; CAGR 7.4% vs 11.5% | FAIL | rejected |  |
| A025 | auto | 2026-12-14 | TSMOM on US high yield (HYG) | US high yield (HYG) | t -0.06; xSharpe 0.49 vs 0.37; hold-out 0.03 vs -0.09; DD -9% vs -34%; CAGR 4.2% vs 5.0% | FAIL | rejected |  |
| A026 | auto | 2026-12-14 | TREND200 on Nifty Metal | Nifty Metal | t 2.11; xSharpe 0.62 vs 0.30; hold-out 0.45 vs 0.52; DD -25% vs -64%; CAGR 16.8% vs 10.4% | FAIL | rejected |  |
| A027 | auto | 2026-12-14 | GOLDEN on Bitcoin | Bitcoin | t 1.42; xSharpe 0.93 vs 0.98; hold-out 0.10 vs 0.18; DD -68% vs -83%; CAGR 46.5% vs 56.1% | FAIL | rejected |  |
| A028 | auto | 2026-12-14 | TREND200 on Nifty Pharma | Nifty Pharma | t 0.72; xSharpe 0.49 vs 0.49; hold-out 0.57 vs 0.75; DD -35% vs -53%; CAGR 12.0% vs 13.7% | FAIL | rejected |  |
| A029 | auto | 2026-12-14 | TREND200 on China large caps (FXI) | China large caps (FXI) | t -0.04; xSharpe 0.19 vs 0.24; hold-out -0.02 vs -0.01; DD -62% vs -73%; CAGR 3.5% vs 4.3% | FAIL | rejected |  |
| A030 | auto | 2026-12-14 | TREND50 on Dow 30 (DIA) | Dow 30 (DIA) | t -1.01; xSharpe 0.21 vs 0.41; hold-out 0.02 vs 0.31; DD -33% vs -52%; CAGR 3.9% vs 8.4% | FAIL | rejected |  |
| A031 | auto | 2026-12-15 | TSMOM on Bitcoin | Bitcoin | t 2.27; xSharpe 1.16 vs 0.99; hold-out 0.57 vs 0.17; DD -70% vs -83%; CAGR 67.5% vs 57.4% | FAIL | rejected |  |
| A032 | auto | 2026-12-15 | RSI2 on Russell 2000 (IWM) | Russell 2000 (IWM) | t 1.52; xSharpe 0.32 vs 0.38; hold-out 0.25 vs 0.12; DD -19% vs -59%; CAGR 4.0% vs 8.3% | FAIL | rejected |  |
| A033 | auto | 2026-12-15 | TREND50 on Silver (SLV) | Silver (SLV) | t 1.01; xSharpe 0.32 vs 0.30; hold-out 0.32 vs 0.41; DD -54% vs -76%; CAGR 6.7% vs 6.3% | FAIL | rejected |  |
| A034 | auto | 2026-12-15 | RSI2 on Australia (EWA) | Australia (EWA) | t 1.55; xSharpe 0.29 vs 0.31; hold-out 0.19 vs 0.12; DD -21% vs -67%; CAGR 4.4% vs 7.1% | FAIL | rejected |  |
| A035 | auto | 2026-12-15 | TREND200 on Germany (EWG) | Germany (EWG) | t 0.26; xSharpe 0.29 vs 0.27; hold-out 0.30 vs 0.20; DD -50% vs -68%; CAGR 5.7% vs 5.9% | FAIL | rejected |  |
| B001 | auto2 | 2026-12-15 | FASTBACK on Nifty Auto | Nifty Auto | t 0.22; xSharpe 0.48 vs 0.48; hold-out 0.61 vs 0.85; DD -27% vs -62%; CAGR 12.7% vs 14.5% | FAIL | rejected |  |
| B003 | auto2 | 2026-12-15 | FASTBACK on Silver (SLV) | Silver (SLV) | t 1.77; xSharpe 0.43 vs 0.28; hold-out 0.42 vs 0.41; DD -49% vs -76%; CAGR 9.9% vs 5.4% | FAIL | rejected |  |
| B004 | auto2 | 2026-12-15 | FASTBACK on Bitcoin | Bitcoin | t 2.00; xSharpe 1.12 vs 0.97; hold-out 0.47 vs 0.17; DD -79% vs -83%; CAGR 62.4% vs 55.6% | FAIL | rejected |  |
| A036 | auto | 2026-12-15 | GOLDEN on US 20y+ Treasuries (TLT) | US 20y+ Treasuries (TLT) | t -0.11; xSharpe 0.10 vs 0.15; hold-out -0.73 vs -0.71; DD -27% vs -48%; CAGR 2.2% vs 2.9% | FAIL | rejected |  |
| A037 | auto | 2026-12-15 | TREND50 on China large caps (FXI) | China large caps (FXI) | t 0.23; xSharpe 0.21 vs 0.24; hold-out -0.13 vs -0.03; DD -41% vs -73%; CAGR 4.1% vs 4.6% | FAIL | rejected |  |
| A038 | auto | 2026-12-15 | TREND50 on Developed ex-US (EFA) | Developed ex-US (EFA) | t -0.12; xSharpe 0.25 vs 0.32; hold-out -0.07 vs 0.26; DD -28% vs -61%; CAGR 4.1% vs 6.4% | FAIL | rejected |  |
| A039 | auto | 2026-12-15 | GOLDEN on Mexico (EWW) | Mexico (EWW) | t -1.10; xSharpe 0.15 vs 0.35; hold-out 0.06 vs 0.34; DD -76% vs -65%; CAGR 3.3% vs 8.5% | FAIL | rejected |  |
| A040 | auto | 2026-12-15 | GOLDEN on Nifty IT | Nifty IT | t -0.28; xSharpe 0.28 vs 0.38; hold-out -0.61 vs -0.25; DD -36% vs -52%; CAGR 9.2% vs 12.5% | FAIL | rejected |  |
| A041 | auto | 2026-12-15 | TREND50 on Japan (EWJ) | Japan (EWJ) | t -0.21; xSharpe 0.01 vs 0.12; hold-out 0.22 vs 0.26; DD -34% vs -59%; CAGR 1.5% vs 2.5% | FAIL | rejected |  |
| A042 | auto | 2026-12-15 | TREND50 on Emerging markets (EEM) | Emerging markets (EEM) | t -0.46; xSharpe 0.23 vs 0.37; hold-out 0.10 vs 0.13; DD -49% vs -66%; CAGR 4.2% vs 8.3% | FAIL | rejected |  |
| A043 | auto | 2026-12-15 | TREND200 on Emerging markets (EEM) | Emerging markets (EEM) | t -0.40; xSharpe 0.22 vs 0.31; hold-out 0.31 vs 0.13; DD -45% vs -66%; CAGR 4.1% vs 6.8% | FAIL | rejected |  |
| A044 | auto | 2026-12-15 | RSI2 on Nifty Pharma | Nifty Pharma | t -0.10; xSharpe -0.10 vs 0.50; hold-out -0.09 vs 0.78; DD -13% vs -53%; CAGR 4.9% vs 13.9% | FAIL | rejected |  |
| A045 | auto | 2026-12-15 | TREND200 on Brazil (EWZ) | Brazil (EWZ) | t 0.15; xSharpe 0.29 vs 0.31; hold-out -0.34 vs 0.25; DD -59% vs -77%; CAGR 6.0% vs 6.4% | FAIL | rejected |  |
| A046 | auto | 2026-12-15 | RSI2 on US 20y+ Treasuries (TLT) | US 20y+ Treasuries (TLT) | t 0.97; xSharpe 0.10 vs 0.15; hold-out -0.36 vs -0.71; DD -11% vs -48%; CAGR 2.1% vs 2.9% | FAIL | rejected |  |
| A047 | auto | 2026-12-15 | TREND50 on UK (EWU) | UK (EWU) | t -2.74; xSharpe -0.26 vs 0.26; hold-out -0.43 vs 0.42; DD -72% vs -64%; CAGR -2.2% vs 5.8% | FAIL | rejected |  |
| A048 | auto | 2026-12-15 | TREND50 on Gold (GLD) | Gold (GLD) | t 0.29; xSharpe 0.35 vs 0.51; hold-out 0.85 vs 0.61; DD -41% vs -46%; CAGR 5.9% vs 10.0% | FAIL | rejected |  |
| A049 | auto | 2026-12-15 | TSMOM on Taiwan (EWT) | Taiwan (EWT) | t -1.06; xSharpe 0.18 vs 0.37; hold-out 0.37 vs 0.31; DD -61% vs -63%; CAGR 3.4% vs 8.6% | FAIL | rejected |  |
| A051 | auto | 2026-12-15 | TREND200 on Agriculture (DBA) | Agriculture (DBA) | t 1.48; xSharpe 0.20 vs 0.01; hold-out 0.34 vs 0.36; DD -38% vs -68%; CAGR 3.1% vs 0.3% | FAIL | rejected |  |
| A052 | auto | 2026-12-15 | TREND200 on Mexico (EWW) | Mexico (EWW) | t -0.65; xSharpe 0.21 vs 0.35; hold-out 0.23 vs 0.34; DD -59% vs -65%; CAGR 4.4% vs 8.5% | FAIL | rejected |  |
| A053 | auto | 2026-12-15 | TREND50 on Russell 2000 (IWM) | Russell 2000 (IWM) | t -0.90; xSharpe 0.14 vs 0.35; hold-out -0.03 vs 0.13; DD -41% vs -59%; CAGR 2.9% vs 7.7% | FAIL | rejected |  |
| A054 | auto | 2026-12-15 | TREND50 on US 20y+ Treasuries (TLT) | US 20y+ Treasuries (TLT) | t -0.80; xSharpe -0.08 vs 0.17; hold-out -0.88 vs -0.71; DD -35% vs -48%; CAGR 0.3% vs 3.1% | FAIL | rejected |  |
| A055 | auto | 2026-12-15 | RSI2 on Bitcoin | Bitcoin | t 1.10; xSharpe 0.42 vs 0.97; hold-out 0.71 vs 0.17; DD -33% vs -83%; CAGR 10.3% vs 55.7% | FAIL | rejected |  |
| A056 | auto | 2026-12-15 | GOLDEN on Commodities (DBC) | Commodities (DBC) | t 1.33; xSharpe 0.28 vs 0.11; hold-out 0.33 vs 0.37; DD -45% vs -76%; CAGR 4.7% vs 1.9% | FAIL | rejected |  |
| A057 | auto | 2026-12-15 | RSI2 on India MSCI (INDA) | India MSCI (INDA) | t 0.88; xSharpe 0.23 vs 0.33; hold-out -0.20 vs 0.03; DD -13% vs -45%; CAGR 3.0% vs 6.8% | FAIL | rejected |  |
| A059 | auto | 2026-12-15 | TREND200 on India MSCI (INDA) | India MSCI (INDA) | t -0.86; xSharpe 0.09 vs 0.33; hold-out -0.23 vs 0.03; DD -30% vs -45%; CAGR 2.1% vs 6.8% | FAIL | rejected |  |
| A060 | auto | 2026-12-15 | TSMOM on Agriculture (DBA) | Agriculture (DBA) | t 0.46; xSharpe 0.00 vs -0.04; hold-out 0.20 vs 0.36; DD -44% vs -68%; CAGR 0.7% vs -0.6% | FAIL | rejected |  |
| B005 | auto2 | 2026-12-15 | SAFE200 on Australia (EWA) | Australia (EWA) | t -0.10; xSharpe 0.41 vs 0.40; hold-out -0.40 vs 0.12; DD -46% vs -67%; CAGR 7.4% vs 9.1% | FAIL | rejected |  |
| B006 | auto2 | 2026-12-15 | FASTBACK on US high yield (HYG) | US high yield (HYG) | t 0.34; xSharpe 0.51 vs 0.37; hold-out -0.27 vs -0.09; DD -15% vs -34%; CAGR 4.7% vs 4.9% | FAIL | rejected |  |
| B007 | auto2 | 2026-12-15 | SAFE200 on Developed ex-US (EFA) | Developed ex-US (EFA) | t 0.32; xSharpe 0.44 vs 0.35; hold-out 0.17 vs 0.26; DD -26% vs -61%; CAGR 7.0% vs 7.0% | FAIL | rejected |  |
| B008 | auto2 | 2026-12-15 | FASTBACK on China large caps (FXI) | China large caps (FXI) | t -0.23; xSharpe 0.16 vs 0.24; hold-out -0.05 vs -0.03; DD -64% vs -73%; CAGR 2.9% vs 4.2% | FAIL | rejected |  |
| B009 | auto2 | 2026-12-15 | FASTBACK on Australia (EWA) | Australia (EWA) | t -0.14; xSharpe 0.29 vs 0.31; hold-out -0.06 vs 0.12; DD -41% vs -67%; CAGR 6.0% vs 7.1% | FAIL | rejected |  |
| B010 | auto2 | 2026-12-15 | FASTBACK on Nifty Realty | Nifty Realty | t 1.63; xSharpe 0.44 vs 0.25; hold-out 0.52 vs 0.45; DD -49% vs -59%; CAGR 14.1% vs 8.6% | FAIL | rejected |  |
| B011 | auto2 | 2026-12-15 | FASTBACK on Commodities (DBC) | Commodities (DBC) | t 1.89; xSharpe 0.32 vs 0.11; hold-out 0.13 vs 0.37; DD -40% vs -76%; CAGR 5.4% vs 1.9% | FAIL | rejected |  |
| B012 | auto2 | 2026-12-15 | FASTBACK on US 7-10y Treasuries (IEF) | US 7-10y Treasuries (IEF) | t -0.09; xSharpe 0.10 vs 0.24; hold-out -0.74 vs -0.64; DD -14% vs -24%; CAGR 2.2% vs 3.2% | FAIL | rejected |  |
| B013 | auto2 | 2026-12-15 | SAFE200 on Nasdaq-100 (QQQ) | Nasdaq-100 (QQQ) | t -0.56; xSharpe 0.61 vs 0.67; hold-out 0.36 vs 0.37; DD -31% vs -53%; CAGR 10.7% vs 15.1% | FAIL | rejected |  |
| B014 | auto2 | 2026-12-15 | FASTBACK on US corporate bonds (LQD) | US corporate bonds (LQD) | t 0.64; xSharpe 0.39 vs 0.29; hold-out -0.37 vs -0.50; DD -10% vs -25%; CAGR 3.9% vs 3.9% | FAIL | rejected |  |
| B015 | auto2 | 2026-12-15 | SAFE200 on Gold (GLD) | Gold (GLD) | t 1.08; xSharpe 0.53 vs 0.52; hold-out 0.62 vs 0.61; DD -35% vs -46%; CAGR 9.2% vs 10.1% | FAIL | rejected |  |
| B016 | auto2 | 2026-12-15 | VOLFILT on South Korea (EWY) | South Korea (EWY) | t 0.59; xSharpe 0.46 vs 0.40; hold-out 0.16 vs 0.36; DD -36% vs -74%; CAGR 8.9% vs 10.1% | FAIL | rejected |  |
| B017 | auto2 | 2026-12-15 | SAFE200 on India MSCI (INDA) | India MSCI (INDA) | t -0.96; xSharpe -0.01 vs 0.33; hold-out -0.48 vs 0.03; DD -35% vs -45%; CAGR 0.7% vs 6.8% | FAIL | rejected |  |
| B018 | auto2 | 2026-12-15 | FASTBACK on Nifty Pharma | Nifty Pharma | t -0.17; xSharpe 0.36 vs 0.50; hold-out 0.46 vs 0.78; DD -46% vs -53%; CAGR 10.3% vs 13.9% | FAIL | rejected |  |
| B019 | auto2 | 2026-12-15 | FASTBACK on US 20y+ Treasuries (TLT) | US 20y+ Treasuries (TLT) | t -0.37; xSharpe 0.03 vs 0.15; hold-out -1.13 vs -0.71; DD -40% vs -48%; CAGR 1.4% vs 2.9% | FAIL | rejected |  |
| B020 | auto2 | 2026-12-15 | VOLFILT on Nifty Energy | Nifty Energy | t -0.18; xSharpe 0.18 vs 0.36; hold-out 0.07 vs 0.32; DD -24% vs -41%; CAGR 7.3% vs 11.4% | FAIL | rejected |  |
| B021 | auto2 | 2026-12-15 | VOLFILT on Nifty Pharma | Nifty Pharma | t 0.81; xSharpe 0.44 vs 0.49; hold-out 0.49 vs 0.78; DD -22% vs -53%; CAGR 10.4% vs 13.7% | FAIL | rejected |  |
| B022 | auto2 | 2026-12-15 | SAFE200 on Mexico (EWW) | Mexico (EWW) | t 0.33; xSharpe 0.44 vs 0.40; hold-out 0.15 vs 0.34; DD -55% vs -65%; CAGR 8.2% vs 9.3% | FAIL | rejected |  |
| B023 | auto2 | 2026-12-15 | FASTBACK on Japan (EWJ) | Japan (EWJ) | t 0.01; xSharpe 0.12 vs 0.15; hold-out 0.35 vs 0.26; DD -44% vs -59%; CAGR 2.8% vs 3.2% | FAIL | rejected |  |
| B024 | auto2 | 2026-12-15 | VOLFILT on S&P 500 (SPY) | S&P 500 (SPY) | t 0.11; xSharpe 0.57 vs 0.49; hold-out 0.07 vs 0.37; DD -21% vs -55%; CAGR 8.2% vs 10.5% | FAIL | rejected |  |
| A061 | auto | 2026-12-15 | GOLDEN on Japan (EWJ) | Japan (EWJ) | t 0.67; xSharpe 0.23 vs 0.15; hold-out 0.43 vs 0.26; DD -28% vs -59%; CAGR 4.6% vs 3.2% | FAIL | rejected |  |
| A062 | auto | 2026-12-15 | TSMOM on Nifty Pharma | Nifty Pharma | t 1.79; xSharpe 0.69 vs 0.48; hold-out 0.91 vs 0.78; DD -23% vs -53%; CAGR 15.3% vs 13.6% | FAIL | rejected |  |
| A063 | auto | 2026-12-15 | GOLDEN on S&P 500 (SPY) | S&P 500 (SPY) | t 0.60; xSharpe 0.58 vs 0.49; hold-out 0.32 vs 0.37; DD -34% vs -55%; CAGR 10.0% vs 10.5% | FAIL | rejected |  |
| A064 | auto | 2026-12-15 | TREND50 on US corporate bonds (LQD) | US corporate bonds (LQD) | t 0.96; xSharpe 0.38 vs 0.34; hold-out -0.51 vs -0.50; DD -8% vs -25%; CAGR 3.6% vs 4.3% | FAIL | rejected |  |
| A065 | auto | 2026-12-15 | TREND50 on Mexico (EWW) | Mexico (EWW) | t -0.46; xSharpe 0.20 vs 0.34; hold-out -0.07 vs 0.34; DD -49% vs -65%; CAGR 4.3% vs 8.2% | FAIL | rejected |  |
| B025 | auto2 | 2026-12-15 | SAFE200 on US real estate (VNQ) | US real estate (VNQ) | t -0.83; xSharpe 0.14 vs 0.30; hold-out -0.65 vs -0.13; DD -48% vs -73%; CAGR 2.7% vs 6.6% | FAIL | rejected |  |
| B026 | auto2 | 2026-12-15 | Top-3 country rotation (13 country ETFs) | Top-3 country rotation (13 country ETFs) | t 0.82; xSharpe 0.38 vs 0.36; hold-out 0.24 vs 0.31; DD -69% vs -61%; CAGR 8.8% vs 8.0% | FAIL | rejected |  |
| B028 | auto2 | 2026-12-15 | VOLFILT on US 7-10y Treasuries (IEF) | US 7-10y Treasuries (IEF) | t -0.82; xSharpe -0.05 vs 0.27; hold-out -1.01 vs -0.64; DD -14% vs -24%; CAGR 1.4% vs 3.4% | FAIL | rejected |  |
| B029 | auto2 | 2026-12-15 | VOLFILT on Dow 30 (DIA) | Dow 30 (DIA) | t -1.18; xSharpe 0.21 vs 0.42; hold-out -0.11 vs 0.30; DD -45% vs -52%; CAGR 3.7% vs 8.3% | FAIL | rejected |  |
| B030 | auto2 | 2026-12-15 | FASTBACK on Nifty FMCG | Nifty FMCG | t -1.41; xSharpe 0.08 vs 0.40; hold-out -0.09 vs 0.06; DD -32% vs -36%; CAGR 5.8% vs 11.3% | FAIL | rejected |  |
| B031 | auto2 | 2026-12-15 | VOLFILT on Nifty 50 | Nifty 50 | t -0.55; xSharpe 0.25 vs 0.44; hold-out -0.63 vs 0.27; DD -18% vs -38%; CAGR 8.1% vs 12.9% | FAIL | rejected |  |
| B032 | auto2 | 2026-12-15 | SAFE200 on Bitcoin | Bitcoin | t 1.36; xSharpe 1.00 vs 0.98; hold-out 0.35 vs 0.02; DD -72% vs -80%; CAGR 53.1% vs 58.5% | FAIL | rejected |  |
| B033 | auto2 | 2026-12-15 | FASTBACK on Germany (EWG) | Germany (EWG) | t 0.91; xSharpe 0.38 vs 0.27; hold-out 0.28 vs 0.20; DD -46% vs -68%; CAGR 7.7% vs 5.9% | FAIL | rejected |  |
| B034 | auto2 | 2026-12-15 | FASTBACK on Dow 30 (DIA) | Dow 30 (DIA) | t -1.20; xSharpe 0.27 vs 0.42; hold-out 0.05 vs 0.30; DD -47% vs -52%; CAGR 4.7% vs 8.5% | FAIL | rejected |  |
| B035 | auto2 | 2026-12-15 | VOLFILT on Nifty Bank | Nifty Bank | t 0.35; xSharpe 0.47 vs 0.48; hold-out -0.20 vs 0.48; DD -21% vs -48%; CAGR 12.4% vs 15.4% | FAIL | rejected |  |
| B036 | auto2 | 2026-12-15 | FASTBACK on Nifty Metal | Nifty Metal | t 2.70; xSharpe 0.70 vs 0.30; hold-out 0.51 vs 0.52; DD -42% vs -64%; CAGR 19.6% vs 10.3% | FAIL | rejected |  |
| B037 | auto2 | 2026-12-15 | VOLFILT on Russell 2000 (IWM) | Russell 2000 (IWM) | t -1.05; xSharpe 0.17 vs 0.38; hold-out -0.27 vs 0.12; DD -30% vs -59%; CAGR 3.1% vs 8.2% | FAIL | rejected |  |
| B038 | auto2 | 2026-12-15 | Low-volatility 20 of the Nifty 100 (point-in-time) | Low-volatility 20 of the Nifty 100 (point-in-time) | t 0.07; xSharpe 0.62 vs 0.46; hold-out 0.46 vs 0.54; DD -26% vs -41%; CAGR 13.4% vs 12.4% | FAIL | rejected |  |
| B039 | auto2 | 2026-12-15 | VOLFILT on Australia (EWA) | Australia (EWA) | t -0.77; xSharpe 0.17 vs 0.32; hold-out -0.47 vs 0.12; DD -43% vs -67%; CAGR 3.7% vs 7.3% | FAIL | rejected |  |
| B040 | auto2 | 2026-12-15 | VOLFILT on Agriculture (DBA) | Agriculture (DBA) | t 0.99; xSharpe 0.06 vs -0.08; hold-out 0.32 vs 0.36; DD -39% vs -68%; CAGR 1.6% vs -1.1% | FAIL | rejected |  |
| B041 | auto2 | 2026-12-15 | FASTBACK on Gold (GLD) | Gold (GLD) | t 0.74; xSharpe 0.49 vs 0.52; hold-out 0.78 vs 0.61; DD -49% vs -46%; CAGR 8.7% vs 10.1% | FAIL | rejected |  |
| B042 | auto2 | 2026-12-15 | FASTBACK on Hong Kong (EWH) | Hong Kong (EWH) | t -0.27; xSharpe 0.15 vs 0.21; hold-out -0.13 vs 0.00; DD -46% vs -66%; CAGR 3.3% vs 4.2% | FAIL | rejected |  |
| B043 | auto2 | 2026-12-15 | SAFE200 on Oil (USO) | Oil (USO) | t 0.56; xSharpe 0.11 vs 0.01; hold-out 0.11 vs 0.54; DD -69% vs -98%; CAGR 1.4% vs -5.1% | FAIL | rejected |  |
| B044 | auto2 | 2026-12-15 | SAFE200 on Taiwan (EWT) | Taiwan (EWT) | t -0.10; xSharpe 0.38 vs 0.40; hold-out 0.38 vs 0.31; DD -31% vs -63%; CAGR 7.4% vs 9.4% | FAIL | rejected |  |
| A066 | auto | 2026-12-16 | RSI2 on Nifty IT | Nifty IT | t 0.26; xSharpe 0.01 vs 0.37; hold-out -0.54 vs -0.28; DD -21% vs -52%; CAGR 5.4% vs 12.3% | FAIL | rejected |  |
| A067 | auto | 2026-12-16 | GOLDEN on Nifty Auto | Nifty Auto | t -0.44; xSharpe 0.36 vs 0.48; hold-out 0.41 vs 0.84; DD -33% vs -62%; CAGR 10.4% vs 14.4% | FAIL | rejected |  |
| A068 | auto | 2026-12-16 | TREND50 on Nasdaq-100 (QQQ) | Nasdaq-100 (QQQ) | t 0.31; xSharpe 0.46 vs 0.41; hold-out 0.54 vs 0.37; DD -40% vs -83%; CAGR 8.4% vs 10.0% | FAIL | rejected |  |
| A069 | auto | 2026-12-16 | RSI2 on Oil (USO) | Oil (USO) | t 0.76; xSharpe 0.12 vs 0.01; hold-out 0.21 vs 0.56; DD -31% vs -98%; CAGR 2.2% vs -5.0% | FAIL | rejected |  |
| A070 | auto | 2026-12-16 | TSMOM on Nifty Realty | Nifty Realty | t -0.49; xSharpe 0.05 vs 0.23; hold-out 0.25 vs 0.45; DD -49% vs -59%; CAGR 4.4% vs 8.1% | FAIL | rejected |  |
| B045 | auto2 | 2026-12-16 | FASTBACK on S&P 500 (SPY) | S&P 500 (SPY) | t -0.42; xSharpe 0.49 vs 0.49; hold-out 0.18 vs 0.37; DD -39% vs -55%; CAGR 8.4% vs 10.5% | FAIL | rejected |  |
| B046 | auto2 | 2026-12-16 | SAFE200 on Commodities (DBC) | Commodities (DBC) | t 1.46; xSharpe 0.32 vs 0.11; hold-out 0.07 vs 0.37; DD -43% vs -76%; CAGR 5.3% vs 1.9% | FAIL | rejected |  |
| B047 | auto2 | 2026-12-16 | FASTBACK on Taiwan (EWT) | Taiwan (EWT) | t 0.32; xSharpe 0.41 vs 0.37; hold-out 0.59 vs 0.41; DD -51% vs -63%; CAGR 8.5% vs 8.7% | FAIL | rejected |  |
| B048 | auto2 | 2026-12-16 | VOLFILT on Developed ex-US (EFA) | Developed ex-US (EFA) | t 0.14; xSharpe 0.40 vs 0.37; hold-out 0.47 vs 0.25; DD -26% vs -61%; CAGR 5.8% vs 7.5% | FAIL | rejected |  |
| A071 | auto | 2026-12-16 | GOLDEN on Australia (EWA) | Australia (EWA) | t -1.58; xSharpe 0.07 vs 0.31; hold-out -0.29 vs 0.12; DD -54% vs -67%; CAGR 1.9% vs 7.1% | FAIL | rejected |  |
| A072 | auto | 2026-12-16 | TREND50 on Nifty Metal | Nifty Metal | t 1.66; xSharpe 0.45 vs 0.26; hold-out 0.13 vs 0.52; DD -30% vs -64%; CAGR 12.9% vs 9.3% | FAIL | rejected |  |
| A073 | auto | 2026-12-16 | TREND50 on Nifty Realty | Nifty Realty | t 3.27; xSharpe 0.65 vs 0.12; hold-out 0.86 vs 0.45; DD -34% vs -76%; CAGR 18.6% vs 4.3% | FAIL | rejected |  |
| A074 | auto | 2026-12-16 | TREND50 on Nifty IT | Nifty IT | t 2.10; xSharpe 0.58 vs 0.34; hold-out 0.06 vs -0.28; DD -22% vs -59%; CAGR 14.7% vs 11.5% | FAIL | rejected |  |
| A075 | auto | 2026-12-16 | RSI2 on US real estate (VNQ) | US real estate (VNQ) | t 0.45; xSharpe 0.13 vs 0.30; hold-out -0.39 vs -0.14; DD -23% vs -73%; CAGR 2.5% vs 6.5% | FAIL | rejected |  |
| A076 | auto | 2026-12-16 | RSI2 on US corporate bonds (LQD) | US corporate bonds (LQD) | t -0.35; xSharpe -0.19 vs 0.29; hold-out -0.00 vs -0.51; DD -18% vs -25%; CAGR 1.0% vs 3.9% | FAIL | rejected |  |
| A078 | auto | 2026-12-16 | TREND50 on Germany (EWG) | Germany (EWG) | t 0.15; xSharpe 0.22 vs 0.27; hold-out -0.07 vs 0.19; DD -33% vs -68%; CAGR 4.6% vs 6.0% | FAIL | rejected |  |
| A079 | auto | 2026-12-16 | TREND50 on Nifty FMCG | Nifty FMCG | t 0.16; xSharpe 0.23 vs 0.41; hold-out 0.02 vs 0.06; DD -28% vs -36%; CAGR 7.8% vs 11.5% | FAIL | rejected |  |
| A080 | auto | 2026-12-16 | TSMOM on Germany (EWG) | Germany (EWG) | t 0.30; xSharpe 0.28 vs 0.26; hold-out 0.17 vs 0.19; DD -36% vs -68%; CAGR 5.6% vs 5.6% | FAIL | rejected |  |
| A081 | auto | 2026-12-16 | RSI2 on Nifty FMCG | Nifty FMCG | t 0.47; xSharpe -0.02 vs 0.40; hold-out -0.03 vs 0.06; DD -10% vs -36%; CAGR 5.4% vs 11.3% | FAIL | rejected |  |
| A082 | auto | 2026-12-16 | TREND50 on US real estate (VNQ) | US real estate (VNQ) | t -1.94; xSharpe -0.11 vs 0.31; hold-out -0.71 vs -0.14; DD -73% vs -73%; CAGR -1.4% vs 6.9% | FAIL | rejected |  |
| A083 | auto | 2026-12-16 | GOLDEN on Emerging markets (EEM) | Emerging markets (EEM) | t -0.59; xSharpe 0.20 vs 0.32; hold-out 0.13 vs 0.15; DD -51% vs -66%; CAGR 3.8% vs 6.9% | FAIL | rejected |  |
| A084 | auto | 2026-12-16 | RSI2 on Developed ex-US (EFA) | Developed ex-US (EFA) | t 1.47; xSharpe 0.29 vs 0.33; hold-out 0.38 vs 0.25; DD -14% vs -61%; CAGR 3.4% vs 6.6% | FAIL | rejected |  |
| A085 | auto | 2026-12-16 | TREND200 on Developed ex-US (EFA) | Developed ex-US (EFA) | t 0.21; xSharpe 0.39 vs 0.33; hold-out 0.43 vs 0.25; DD -28% vs -61%; CAGR 6.0% vs 6.6% | FAIL | rejected |  |
| A086 | auto | 2026-12-16 | TREND200 on US 7-10y Treasuries (IEF) | US 7-10y Treasuries (IEF) | t -0.27; xSharpe 0.09 vs 0.23; hold-out -0.95 vs -0.65; DD -14% vs -24%; CAGR 2.1% vs 3.1% | FAIL | rejected |  |
| A087 | auto | 2026-12-16 | TREND200 on US real estate (VNQ) | US real estate (VNQ) | t -0.96; xSharpe 0.13 vs 0.30; hold-out -0.66 vs -0.14; DD -51% vs -73%; CAGR 2.6% vs 6.5% | FAIL | rejected |  |
| A088 | auto | 2026-12-16 | RSI2 on Hong Kong (EWH) | Hong Kong (EWH) | t -0.02; xSharpe -0.01 vs 0.20; hold-out -0.05 vs -0.00; DD -36% vs -66%; CAGR 1.8% vs 4.2% | FAIL | rejected |  |
| A089 | auto | 2026-12-16 | TREND50 on Hong Kong (EWH) | Hong Kong (EWH) | t -0.65; xSharpe 0.05 vs 0.22; hold-out -0.19 vs -0.00; DD -47% vs -66%; CAGR 1.8% vs 4.6% | FAIL | rejected |  |
| A090 | auto | 2026-12-16 | TSMOM on Nifty Bank | Nifty Bank | t -1.50; xSharpe 0.14 vs 0.42; hold-out 0.08 vs 0.46; DD -32% vs -48%; CAGR 6.7% vs 13.8% | FAIL | rejected |  |
| B049 | auto2 | 2026-12-16 | VOLFILT on US real estate (VNQ) | US real estate (VNQ) | t -0.04; xSharpe 0.36 vs 0.31; hold-out -0.77 vs -0.14; DD -31% vs -73%; CAGR 5.8% vs 6.8% | FAIL | rejected |  |
| B050 | auto2 | 2026-12-16 | FASTBACK on Nifty 50 | Nifty 50 | t 0.07; xSharpe 0.32 vs 0.34; hold-out -0.05 vs 0.25; DD -27% vs -45%; CAGR 9.5% vs 10.9% | FAIL | rejected |  |
| B051 | auto2 | 2026-12-16 | VOLFILT on India MSCI (INDA) | India MSCI (INDA) | t -0.59; xSharpe 0.11 vs 0.31; hold-out -0.35 vs 0.02; DD -32% vs -45%; CAGR 2.5% vs 6.4% | FAIL | rejected |  |
| B052 | auto2 | 2026-12-16 | FASTBACK on Mexico (EWW) | Mexico (EWW) | t -0.66; xSharpe 0.23 vs 0.35; hold-out 0.16 vs 0.34; DD -59% vs -65%; CAGR 5.0% vs 8.5% | FAIL | rejected |  |
| B053 | auto2 | 2026-12-16 | VOLFILT on Emerging markets (EEM) | Emerging markets (EEM) | t -0.23; xSharpe 0.27 vs 0.34; hold-out 0.03 vs 0.15; DD -46% vs -66%; CAGR 4.7% vs 7.5% | FAIL | rejected |  |
| B054 | auto2 | 2026-12-16 | SAFE200 on South Korea (EWY) | South Korea (EWY) | t 0.81; xSharpe 0.49 vs 0.39; hold-out 0.45 vs 0.43; DD -40% vs -74%; CAGR 10.6% vs 9.4% | FAIL | rejected |  |
| B055 | auto2 | 2026-12-16 | SAFE200 on China large caps (FXI) | China large caps (FXI) | t -0.01; xSharpe 0.20 vs 0.24; hold-out -0.26 vs -0.02; DD -57% vs -73%; CAGR 3.8% vs 4.3% | FAIL | rejected |  |
| B056 | auto2 | 2026-12-16 | VOLFILT on Nifty Realty | Nifty Realty | t -0.03; xSharpe 0.15 vs 0.29; hold-out -0.30 vs 0.45; DD -39% vs -59%; CAGR 6.7% vs 10.3% | FAIL | rejected |  |
| B057 | auto2 | 2026-12-16 | FASTBACK on Agriculture (DBA) | Agriculture (DBA) | t 1.39; xSharpe 0.14 vs 0.01; hold-out 0.31 vs 0.36; DD -47% vs -68%; CAGR 2.5% vs 0.3% | FAIL | rejected |  |
| B058 | auto2 | 2026-12-16 | VOLFILT on Mexico (EWW) | Mexico (EWW) | t -0.40; xSharpe 0.23 vs 0.34; hold-out -0.05 vs 0.34; DD -46% vs -65%; CAGR 4.7% vs 8.3% | FAIL | rejected |  |
| B059 | auto2 | 2026-12-16 | VOLFILT on Japan (EWJ) | Japan (EWJ) | t -0.23; xSharpe 0.08 vs 0.18; hold-out 0.38 vs 0.26; DD -52% vs -59%; CAGR 2.4% vs 3.7% | FAIL | rejected |  |
| B060 | auto2 | 2026-12-16 | VOLFILT on US 20y+ Treasuries (TLT) | US 20y+ Treasuries (TLT) | t -2.19; xSharpe -0.33 vs 0.18; hold-out -1.64 vs -0.72; DD -44% vs -48%; CAGR -1.4% vs 3.4% | FAIL | rejected |  |
| B061 | auto2 | 2026-12-16 | VOLFILT on Hong Kong (EWH) | Hong Kong (EWH) | t 0.60; xSharpe 0.30 vs 0.22; hold-out 0.06 vs -0.00; DD -33% vs -66%; CAGR 5.7% vs 4.7% | FAIL | rejected |  |
| B062 | auto2 | 2026-12-16 | VOLFILT on Oil (USO) | Oil (USO) | t -0.21; xSharpe -0.08 vs 0.01; hold-out 0.05 vs 0.56; DD -75% vs -98%; CAGR -1.8% vs -5.3% | FAIL | rejected |  |
| B063 | auto2 | 2026-12-16 | FASTBACK on Oil (USO) | Oil (USO) | t 0.92; xSharpe 0.14 vs 0.01; hold-out 0.06 vs 0.56; DD -67% vs -98%; CAGR 2.0% vs -5.0% | FAIL | rejected |  |
| B064 | auto2 | 2026-12-16 | VOLFILT on Germany (EWG) | Germany (EWG) | t 0.07; xSharpe 0.24 vs 0.26; hold-out 0.08 vs 0.19; DD -36% vs -68%; CAGR 4.6% vs 5.7% | FAIL | rejected |  |
| B065 | auto2 | 2026-12-16 | VOLFILT on Nifty Metal | Nifty Metal | t 0.95; xSharpe 0.40 vs 0.32; hold-out -0.11 vs 0.52; DD -30% vs -64%; CAGR 11.7% vs 10.9% | FAIL | rejected |  |
| B066 | auto2 | 2026-12-16 | VOLFILT on Canada (EWC) | Canada (EWC) | t 0.26; xSharpe 0.40 vs 0.38; hold-out -0.01 vs 0.40; DD -34% vs -61%; CAGR 6.8% vs 8.5% | FAIL | rejected |  |
| B067 | auto2 | 2026-12-16 | FASTBACK on Nasdaq-100 (QQQ) | Nasdaq-100 (QQQ) | t 0.82; xSharpe 0.52 vs 0.36; hold-out 0.50 vs 0.37; DD -52% vs -83%; CAGR 10.5% vs 8.2% | FAIL | rejected |  |
| B068 | auto2 | 2026-12-16 | FASTBACK on UK (EWU) | UK (EWU) | t -0.73; xSharpe 0.12 vs 0.24; hold-out 0.26 vs 0.42; DD -66% vs -64%; CAGR 2.8% vs 5.2% | FAIL | rejected |  |
| A091 | auto | 2026-12-16 | RSI2 on Canada (EWC) | Canada (EWC) | t 1.74; xSharpe 0.32 vs 0.37; hold-out 0.73 vs 0.40; DD -29% vs -61%; CAGR 4.3% vs 8.2% | FAIL | rejected |  |
| A092 | auto | 2026-12-16 | GOLDEN on Agriculture (DBA) | Agriculture (DBA) | t 1.08; xSharpe 0.15 vs 0.01; hold-out 0.35 vs 0.36; DD -45% vs -68%; CAGR 2.5% vs 0.3% | FAIL | rejected |  |
| A093 | auto | 2026-12-16 | RSI2 on US 7-10y Treasuries (IEF) | US 7-10y Treasuries (IEF) | t 1.23; xSharpe 0.00 vs 0.23; hold-out 0.16 vs -0.65; DD -4% vs -24%; CAGR 1.7% vs 3.1% | FAIL | rejected |  |
| A094 | auto | 2026-12-16 | GOLDEN on Developed ex-US (EFA) | Developed ex-US (EFA) | t -0.32; xSharpe 0.27 vs 0.33; hold-out 0.27 vs 0.25; DD -35% vs -61%; CAGR 4.7% vs 6.6% | FAIL | rejected |  |
| A095 | auto | 2026-12-16 | TREND50 on Agriculture (DBA) | Agriculture (DBA) | t 1.25; xSharpe 0.15 vs 0.04; hold-out 0.11 vs 0.36; DD -32% vs -68%; CAGR 2.7% vs 0.9% | FAIL | rejected |  |
| A096 | auto | 2026-12-16 | TREND50 on S&P 500 (SPY) | S&P 500 (SPY) | t -1.53; xSharpe 0.23 vs 0.49; hold-out 0.17 vs 0.37; DD -40% vs -55%; CAGR 4.5% vs 10.4% | FAIL | rejected |  |
| A097 | auto | 2026-12-16 | TSMOM on Canada (EWC) | Canada (EWC) | t -0.28; xSharpe 0.31 vs 0.37; hold-out 0.21 vs 0.40; DD -42% vs -61%; CAGR 5.9% vs 8.2% | FAIL | rejected |  |
| A098 | auto | 2026-12-16 | TREND50 on South Korea (EWY) | South Korea (EWY) | t 0.07; xSharpe 0.30 vs 0.37; hold-out 0.43 vs 0.43; DD -41% vs -74%; CAGR 6.2% vs 9.0% | FAIL | rejected |  |
| A099 | auto | 2026-12-16 | TREND50 on Commodities (DBC) | Commodities (DBC) | t 1.68; xSharpe 0.28 vs 0.09; hold-out 0.32 vs 0.37; DD -37% vs -76%; CAGR 4.6% vs 1.7% | FAIL | rejected |  |
| A100 | auto | 2026-12-16 | TREND200 on Commodities (DBC) | Commodities (DBC) | t 1.24; xSharpe 0.24 vs 0.11; hold-out 0.15 vs 0.37; DD -41% vs -76%; CAGR 4.1% vs 1.9% | FAIL | rejected |  |
| A101 | auto | 2026-12-16 | TREND50 on Oil (USO) | Oil (USO) | t 1.13; xSharpe 0.14 vs -0.04; hold-out 0.26 vs 0.56; DD -62% vs -98%; CAGR 2.2% vs -6.5% | FAIL | rejected |  |
| A102 | auto | 2026-12-16 | TSMOM on Dow 30 (DIA) | Dow 30 (DIA) | t -0.70; xSharpe 0.34 vs 0.41; hold-out -0.02 vs 0.30; DD -31% vs -52%; CAGR 5.7% vs 8.3% | FAIL | rejected |  |
| A103 | auto | 2026-12-16 | RSI2 on Agriculture (DBA) | Agriculture (DBA) | t 0.66; xSharpe 0.04 vs 0.01; hold-out -0.20 vs 0.36; DD -13% vs -68%; CAGR 1.5% vs 0.3% | FAIL | rejected |  |
| A104 | auto | 2026-12-16 | GOLDEN on UK (EWU) | UK (EWU) | t -0.24; xSharpe 0.19 vs 0.24; hold-out 0.25 vs 0.42; DD -47% vs -64%; CAGR 4.0% vs 5.2% | FAIL | rejected |  |
| A105 | auto | 2026-12-16 | TREND50 on Nifty Bank | Nifty Bank | t 0.93; xSharpe 0.37 vs 0.32; hold-out 0.09 vs 0.46; DD -47% vs -69%; CAGR 11.1% vs 11.0% | FAIL | rejected |  |
| A106 | auto | 2026-12-16 | RSI2 on UK (EWU) | UK (EWU) | t 3.84; xSharpe 0.64 vs 0.24; hold-out 0.67 vs 0.42; DD -12% vs -64%; CAGR 6.1% vs 5.2% | **PASS** | paper trading (auto) |  |
| A107 | auto | 2026-12-16 | RSI2 on South Korea (EWY) | South Korea (EWY) | t 1.73; xSharpe 0.39 vs 0.42; hold-out 0.25 vs 0.43; DD -22% vs -74%; CAGR 5.4% vs 10.6% | FAIL | rejected |  |
| A108 | auto | 2026-12-16 | TREND200 on Canada (EWC) | Canada (EWC) | t -0.40; xSharpe 0.30 vs 0.37; hold-out 0.19 vs 0.40; DD -37% vs -61%; CAGR 5.6% vs 8.2% | FAIL | rejected |  |
| A109 | auto | 2026-12-16 | TSMOM on Nifty Auto | Nifty Auto | t 0.49; xSharpe 0.58 vs 0.52; hold-out 0.58 vs 0.84; DD -34% vs -62%; CAGR 14.7% vs 15.4% | FAIL | rejected |  |
| A110 | auto | 2026-12-16 | RSI2 on Nifty Realty | Nifty Realty | t -1.07; xSharpe -0.29 vs 0.24; hold-out -0.62 vs 0.45; DD -46% vs -59%; CAGR 1.1% vs 8.6% | FAIL | rejected |  |
| B069 | auto2 | 2026-12-16 | Top-3 Indian sector rotation (8 Nifty sectors) | Top-3 Indian sector rotation (8 Nifty sectors) | t -0.57; xSharpe 0.36 vs 0.49; hold-out 0.09 vs 0.47; DD -52% vs -41%; CAGR 10.9% vs 13.0% | FAIL | rejected |  |
| B070 | auto2 | 2026-12-16 | SAFE200 on Canada (EWC) | Canada (EWC) | t -0.33; xSharpe 0.41 vs 0.45; hold-out 0.13 vs 0.40; DD -36% vs -61%; CAGR 6.8% vs 9.6% | FAIL | rejected |  |
| B071 | auto2 | 2026-12-16 | FASTBACK on Brazil (EWZ) | Brazil (EWZ) | t 0.92; xSharpe 0.42 vs 0.31; hold-out -0.08 vs 0.27; DD -58% vs -77%; CAGR 9.8% vs 6.6% | FAIL | rejected |  |
| B072 | auto2 | 2026-12-16 | FASTBACK on Nifty Bank | Nifty Bank | t 0.30; xSharpe 0.48 vs 0.46; hold-out 0.37 vs 0.46; DD -35% vs -50%; CAGR 13.9% vs 15.0% | FAIL | rejected |  |
| B073 | auto2 | 2026-12-16 | FASTBACK on India MSCI (INDA) | India MSCI (INDA) | t -0.22; xSharpe 0.26 vs 0.33; hold-out -0.07 vs 0.02; DD -32% vs -45%; CAGR 4.6% vs 6.7% | FAIL | rejected |  |
| B074 | auto2 | 2026-12-16 | VOLFILT on Gold (GLD) | Gold (GLD) | t 0.98; xSharpe 0.50 vs 0.49; hold-out 0.76 vs 0.58; DD -32% vs -46%; CAGR 7.2% vs 9.4% | FAIL | rejected |  |
| B075 | auto2 | 2026-12-16 | SAFE200 on Hong Kong (EWH) | Hong Kong (EWH) | t 0.38; xSharpe 0.38 vs 0.34; hold-out -0.40 vs -0.00; DD -41% vs -64%; CAGR 6.8% vs 7.1% | FAIL | rejected |  |
| B076 | auto2 | 2026-12-16 | SAFE200 on Germany (EWG) | Germany (EWG) | t 0.84; xSharpe 0.52 vs 0.33; hold-out 0.05 vs 0.19; DD -27% vs -63%; CAGR 9.2% vs 7.1% | FAIL | rejected |  |
| B077 | auto2 | 2026-12-16 | VOLFILT on Nifty IT | Nifty IT | t 0.55; xSharpe 0.43 vs 0.49; hold-out -0.49 vs -0.28; DD -29% vs -44%; CAGR 11.5% vs 15.3% | FAIL | rejected |  |
| B078 | auto2 | 2026-12-16 | VOLFILT on Silver (SLV) | Silver (SLV) | t 0.29; xSharpe 0.22 vs 0.29; hold-out 0.14 vs 0.39; DD -59% vs -76%; CAGR 3.9% vs 5.6% | FAIL | rejected |  |
| B079 | auto2 | 2026-12-16 | FASTBACK on Nifty Energy | Nifty Energy | t 0.10; xSharpe 0.29 vs 0.36; hold-out 0.42 vs 0.31; DD -33% vs -41%; CAGR 9.3% vs 11.4% | FAIL | rejected |  |
| B080 | auto2 | 2026-12-16 | FASTBACK on Canada (EWC) | Canada (EWC) | t 0.25; xSharpe 0.40 vs 0.37; hold-out 0.12 vs 0.40; DD -38% vs -61%; CAGR 7.7% vs 8.2% | FAIL | rejected |  |
| B081 | auto2 | 2026-12-16 | SAFE200 on UK (EWU) | UK (EWU) | t 0.00; xSharpe 0.33 vs 0.30; hold-out 0.05 vs 0.42; DD -33% vs -64%; CAGR 5.4% vs 6.1% | FAIL | rejected |  |
| B082 | auto2 | 2026-12-16 | VOLFILT on Commodities (DBC) | Commodities (DBC) | t -0.09; xSharpe 0.01 vs 0.11; hold-out -0.14 vs 0.37; DD -36% vs -76%; CAGR 0.9% vs 1.7% | FAIL | rejected |  |
| B083 | auto2 | 2026-12-16 | VOLFILT on UK (EWU) | UK (EWU) | t -0.31; xSharpe 0.16 vs 0.24; hold-out 0.12 vs 0.42; DD -36% vs -64%; CAGR 3.5% vs 5.2% | FAIL | rejected |  |
| B084 | auto2 | 2026-12-16 | VOLFILT on Bitcoin | Bitcoin | t 0.64; xSharpe 0.84 vs 0.98; hold-out 0.64 vs 0.15; DD -71% vs -83%; CAGR 32.6% vs 56.3% | FAIL | rejected |  |
| B085 | auto2 | 2026-12-16 | FASTBACK on Developed ex-US (EFA) | Developed ex-US (EFA) | t 0.67; xSharpe 0.47 vs 0.33; hold-out 0.37 vs 0.25; DD -26% vs -61%; CAGR 7.6% vs 6.6% | FAIL | rejected |  |
| B086 | auto2 | 2026-12-16 | SAFE200 on Japan (EWJ) | Japan (EWJ) | t -0.33; xSharpe 0.18 vs 0.28; hold-out 0.05 vs 0.26; DD -32% vs -54%; CAGR 3.3% vs 5.6% | FAIL | rejected |  |
| B087 | auto2 | 2026-12-16 | SAFE200 on Dow 30 (DIA) | Dow 30 (DIA) | t -1.12; xSharpe 0.32 vs 0.51; hold-out -0.30 vs 0.30; DD -32% vs -52%; CAGR 4.9% vs 9.6% | FAIL | rejected |  |
| B088 | auto2 | 2026-12-16 | VOLFILT on Brazil (EWZ) | Brazil (EWZ) | t -0.37; xSharpe 0.22 vs 0.33; hold-out -0.37 vs 0.27; DD -56% vs -77%; CAGR 4.1% vs 7.4% | FAIL | rejected |  |
| A111 | auto | 2026-12-16 | TSMOM on Brazil (EWZ) | Brazil (EWZ) | t -0.32; xSharpe 0.23 vs 0.34; hold-out -0.17 vs 0.27; DD -72% vs -77%; CAGR 4.4% vs 7.5% | FAIL | rejected |  |
| A112 | auto | 2026-12-16 | RSI2 on Nifty Auto | Nifty Auto | t -0.83; xSharpe -0.24 vs 0.48; hold-out -0.28 vs 0.84; DD -15% vs -62%; CAGR 3.5% vs 14.4% | FAIL | rejected |  |
| A113 | auto | 2026-12-16 | TREND50 on Nifty Pharma | Nifty Pharma | t 0.30; xSharpe 0.33 vs 0.47; hold-out 0.54 vs 0.77; DD -33% vs -53%; CAGR 9.4% vs 13.2% | FAIL | rejected |  |
| A114 | auto | 2026-12-16 | TREND50 on Canada (EWC) | Canada (EWC) | t -0.33; xSharpe 0.26 vs 0.38; hold-out -0.39 vs 0.40; DD -33% vs -61%; CAGR 5.0% vs 8.5% | FAIL | rejected |  |
| A115 | auto | 2026-12-16 | RSI2 on Nifty Metal | Nifty Metal | t 1.62; xSharpe 0.35 vs 0.30; hold-out 0.10 vs 0.52; DD -14% vs -64%; CAGR 8.6% vs 10.3% | FAIL | rejected |  |
| A116 | auto | 2026-12-16 | RSI2 on Germany (EWG) | Germany (EWG) | t 2.57; xSharpe 0.44 vs 0.26; hold-out 0.72 vs 0.19; DD -20% vs -68%; CAGR 5.5% vs 5.9% | FAIL | rejected |  |
| A117 | auto | 2026-12-16 | TREND200 on Taiwan (EWT) | Taiwan (EWT) | t -0.44; xSharpe 0.29 vs 0.37; hold-out 0.52 vs 0.40; DD -37% vs -63%; CAGR 5.6% vs 8.7% | FAIL | rejected |  |
| A118 | auto | 2026-12-16 | GOLDEN on Germany (EWG) | Germany (EWG) | t 0.37; xSharpe 0.30 vs 0.26; hold-out 0.41 vs 0.19; DD -54% vs -68%; CAGR 6.0% vs 5.9% | FAIL | rejected |  |
| A119 | auto | 2026-12-16 | GOLDEN on US high yield (HYG) | US high yield (HYG) | t -0.38; xSharpe 0.37 vs 0.37; hold-out 0.15 vs -0.10; DD -23% vs -34%; CAGR 3.6% vs 4.9% | FAIL | rejected |  |
| A120 | auto | 2026-12-16 | TSMOM on Nifty 50 | Nifty 50 | t -1.01; xSharpe 0.13 vs 0.34; hold-out -0.18 vs 0.25; DD -22% vs -39%; CAGR 6.6% vs 10.7% | FAIL | rejected |  |
| A121 | auto | 2026-12-16 | GOLDEN on South Korea (EWY) | South Korea (EWY) | t 0.40; xSharpe 0.41 vs 0.42; hold-out 0.51 vs 0.43; DD -51% vs -74%; CAGR 9.0% vs 10.6% | FAIL | rejected |  |
| A122 | auto | 2026-12-16 | TSMOM on Japan (EWJ) | Japan (EWJ) | t 0.40; xSharpe 0.21 vs 0.18; hold-out 0.45 vs 0.26; DD -42% vs -59%; CAGR 4.2% vs 3.7% | FAIL | rejected |  |
| A123 | auto | 2026-12-16 | TREND200 on South Korea (EWY) | South Korea (EWY) | t 0.70; xSharpe 0.47 vs 0.42; hold-out 0.58 vs 0.43; DD -37% vs -74%; CAGR 10.3% vs 10.6% | FAIL | rejected |  |
| A124 | auto | 2026-12-16 | TREND200 on US 20y+ Treasuries (TLT) | US 20y+ Treasuries (TLT) | t -1.00; xSharpe -0.06 vs 0.15; hold-out -1.61 vs -0.72; DD -42% vs -48%; CAGR 0.4% vs 2.9% | FAIL | rejected |  |
| A125 | auto | 2026-12-16 | RSI2 on Commodities (DBC) | Commodities (DBC) | t -0.66; xSharpe -0.19 vs 0.11; hold-out -0.34 vs 0.37; DD -29% vs -76%; CAGR 0.1% vs 1.9% | FAIL | rejected |  |
| A126 | auto | 2026-12-16 | TSMOM on Commodities (DBC) | Commodities (DBC) | t 1.15; xSharpe 0.22 vs 0.12; hold-out 0.32 vs 0.37; DD -52% vs -76%; CAGR 3.8% vs 2.0% | FAIL | rejected |  |
| A127 | auto | 2026-12-16 | RSI2 on Emerging markets (EEM) | Emerging markets (EEM) | t 1.59; xSharpe 0.35 vs 0.32; hold-out 0.70 vs 0.15; DD -16% vs -66%; CAGR 4.3% vs 6.9% | FAIL | rejected |  |
| A128 | auto | 2026-12-16 | TSMOM on Emerging markets (EEM) | Emerging markets (EEM) | t -0.24; xSharpe 0.25 vs 0.31; hold-out 0.23 vs 0.15; DD -52% vs -66%; CAGR 4.8% vs 6.8% | FAIL | rejected |  |
| A129 | auto | 2026-12-16 | RSI2 on Gold (GLD) | Gold (GLD) | t 1.07; xSharpe 0.27 vs 0.51; hold-out 0.40 vs 0.58; DD -14% vs -46%; CAGR 3.4% vs 9.9% | FAIL | rejected |  |

## Rules of each test

- **V1 Trend breakout on NSE large caps:** Close > prior 55-day high on 1.5x volume; stop entry - 2 ATR; exit 20-day low or 3-ATR trail; 0.5% risk/trade; max 8 positions. *Pass bar:* Beat Nifty on hold-out risk and return. *Details:* docs/rounds/round-1a-swing-v1.md, backtest/RESULTS.md
- **V2 12-1 momentum, top 20:** Monthly top 20 Nifty-100 (PIT) by 12-1 momentum, equal weight. *Pass bar:* Hold-out CAGR > Nifty; DD; t of excess vs EW. *Details:* docs/rounds/round-1b-momentum.md
- **A Low-volatility 30:** Each quarter, hold the 30 lowest-volatility Nifty-100 (PIT) stocks by 252-day volatility, equal weight. *Pass bar:* Beat EW on hold-out, t of excess. *Details:* docs/rounds/round-2.md
- **B Timed Nifty (trend filter):** Month-end: hold Nifty 50 if close > 10-month SMA, else cash at 5.5%. *Pass bar:* DD at least 5 pts better on hold-out without a big CAGR loss. *Details:* docs/rounds/round-2.md
- **C Low-vol + timing:** A and B combined. *Pass bar:* Same as A and B. *Details:* docs/rounds/round-2.md
- **U1 Multi-asset trend (Faber GTAA-5):** SPY/EFA/IEF/VNQ/DBC 20% each, held only above 10-month SMA, else T-bills; monthly. *Pass bar:* MAR > EW-5; hold-out DD at least 5 pts better; CAGR >= EW-5 - 2. *Details:* docs/rounds/round-3.md
- **U2 Dual momentum (GEM):** SPY vs EFA vs IEF by 12-month return. *Pass bar:* Hold-out CAGR > SPY; Sharpe; t > 2.65. *Details:* docs/rounds/round-3.md
- **U3 Sector momentum top 3:** Top 3 of 9 SPDR sectors by 12-1. *Pass bar:* Hold-out CAGR > EW-9 and SPY; t > 2.65. *Details:* docs/rounds/round-3.md
- **U4 RSI(2) dip-buying on SPY:** Buy next open if close > SMA200 and RSI(2) < 10; sell next open after close > SMA5. *Pass bar:* Net trade t > 2.65; hold-out mean > 0. *Details:* docs/rounds/round-3.md
- **U5 Turn-of-month (US):** Last day + first 3 days of the month. *Pass bar:* Welch t > 2.65. *Details:* docs/rounds/round-3.md
- **U6 Turn-of-month (India):** Same window on Nifty. *Pass bar:* Welch t > 2.65. *Details:* docs/rounds/round-3.md
- **C1 Bitcoin 50-day trend:** Hold BTC while close > 50-day SMA, else T-bills; switch at close; 0.15%/side. *Pass bar:* Welch t > 2.5; Sharpe > B&H; hold-out Sharpe > B&H. *Details:* docs/rounds/round-4.md
- **C2 Bitcoin weekly momentum:** Hold next week if this week up. *Pass bar:* Welch t > 2.5. *Details:* docs/rounds/round-4.md
- **G1 Gold 10-month trend:** Hold GLD above 10-month SMA. *Pass bar:* MAR > B&H; hold-out DD at least 5 pts better. *Details:* docs/rounds/round-4.md
- **G2 Nifty 80 + gold 20 (INR):** 80/20, rebalanced each January. *Pass bar:* Sharpe > Nifty; MAR > Nifty; hold-out DD better. *Details:* docs/rounds/round-4.md
- **M1 ML next-day Nifty:** Gradient boosting, walk-forward, 17 features. *Pass bar:* t > 2.4; Sharpe > B&H; hold-out Sharpe > B&H. *Details:* docs/rounds/round-5.md
- **M2 ML next-day Bank Nifty:** Same as M1 on Bank Nifty. *Pass bar:* Same as M1. *Details:* docs/rounds/round-5.md
- **M3 ML monthly stock ranking:** Top 10 Nifty-100 (PIT) by P(beat median). *Pass bar:* t > 2.4; excess > 0 OOS and hold-out. *Details:* docs/rounds/round-5.md
- **I1 RSI(2) dip-buying on Nifty:** U4 rules on Nifty: buy next open if close > SMA200 and RSI(2) < 10; sell next open after close > SMA5; 0.10%/side. *Pass bar:* Net trade t > 3.05; hold-out mean > 0. *Details:* docs/rounds/round-6.md
- **I2 Volatility-managed Nifty:** Month-end weight = min(1, 15% / 21-day vol), rest in cash at 5.5%. *Pass bar:* Excess Sharpe > B&H full and hold-out; DD at least 5 pts better. *Details:* docs/rounds/round-6.md
- **I3 India multi-asset trend (Nifty/gold/S&P in INR):** 1/3 each, held above 10-month SMA else cash at 5.5%; monthly. *Pass bar:* MAR > EW-3; hold-out DD at least 5 pts better; CAGR >= EW-3 - 2. *Details:* docs/rounds/round-6.md
- **C3 Ethereum 50-day trend:** C1 rules on ETH-USD: hold while close > 50-day SMA else T-bills; 0.15%/side. *Pass bar:* Welch t > 3.05; excess Sharpe > B&H full and hold-out. *Details:* docs/rounds/round-6.md
- **T1 Nasdaq-100 200-day trend:** Hold QQQ next day if close > 200-day SMA else T-bills; trade at close; 0.05%/side. *Pass bar:* MAR, excess Sharpe > B&H; hold-out DD at least 5 pts better; CAGR >= B&H - 2. *Details:* docs/rounds/round-7.md
- **T2 Oil + silver 10-month trend:** USO/SLV 50/50, each held above 10-month SMA else T-bills. *Pass bar:* MAR, excess Sharpe > B&H; hold-out DD at least 5 pts better. *Details:* docs/rounds/round-7.md
- **D1 Risk parity SPY/TLT/GLD:** Month-end weights proportional to 1/63-day vol, no leverage. *Pass bar:* Excess Sharpe, MAR > 60/40; hold-out DD at least 5 pts better. *Details:* docs/rounds/round-7.md
- **D2 Permanent Portfolio (25% SPY/TLT/GLD/cash):** 25% each, rebalanced every January. *Pass bar:* Excess Sharpe, MAR > 60/40; hold-out DD at least 5 pts better. *Details:* docs/rounds/round-7.md
- **P1 India Permanent Portfolio (Nifty/G-sec/gold/cash 25% each):** 25% each Nifty TR, 10y G-sec (yield model), Gold BeES, cash 5.5%; rebalanced every December; monthly data. *Pass bar:* Excess Sharpe, MAR > India 60/40; hold-out DD at least 5 pts better. *Details:* docs/rounds/round-8.md
- **A001 GOLDEN on Nifty Realty:** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A002 GOLDEN on Nifty Bank:** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A003 RSI2 on Nifty Bank:** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A004 TREND200 on Bitcoin:** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A005 TREND200 on UK (EWU):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A006 TREND200 on Australia (EWA):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A007 TREND200 on Dow 30 (DIA):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A008 TSMOM on Developed ex-US (EFA):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A010 TSMOM on Hong Kong (EWH):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A011 GOLDEN on Gold (GLD):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A012 GOLDEN on Nifty Pharma:** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A013 GOLDEN on US corporate bonds (LQD):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A014 TREND50 on India MSCI (INDA):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A015 GOLDEN on China large caps (FXI):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A016 TREND50 on Taiwan (EWT):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A017 TREND200 on Hong Kong (EWH):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A018 TSMOM on US 7-10y Treasuries (IEF):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A019 TREND50 on Brazil (EWZ):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A020 TSMOM on Russell 2000 (IWM):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A021 TREND200 on US high yield (HYG):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A022 RSI2 on Japan (EWJ):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A023 TSMOM on US real estate (VNQ):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A024 GOLDEN on Nifty Energy:** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A025 TSMOM on US high yield (HYG):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A026 TREND200 on Nifty Metal:** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A027 GOLDEN on Bitcoin:** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A028 TREND200 on Nifty Pharma:** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A029 TREND200 on China large caps (FXI):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A030 TREND50 on Dow 30 (DIA):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A031 TSMOM on Bitcoin:** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A032 RSI2 on Russell 2000 (IWM):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A033 TREND50 on Silver (SLV):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A034 RSI2 on Australia (EWA):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A035 TREND200 on Germany (EWG):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **B001 FASTBACK on Nifty Auto:** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B003 FASTBACK on Silver (SLV):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B004 FASTBACK on Bitcoin:** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **A036 GOLDEN on US 20y+ Treasuries (TLT):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A037 TREND50 on China large caps (FXI):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A038 TREND50 on Developed ex-US (EFA):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A039 GOLDEN on Mexico (EWW):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A040 GOLDEN on Nifty IT:** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A041 TREND50 on Japan (EWJ):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A042 TREND50 on Emerging markets (EEM):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A043 TREND200 on Emerging markets (EEM):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A044 RSI2 on Nifty Pharma:** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A045 TREND200 on Brazil (EWZ):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A046 RSI2 on US 20y+ Treasuries (TLT):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A047 TREND50 on UK (EWU):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A048 TREND50 on Gold (GLD):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A049 TSMOM on Taiwan (EWT):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A051 TREND200 on Agriculture (DBA):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A052 TREND200 on Mexico (EWW):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A053 TREND50 on Russell 2000 (IWM):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A054 TREND50 on US 20y+ Treasuries (TLT):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A055 RSI2 on Bitcoin:** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A056 GOLDEN on Commodities (DBC):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A057 RSI2 on India MSCI (INDA):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A059 TREND200 on India MSCI (INDA):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A060 TSMOM on Agriculture (DBA):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **B005 SAFE200 on Australia (EWA):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B006 FASTBACK on US high yield (HYG):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B007 SAFE200 on Developed ex-US (EFA):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B008 FASTBACK on China large caps (FXI):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B009 FASTBACK on Australia (EWA):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B010 FASTBACK on Nifty Realty:** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B011 FASTBACK on Commodities (DBC):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B012 FASTBACK on US 7-10y Treasuries (IEF):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B013 SAFE200 on Nasdaq-100 (QQQ):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B014 FASTBACK on US corporate bonds (LQD):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B015 SAFE200 on Gold (GLD):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B016 VOLFILT on South Korea (EWY):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B017 SAFE200 on India MSCI (INDA):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B018 FASTBACK on Nifty Pharma:** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B019 FASTBACK on US 20y+ Treasuries (TLT):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B020 VOLFILT on Nifty Energy:** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B021 VOLFILT on Nifty Pharma:** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B022 SAFE200 on Mexico (EWW):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B023 FASTBACK on Japan (EWJ):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B024 VOLFILT on S&P 500 (SPY):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **A061 GOLDEN on Japan (EWJ):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A062 TSMOM on Nifty Pharma:** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A063 GOLDEN on S&P 500 (SPY):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A064 TREND50 on US corporate bonds (LQD):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A065 TREND50 on Mexico (EWW):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **B025 SAFE200 on US real estate (VNQ):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B026 Top-3 country rotation (13 country ETFs):** Each month hold the 3 country ETFs with the best 12-1 month return, equal weight. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B028 VOLFILT on US 7-10y Treasuries (IEF):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B029 VOLFILT on Dow 30 (DIA):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B030 FASTBACK on Nifty FMCG:** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B031 VOLFILT on Nifty 50:** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B032 SAFE200 on Bitcoin:** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B033 FASTBACK on Germany (EWG):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B034 FASTBACK on Dow 30 (DIA):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B035 VOLFILT on Nifty Bank:** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B036 FASTBACK on Nifty Metal:** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B037 VOLFILT on Russell 2000 (IWM):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B038 Low-volatility 20 of the Nifty 100 (point-in-time):** Each month hold the 20 Nifty 100 members (as of that date) with the lowest 1-year daily volatility, equal weight. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B039 VOLFILT on Australia (EWA):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B040 VOLFILT on Agriculture (DBA):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B041 FASTBACK on Gold (GLD):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B042 FASTBACK on Hong Kong (EWH):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B043 SAFE200 on Oil (USO):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B044 SAFE200 on Taiwan (EWT):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **A066 RSI2 on Nifty IT:** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A067 GOLDEN on Nifty Auto:** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A068 TREND50 on Nasdaq-100 (QQQ):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A069 RSI2 on Oil (USO):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A070 TSMOM on Nifty Realty:** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **B045 FASTBACK on S&P 500 (SPY):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B046 SAFE200 on Commodities (DBC):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B047 FASTBACK on Taiwan (EWT):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B048 VOLFILT on Developed ex-US (EFA):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **A071 GOLDEN on Australia (EWA):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A072 TREND50 on Nifty Metal:** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A073 TREND50 on Nifty Realty:** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A074 TREND50 on Nifty IT:** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A075 RSI2 on US real estate (VNQ):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A076 RSI2 on US corporate bonds (LQD):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A078 TREND50 on Germany (EWG):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A079 TREND50 on Nifty FMCG:** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A080 TSMOM on Germany (EWG):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A081 RSI2 on Nifty FMCG:** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A082 TREND50 on US real estate (VNQ):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A083 GOLDEN on Emerging markets (EEM):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A084 RSI2 on Developed ex-US (EFA):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A085 TREND200 on Developed ex-US (EFA):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A086 TREND200 on US 7-10y Treasuries (IEF):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A087 TREND200 on US real estate (VNQ):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A088 RSI2 on Hong Kong (EWH):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A089 TREND50 on Hong Kong (EWH):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A090 TSMOM on Nifty Bank:** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **B049 VOLFILT on US real estate (VNQ):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B050 FASTBACK on Nifty 50:** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B051 VOLFILT on India MSCI (INDA):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B052 FASTBACK on Mexico (EWW):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B053 VOLFILT on Emerging markets (EEM):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B054 SAFE200 on South Korea (EWY):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B055 SAFE200 on China large caps (FXI):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B056 VOLFILT on Nifty Realty:** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B057 FASTBACK on Agriculture (DBA):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B058 VOLFILT on Mexico (EWW):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B059 VOLFILT on Japan (EWJ):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B060 VOLFILT on US 20y+ Treasuries (TLT):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B061 VOLFILT on Hong Kong (EWH):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B062 VOLFILT on Oil (USO):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B063 FASTBACK on Oil (USO):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B064 VOLFILT on Germany (EWG):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B065 VOLFILT on Nifty Metal:** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B066 VOLFILT on Canada (EWC):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B067 FASTBACK on Nasdaq-100 (QQQ):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B068 FASTBACK on UK (EWU):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **A091 RSI2 on Canada (EWC):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A092 GOLDEN on Agriculture (DBA):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A093 RSI2 on US 7-10y Treasuries (IEF):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A094 GOLDEN on Developed ex-US (EFA):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A095 TREND50 on Agriculture (DBA):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A096 TREND50 on S&P 500 (SPY):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A097 TSMOM on Canada (EWC):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A098 TREND50 on South Korea (EWY):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A099 TREND50 on Commodities (DBC):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A100 TREND200 on Commodities (DBC):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A101 TREND50 on Oil (USO):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A102 TSMOM on Dow 30 (DIA):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A103 RSI2 on Agriculture (DBA):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A104 GOLDEN on UK (EWU):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A105 TREND50 on Nifty Bank:** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A106 RSI2 on UK (EWU):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A107 RSI2 on South Korea (EWY):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A108 TREND200 on Canada (EWC):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A109 TSMOM on Nifty Auto:** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A110 RSI2 on Nifty Realty:** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **B069 Top-3 Indian sector rotation (8 Nifty sectors):** Each month hold the 3 Nifty sector indices with the best 12-1 month return, equal weight. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B070 SAFE200 on Canada (EWC):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B071 FASTBACK on Brazil (EWZ):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B072 FASTBACK on Nifty Bank:** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B073 FASTBACK on India MSCI (INDA):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B074 VOLFILT on Gold (GLD):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B075 SAFE200 on Hong Kong (EWH):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B076 SAFE200 on Germany (EWG):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B077 VOLFILT on Nifty IT:** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B078 VOLFILT on Silver (SLV):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B079 FASTBACK on Nifty Energy:** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B080 FASTBACK on Canada (EWC):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B081 SAFE200 on UK (EWU):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B082 VOLFILT on Commodities (DBC):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B083 VOLFILT on UK (EWU):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B084 VOLFILT on Bitcoin:** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B085 FASTBACK on Developed ex-US (EFA):** Hold while close is above the lower of SMA50 and SMA200 (fast re-entry), else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B086 SAFE200 on Japan (EWJ):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B087 SAFE200 on Dow 30 (DIA):** Hold while close > SMA200, else US 7-10y Treasuries (IEF) instead of cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **B088 VOLFILT on Brazil (EWZ):** Hold while close > SMA200 and 20-day volatility is below its 80th percentile of the past year, else cash. *Pass bar:* t > 3.78; xSharpe beats benchmark full and 2022+; drawdown criterion. *Details:* docs/rounds/auto-research-2.md
- **A111 TSMOM on Brazil (EWZ):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A112 RSI2 on Nifty Auto:** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A113 TREND50 on Nifty Pharma:** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A114 TREND50 on Canada (EWC):** Hold while the close is above its 50-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A115 RSI2 on Nifty Metal:** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A116 RSI2 on Germany (EWG):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A117 TREND200 on Taiwan (EWT):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A118 GOLDEN on Germany (EWG):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A119 GOLDEN on US high yield (HYG):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A120 TSMOM on Nifty 50:** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A121 GOLDEN on South Korea (EWY):** Hold while the 50-day SMA is above the 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A122 TSMOM on Japan (EWJ):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A123 TREND200 on South Korea (EWY):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A124 TREND200 on US 20y+ Treasuries (TLT):** Hold while the close is above its 200-day SMA, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A125 RSI2 on Commodities (DBC):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A126 TSMOM on Commodities (DBC):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A127 RSI2 on Emerging markets (EEM):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A128 TSMOM on Emerging markets (EEM):** Hold while the close is above its level 252 trading days ago, else cash. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md
- **A129 RSI2 on Gold (GLD):** Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5. *Pass bar:* timing t > 3.68; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller. *Details:* docs/rounds/auto-research.md

## Mistakes we made and the rule each one created

| # | When | Mistake | Impact | Fix | Rule now |
|---|---|---|---|---|---|
| E1 | 2026-12-12 (round 1) | Survivorship bias: tested on today's large caps | About two-thirds of v1's edge was fake (+0.45R became +0.18R) | Re-ran on point-in-time Nifty-100 membership | Only use point-in-time universes for stock tests |
| E2 | 2026-12-12 (round 1) | Yahoo NIFTYBEES data has split errors | Benchmark would have been wrong | Used the Nifty index plus a 1.3% dividend approximation | Sanity-check every price series for jumps |
| E3 | 2026-12-12 (round 3) | yfinance re-adjusts dividend history between downloads | U1 replay changed from +23.88% to +23.75% | Proved it was the data, not the code, by re-running the old engine | Cache data and note download dates; small drift is not a bug |
| E4 | 2026-12-12 (round 4) | Ignored Indian crypto tax at first | C1 looked far better than it is | Added the tax note: 30% tax, no loss set-off, 1% TDS | Always estimate after-tax results for India |
| E5 | 2026-12-13 (round 5) | Feature calendar misalignment (M3 beta mostly blank) | Rows dropped; training set tiny; out-of-sample period started late | Fixed alignment and re-ran M3 once, disclosed | Print feature coverage per year before the official run |
| E6 | 2026-12-13 (round 5) | Compared raw Sharpe for a mostly-cash strategy | A fake edge (Sharpe 1.1-1.4) appeared | Switched to excess-over-cash Sharpe | Judge timing strategies on excess Sharpe |
| E7 | 2026-12 (round 2-5) | Temptation to promote post-hoc winners (low-vol, U3 hold-out, M1 at 0.55) | Would have shipped lucky results | Recorded them as 'watch', never 'pass' | A post-hoc finding needs a new pre-registered test on new data |
| E8 | 2026-12-13 (round all) | Over-counted tests in a summary to the user ('30+' instead of 18) | Overstated how much was tested | Created this registry as the single source of truth | Quote counts only from research/registry.csv |
| E9 | 2026-12-13 (round 7) | No sub-period check was pre-registered; T1's test starts at the 2000 bubble peak | A start date at a crash flattered a trend rule; from 2003 it would fail | Ran a regime table after the result and labelled T1 'pass (fragile)' | Every test pre-registers a regime table (5-year blocks, bull/bear) as standard robustness |
| E10 | 2026-12-13 (round 8) | Copied an absolute '5 points better drawdown' bar from daily US tests onto monthly Indian data with a calm hold-out | P1 cut the hold-out drawdown by 45% (-4.8% vs -8.8%) yet failed; the bar meant something different at this scale | Verdict kept as FAIL; P1 on the watch list | Drawdown criteria are relative (e.g. at least 30% smaller) or sized from the training period, never copied across scales |
| E11 | 2026-12-13 (round 8) | Yahoo's Indian ETF prices had bad prints (GOLDBEES -99% for 2 days in Dec 2019; LTGILTBEES +19%/-16% in Mar 2020); my first filter then froze the gilt price after a genuine +7% jump | The P1 paper replay showed a -26% MaxDD instead of about -11%; then a stuck gilt price | Spike filter against a 5-day centred median (removes isolated spikes, keeps persistent moves); replay matches the backtest (CAGR 10.7% vs 11.1%, month-end DD -5.1% vs -4.8%) | Every new data source gets a biggest-moves check before use, and every cleaning filter gets checked for what it changed |

## How every test is built (the method)

1. **Idea with evidence.** A published study or a well-known effect, never a pattern spotted on a chart.
2. **Rules written before the run** in a ROUNDn.md file: entries, exits, costs, benchmark and pass bar.
3. **Honest data:** point-in-time universes, realistic costs, fills at the next open or signal close, and tax noted.
4. **Walk-forward or hold-out:** 2022+ data is the final exam and is never used for design.
5. **Run once.** Bugs may be fixed and re-run, but only with disclosure, and never to change the result.
6. **Record everything here,** failures included. A post-hoc idea goes to the watch list, not the pass list.
7. **Passes go to paper trading** for 6+ months before any real-money discussion.
