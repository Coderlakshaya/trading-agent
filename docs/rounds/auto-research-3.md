# Automated research, queue 3 (pre-registered 2026-12-16, before any run)

Queues 1 and 2 ran 226 tests by 2026-12-16 and produced one pass: **A106, RSI2 on UK (EWU)**, which is now in paper trading. Three things in those results pointed at where to look next:

- **The RSI2 dip-buying rule** was the strongest template by median t. Its best results were in Europe: UK passed at t 3.84, Germany reached t 2.57.
- **Trend rules on Indian cyclical sectors** came closest among the trend tests:
  - Nifty Realty TREND50, t 3.27;
  - Nifty IT TREND50, t 2.10;
  - Nifty Metal FASTBACK, t 2.70.
- **Low-volatility Nifty 100 (B038)** had about the same return as its benchmark but a much smaller drawdown. It failed because queue 2 judged it on *extra return*, which is not what a low-risk strategy aims for.

Queue 3 tests these ideas on **markets they have never been tested on**, plus a few low-risk portfolios judged on criteria that fit them. Because the ideas were chosen after seeing queue 1 and 2 results, the old markets are not retested: a repeat on the same data would be fitting, not testing.

**No queue 3 rule was run on real data before this document and `research/auto_queue3.csv` were committed.** The code was only smoke-tested on real data, with results hidden (see the disclosure below). Queues 1 and 2 are unchanged.

## New markets (33, never tested before)

| Group | Markets |
|---|---|
| Europe (8) | France EWQ, Italy EWI, Spain EWP, Switzerland EWL, Netherlands EWN, Sweden EWD, Belgium EWK, Europe VGK |
| Other countries (8) | Singapore EWS, Malaysia EWM, South Africa EZA, Thailand THD, Chile ECH, Turkey TUR, Indonesia EIDO, Poland EPOL |
| India (8) | Nifty PSU Bank, Infrastructure, PSE, Consumption, MNC, Financial Services, Next 50, Nifty 500 |
| US sectors (9) | XLK, XLF, XLE, XLV, XLY, XLP, XLI, XLB, XLU |

Nifty Media and Nifty Services were dropped before registration because Yahoo has no prices for them.

## Single-asset tests (code: `agent/signals.py`)

| Template | Rule (decided at the close, held the next day) | Markets | Tests |
|---|---|---|---|
| RSI2 | Unchanged from queue 1: buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5 | the 33 new markets | 33 |
| TREND50 | Unchanged from queue 1: hold while close > SMA50, else cash | the 33 new markets | 33 |
| TREND100 | **New:** hold while close > SMA100, else cash | all 18 Indian indices: the 10 from queue 1 plus the 8 new ones | 18 |

TREND100 on the 10 old Indian indices is a new rule on old data. It's included because the trend-on-Indian-sectors idea needs a length between the 50- and 200-day versions already tested. It's counted in the bar like every other test.

- **Costs, cash, data checks, period and hold-out:** as in queue 1.
- **PASS (all four), as in queue 2:**
  1. Timing t > **3.84**.
  2. Excess Sharpe beats buy-and-hold over the full period.
  3. Excess Sharpe beats buy-and-hold in the 2022+ hold-out.
  4. MaxDD is at least 30% smaller than buy-and-hold's.

## Low-risk portfolios (code: `agent/portfolios.py`)

| Id | Rule (month-end rebalance) | Universe | Cost | Cash rate |
|---|---|---|---|---|
| RISKPAR_GLOBAL | Weight each eligible ETF by 1 / its 252-day daily volatility | SPY, EFA, EEM, TLT, IEF, GLD, DBC, VNQ | 0.05%/side | T-bills |
| RISKPAR_INDIA_SECTOR | Same rule | 14 Nifty sectors: Bank, IT, Pharma, Auto, FMCG, Metal, Energy, Realty, PSU Bank, Infrastructure, PSE, Consumption, MNC, Financial Services | 0.10%/side | 5.5% |
| LOWVOL_INDIA_SECTOR | Hold the 4 with the lowest 252-day volatility, equal weight | the same 14 | 0.10%/side | 5.5% |
| LOWVOL_US_SECTOR | Hold the 3 with the lowest 252-day volatility, equal weight | the 9 US sector ETFs | 0.05%/side | T-bills |

- **Benchmark:** an equal-weight portfolio of every eligible member of the same universe.
- **Mechanics as in queue 2:** eligibility after 253 days of prices, at least 6 eligible members, the spike filter, and at least 1,000 trading days before 2022.
- **Low-volatility Nifty 100 is not retested.** Judging B038 again under new criteria after seeing its result would be changing the rules to fit the outcome.

**PASS (all four).** These criteria were written for strategies that aim for *the same return with less risk*:
1. Excess Sharpe is higher than the benchmark's. The test is Jobson-Korkie with Memmel's correction, on monthly excess returns, and must give z > **3.84**.
2. Excess Sharpe beats the benchmark in the 2022+ hold-out.
3. MaxDD is at least 20% smaller than the benchmark's (relative).
4. CAGR is no more than 2 percentage points below the benchmark's.

## Size of the programme and the bar

- 33 (RSI2) + 33 (TREND50) + 18 (TREND100) + 4 portfolios = **88 tests**.
- Planned total: 323 tests before queue 3 + 88 = 411.
- Bonferroni then gives **3.84**, fixed now for all of queue 3.
- The order is shuffled once with seed 2028 and stored in `research/auto_queue3.csv`.
- Ids run Q001–Q088. The prefix is Q because the registry already uses C and D for other strategies.

## Schedule and actions

- **Daily:** queue 3 takes queue 2's place in the daily run, at 4 tests a day after queue 1's 5. It finishes in about 3 weeks.
- **Results:** each test writes `backtest/results/auto/Q###.txt` and one registry row (round `auto3`). The why report covers the single-asset tests.
- **A PASS goes into paper trading automatically**, using the same code (portfolios rebalance monthly). RED strategies are auto-paused, as before.
- **New ideas** need a new queue and a new document. This one is never edited; later notes are added below it.

## Disclosure

Before registration, the queue-3 code was smoke-tested on real data, one test of each kind:
- RSI2 on EWQ, TREND50 on XLK and TREND100 on Nifty PSE;
- the four low-risk portfolios.

The script printed only "OK" or an error, never a result, and saved nothing. A data check before registration printed only each new market's history length and largest daily move, to apply the existing data rules. Nifty Media and Nifty Services were dropped for having no prices.
