# Automated research, queue 2 (pre-registered 2026-12-15, before any run)

Queue 1 (`auto-research.md`) tests five simple timing rules on 39 markets. After 29 of its tests, the [why report](../../research/WHY_REPORT.md) showed two recurring problems:
- strategies **missed rallies** while sitting in cash;
- in crashes they often **lost more than just holding**, because they sold late and bought back late.

Queue 2 tests new ideas aimed at those problems, plus two ideas of a different kind: choosing *between* markets, and low-volatility stocks. The ideas came from the why report. **No queue 2 rule was run on real data before this document and `research/auto_queue2.csv` were committed.** The code was checked only on random synthetic prices. Queue 1 is unchanged and keeps its own bar.

## Single-asset templates (code: `agent/signals.py`)

| Template | Idea | Rule (decided at the close, held the next day) | Markets |
|---|---|---|---|
| VOLFILT | Avoid the most violent periods | Hold while close > SMA200 **and** 20-day volatility is below its 80th percentile of the previous 252 days, else cash | all 39 queue-1 markets |
| FASTBACK | Re-enter faster after a sell | Hold while close > the lower of SMA50 and SMA200, else cash | all 39 |
| SAFE200 | Earn something while out | TREND200, but when out hold US 7-10y Treasuries (IEF) instead of cash | the 25 US-listed non-bond markets: US, international, commodities, VNQ, Bitcoin |

Costs, cash, the data checks, the period and the hold-out are as in queue 1. For SAFE200:
- a switch costs two trades (sell one asset, buy the other);
- the timing test uses the asset's return minus IEF's.

**PASS (all four):**
1. Timing t > **3.78**.
2. Excess Sharpe beats buy-and-hold over the full period.
3. Excess Sharpe beats buy-and-hold in the 2022+ hold-out.
4. MaxDD is at least 30% smaller than buy-and-hold's.

## Portfolio strategies (code: `agent/portfolios.py`)

All three rebalance at the last close of each month, equal weight and fully invested. Each benchmark is an **equal-weight portfolio of every eligible member of the same universe**, so the test isolates the *choice*, not the market.

| Id | Rule | Universe | Cost | Cash rate (for Sharpe) |
|---|---|---|---|---|
| ROT_COUNTRY | Hold the 3 with the best 12-1 month return (from 252 to 21 trading days ago) | SPY, EWJ, EWG, EWU, EWZ, FXI, INDA, EWY, EWT, EWA, EWC, EWH, EWW | 0.05%/side | T-bills |
| ROT_INDIA_SECTOR | Same rule | Nifty Bank, IT, Pharma, Auto, FMCG, Metal, Energy, Realty | 0.10%/side | 5.5% |
| LOWVOL_N100 | Hold the 20 with the lowest 252-day daily volatility | Nifty 100 members **as of each date** (point-in-time list, `backtest/pit/`), 2016 onwards | 0.10%/side | 5.5% |

- A symbol is **eligible** once it has 253 days of prices. A portfolio starts once at least 6 symbols (and more than the number it picks) are eligible.
- Costs are charged on turnover.
- **Bad prints:** each price series is cleaned with the 5-day-median spike filter (drop a price more than 25% away from its centred 5-day median, then forward-fill), as in lesson E11.
- **Data check:** at least 1,000 trading days before 2022. LOWVOL_N100 starts in 2016 because that's when the point-in-time list starts, so it has about 1,500.
- **Known bias:** a few Nifty 100 members that were later delisted have no Yahoo prices. They're missing from both the strategy and the benchmark, and the output reports how many there are.

**PASS (all four):**
1. A t-test of the **monthly** return difference (strategy minus benchmark) gives t > **3.78**.
2. Excess Sharpe beats the benchmark over the full period.
3. Excess Sharpe beats the benchmark in the 2022+ hold-out.
4. MaxDD is no more than 10% deeper than the benchmark's (relative).

## Size of the programme and the bar

- 39 (VOLFILT) + 39 (FASTBACK) + 25 (SAFE200) + 3 portfolios = **106 tests**.
- Planned total: 27 earlier tests + 190 in queue 1 + 106 in queue 2 = 323 tests.
- Bonferroni then gives **t > 3.78**, fixed now for all of queue 2.
- The order is shuffled once with seed 2027 and stored in `research/auto_queue2.csv`.
- Ids run B001–B106.

## Schedule and actions

- **Every Saturday:** run the next **12** queue-2 tests after queue 1's 15, so queue 2 finishes in about 9 weeks.
- **Results:** each test writes `backtest/results/auto/B###.txt` and one registry row (round `auto2`). The why report covers the single-asset tests.
- **A PASS goes into paper trading automatically**, using the same code:
  - single-asset templates trade like queue 1;
  - SAFE200 holds IEF when out;
  - portfolios rebalance monthly at the last close.
- **Daily:** RED strategies are auto-paused, as before.
- **New ideas** need a new queue and a new document. This one is never edited.

## Disclosure (added after the pre-registration commit)

After the queue was committed, one test of each kind (VOLFILT, FASTBACK, SAFE200 and the three portfolios) was **smoke-tested** on real data. The script printed only "OK" or an error, never a result, and saved nothing. No rule, market or criterion changed afterwards. The smoke test showed that 14 old Nifty 100 members (for example HDFC Ltd, Mindtree and Cairn India) have no Yahoo prices. This is the known bias listed above.

## Schedule change (2026-12-15)

At the user's request, the research now runs **every day** instead of every Saturday: 5 queue-1 tests and 4 queue-2 tests a day (`.github/workflows/research.yml`). Only the pace changed. Every test, rule, bar and the queue order stay exactly as registered. Each day's Telegram summary includes a lesson of the day from the why report. When the queues are about a week from running out, it also asks for the next pre-registered queue, so the daily research doesn't stop.
