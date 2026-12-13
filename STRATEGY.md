# Strategy v1 — Evidence-Based Trend Following on NSE Stocks

> **STATUS: FAILED VALIDATION (2026-12-12).** On a survivorship-bias-free universe, 2016-now: 2.2% CAGR vs 13.1% for the Nifty; hold-out expectancy +0.13R. See backtest/RESULTS.md. Do not trade.

Every rule cites the finding that motivated it (§ numbers refer to `knowledge/00_verified_research.md`, plus files 08 and 09).

## Why this and not intraday/F&O scalping
| Evidence | Consequence |
|---|---|
| HFT races go to a few co-located firms in microseconds (08) | No intraday micro-edges; trade on **daily** bars |
| 93% of retail F&O traders lost money FY22-24 (09) | **Cash/delivery segment only** in v1 |
| 1-12-month momentum is the most robust published effect, and it shows up in Indian stocks too (§2, §3) | Trade *with* medium-term trend |
| Fast 20-day Turtle breakouts stopped working after the early 1990s; slower versions with a trend filter held up (§1) | Use **slower** breakouts plus a long-term trend filter |
| Best indicator rules fail data-snooping tests (§4, §5) | **Few rules, fixed in advance**, no parameter tuning on the test period |
| Risk control is the near-universal lesson of the great traders (§7, §8, §1) | Fixed-fraction risk, ATR stops, Turtle drawdown rule |

## Rules
**Universe:** liquid NSE stocks (Nifty 200 or similar), price ≥ ₹100, 20-day average traded value ≥ ₹20 crore.

**Market regime filter:** take new longs only when Nifty 50 closes above its 200-day SMA (in the spirit of the 50/300 trend filter in §1 and O'Neil's "M").

**Stock filters (all must pass):**
1. 12-month return > 0, i.e. time-series momentum (§2)
2. 50-day SMA > 200-day SMA, and close > 200-day SMA
3. Close within 25% of the 52-week high

**Entry:** daily close above the prior 55-day high (Turtle System 2 length), on volume ≥ 1.5 × its 20-day average (08: order-flow confirmation). Place a limit order at the next open; skip if the stock gaps up more than 1 ATR above the breakout level (don't chase).

**Initial stop:** entry − 2 × ATR(20) (Turtle 2N, §1).

**Exit:** whichever comes first:
- close below the 20-day low (Turtle System 2 exit)
- close below entry − 2 ATR (initial stop)
- trailing stop: highest close since entry − 3 × ATR(20)

There is no fixed target. For the agent's R:R check, the "target" is a nominal 3R reference.

**Position sizing (§1, §8):** shares = (equity × 0.5%) / (2 × ATR). Max 8 positions, max 2 per sector. No pyramiding in v1 (keep it simple).

**Drawdown rule (Turtle, §1):** for every 10% fall in equity from its peak, size as if the account were 20% smaller.

**Capital split (from Buffett's 2013 advice, knowledge/10):** most long-term savings go into a low-cost broad index fund, accumulated steadily and never sold on bad news. Only a small, pre-decided slice (for example 10-20%) goes to this trading strategy.

**Quality veto (Buffett's "gruesome business" test, knowledge/10 §1):** the agent SKIPs breakouts in companies with persistently low ROCE, high debt, heavy capex for little return, or governance red flags.

**The Claude agent's role:** a veto layer, not an entry generator. It checks news risk, results dates, and sector concentration, and it can only turn a TAKE into a SKIP.

## Validation before any real money
1. Backtest from 2010 to now with brokerage, STT, stamp duty and 0.1% slippage per side. **Keep 2022 onward hidden** until the rules are frozen.
2. Compare with buy-and-hold Nifty 50 / Nifty 200 Momentum 30 on CAGR, max drawdown and MAR. If it doesn't beat holding the index after costs, don't trade it.
3. Expect: win rate around 35-45%, long flat periods, and occasional large winners carrying the result (the trend-following profile in §1).
4. Paper trade for at least 3 months (about 30+ signals), then go live at ¼ size.

## What this strategy is not
- Not proven on Indian data by me. The research supports the *ingredients*; the combination must be backtested.
- Not HFT, not intraday, not options.
- Not advice. Its only job is to generate suggestions you approve.
