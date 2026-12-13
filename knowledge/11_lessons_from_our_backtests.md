# 11 — Lessons From Our Own Failed Strategies (2026-12-12)

The agent must treat these as hard-won evidence on Indian large caps, 2016-2026.

## Mistakes in testing (and the fixes)
1. **Survivorship bias:** testing on today's large caps made v1 look 3× better than reality (expectancy +0.48R → +0.18R). *Always use point-in-time index membership.*
2. **Bad benchmark data:** the Yahoo NIFTYBEES series has split errors (2010, 2019). *Sanity-check every series for >35% one-day jumps.*
3. **Backtests decay after launch:** most NSE strategy indices did noticeably worse after launch than in their backtests (Lalwani 2022, *Applied Finance Letters*). *Rules first, run once, judge on a hold-out (2022+).*
4. **Multiple testing:** each extra variant raises the odds of a fluke. *Count every trial and raise the bar (Bonferroni / Deflated Sharpe).*

## Why v1 (55-day breakout) failed
- Stop-outs averaged **−1.25R, not −1R**: gaps jump through stops, and next-open exits add slippage.
- Trades that died within 14 days cost **−125R** in total; longer trades made +196R. Most breakouts in large caps fail fast.
- Costs and slippage were about **0.12R per trade**, against an edge of only 0.18R.
- Market volatility at entry made no meaningful difference (expectancy 0.15-0.22R in every regime), so a volatility filter would not have saved it.

## Why v2 (12-1 momentum rotation) failed
- **No gross premium** in the Nifty 100 over 2016-2026, even at zero cost (consistent with the 2024 Nifty 500 study).
- Its worst relative months were **sharp rebounds** (Jun 2020, Nov 2020, Jan-Feb 2023): the classic *momentum crash* (Daniel & Moskowitz 2016). Volatility-scaling may help (Barroso & Santa-Clara 2015), but evidence is mixed after look-ahead correction.
- Turnover of 587% a year made it expensive.

## Round 2 (docs/rounds/round-2.md): low-vol, index timing, both combined; all failed their pre-set bars
- **Low-vol 30:** matched index returns (13.8% vs 13.1%) with a much smaller drawdown (−28% vs −38%), but showed no significant excess over equal weight. Useful as a *lower-risk core holding* (via an index fund), not as alpha.
- **10-month trend timing on the Nifty:** cut drawdowns but cost about 4 points a year, because cash missed fast V-shaped recoveries (2019, 2020).

## Round 3 (docs/rounds/round-3.md): US and multi-market, 6 tests, t-bar 2.65; 2 passed
- **PASSED: multi-asset trend (SPY/EFA/IEF/VNQ/DBC, 10-month SMA):** max DD −14.5% vs −47% for buy-and-hold, at about 1 point lower CAGR. A drawdown reducer.
- **PASSED: RSI(2) dip-buying on SPY in uptrends:** +0.49% net per trade, t = 4.83, positive in every 5-year block; weaker in the hold-out (+0.23%). Edge per trade is real; total return is low because it is rarely invested.
- Failed: dual momentum (lucky lookback, as critics warned), sector momentum (only a recent lucky streak), US turn-of-month.
- **Near miss: India turn-of-month** (t = 2.32): watch it; don't trade it yet.
- Pattern: what survives is **diversified trend for risk control** and **short-term mean reversion in broad indices**. Stock-picking rules on large caps did not survive.

## Round 4 (docs/rounds/round-4.md): crypto and gold, 4 tests, t-bar 2.5; 2 passed
- **PASSED: BTC above 50-day SMA, else cash:** t = 3.24, robust across MAs 20-200 and an extra day of lag; MaxDD −58% vs −83%. In India, the 30% tax with no loss set-off erases the return edge; only the drawdown cut remains.
- **PASSED: 20% gold (in INR) with 80% Nifty, rebalanced yearly:** same CAGR, MaxDD −29% vs −38%, correlation about 0. A diversifier, not a trade.
- Failed: BTC weekly momentum (the published effect did not survive here); gold 10-month trend (diversification beat timing for gold).
- Pattern holds: trend filters cut drawdowns in volatile assets; uncorrelated assets help more than clever timing; taxes and costs can erase small edges, so always model them.

## Round 5 (docs/rounds/round-5.md): machine learning on India, 3 tests, t-bar 2.4; 0 passed
- **Gradient-boosting model, walk-forward, fixed parameters.** Nifty next-day direction was 53.0% accurate vs 53.5% for "always up". Bank Nifty did worse than a coin flip. Monthly Nifty-100 stock picking lost to equal-weight by 0.35%/month.
- **ML found only known short-term effects:** yesterday's move, the US session's follow-through, and volatility. They live in the overnight gap and vanish at realistic costs (0.10% per side) or with next-open fills.
- **A "high-confidence only" variant looked great (Sharpe 1.1–1.4)** until Sharpe was measured above the cash rate. Sitting in cash at 5.5% made it look smooth.
- **Lesson:** more model complexity doesn't create an edge where the data has none. Free daily data is fully arbitraged. HFT firms win on speed and market microstructure, not on smarter models of daily bars.

## Round 6 (docs/rounds/round-6.md): do the winners travel? 4 tests, t-bar 3.05; 0 passed
- **U4's dip-buying didn't work on Nifty** (t 0.81), and **volatility management didn't work on Nifty** either. Both are Indian-index timing ideas, which have now failed in rounds 2, 5 and 6.
- **The Ethereum 50-day trend was a near miss** (t 2.63). Trend keeps helping in crypto, which has extreme crashes. It's on the watch list.
- **Diversification keeps showing up.** Nifty + gold + S&P 500 in INR beat Nifty alone on both return and drawdown, though partly because the rupee weakened.

## Round 7 (docs/rounds/round-7.md): trend and diversification on new data, 4 tests; 2 passed
- **D2, the Permanent Portfolio (25% each in stocks, long bonds, gold and cash), passed robustly.** Half the drawdown of 60/40 (−17% vs −31%) for about 1 point less return a year, and it survived 2022 when stocks and bonds fell together.
- **T1, the Nasdaq 200-day trend, passed but is fragile.** Its edge comes from the 2000–02 crash at the start of the test. From 2003 it lags buy-and-hold. It's crash insurance, not a return booster.
- **Risk parity and oil+silver trend narrowly failed the hold-out drawdown bar.**
- **Process lesson (E9):** always pre-register a sub-period table. A test that starts at a crash peak flatters any trend rule.

## Round 8 (docs/rounds/round-8.md): India Permanent Portfolio, 1 test; failed on a technicality
- **25% each in Nifty, G-sec, gold and cash kept every drawdown under 5%** (monthly data), including COVID (−4.5% vs Nifty −28%). It made 9.4% a year vs Nifty's 12.9%.
- **It failed only the absolute "5 points" hold-out drawdown bar** (−4.8% vs −8.8%). It's on the watch list, to be judged on new data.
- **Lesson E10:** size drawdown criteria relative to the benchmark, not with a fixed number of points.

## Rules the agent now follows
- Judge timing strategies on excess-over-cash Sharpe.
- Don't promise or chase daily-income targets. The realistic target is a long-run return above the index with smaller drawdowns.
- Be skeptical of breakout entries on large caps; expect most to fail within two weeks.
- Model the real stop loss as about 1.25R when sizing.
- Never recommend a strategy that hasn't passed a point-in-time, pre-registered, hold-out test.
