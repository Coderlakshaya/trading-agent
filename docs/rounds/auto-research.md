# Automated research (pre-registered 2026-12-14, before any run)

From now on, a weekly job tests strategies **by itself**, and nobody looks at the results first. This document fixes every rule in advance. The queue of tests is generated once, from fixed templates and markets, and committed to git *before* the first run (`research/auto_queue.csv`), so the git history proves that nothing was chosen after seeing results.

**What "automatic improvement" means here.** The machine never changes a strategy's rules to fit past data, because that manufactures lucky winners (see `research/mistakes.csv`). Instead, the system evolves by selection:
1. New ideas are tested on new markets.
2. Ideas that pass go into paper trading automatically.
3. Live strategies that go RED (a drawdown beyond 1.25× their backtest) are paused automatically, and you're told.

New templates can be added later, but only as a new, separately registered queue, never by editing this one.

## Templates (code: `agent/signals.py`)

| Template | Family | Rule (decided at the close, held the next day) |
|---|---|---|
| TREND200 | trend | Hold while the close is above its 200-day SMA, else cash |
| TREND50 | trend | Hold while the close is above its 50-day SMA, else cash |
| GOLDEN | trend | Hold while the 50-day SMA is above the 200-day SMA, else cash |
| TSMOM | momentum | Hold while the close is above its level 252 trading days ago, else cash |
| RSI2 | mean reversion | Buy when close > SMA200 and RSI(2) < 10; sell after a close above SMA5 |

All trades are at the close (market-on-close). This is the same convention for every template, which keeps the tests comparable. For RSI2 it differs from U4's next-open fills.

## Markets (39)

| Group | Symbols |
|---|---|
| US | SPY, QQQ, IWM, DIA |
| International | EFA, EEM, EWJ, EWG, EWU, EWZ, FXI, INDA, EWY, EWT, EWA, EWC, EWH, EWW |
| India | ^NSEI, ^NSEBANK, ^CNXIT, ^CNXPHARMA, ^CNXAUTO, ^CNXFMCG, ^CNXMETAL, ^CNXENERGY, ^CNXREALTY, ^NSEMDCP50 |
| Commodities | GLD, SLV, USO, DBA, DBC |
| Bonds | TLT, IEF, HYG, LQD |
| Real estate | VNQ |
| Crypto | BTC-USD |

There are 5 × 39 = 195 combinations. Four of them were already tested by hand, so they're marked as duplicates and not re-run:
- TREND200 on QQQ (T1)
- RSI2 on SPY (U4)
- RSI2 on ^NSEI (I1)
- TREND50 on BTC-USD (C1)

TREND200 on ^NSEI is also excluded, because it's close to round 2's B. That leaves **190 tests**, run in a fixed, pre-shuffled order (seed 2026), so markets and templates mix from the first week.

## Costs, cash and periods

- **Costs per side:**
  - US and international ETFs, commodities, bonds, real estate: 0.05%
  - Indian indices: 0.10%
  - crypto: 0.15%
- **Cash:**
  - US-listed assets and crypto earn T-bills (^IRX).
  - Indian indices earn 5.5% a year.
- **Period:** from the first date with a valid signal to the latest data.
- **Hold-out:** 2022-01-01 onwards.
- **Annualization:** 252 days a year, or 365 for crypto.

## PASS: all four criteria

The significance bar is fixed **now** for the whole planned programme: 27 earlier tests plus 190 automated ones is 217 tests, so Bonferroni gives **t > 3.68**.

1. **Timing edge:** a Welch t-test of the asset's next-day return when the strategy is in the market versus out of it must give t > 3.68.
2. **Full period:** excess Sharpe over cash must beat buy-and-hold's.
3. **Hold-out (2022+):** excess Sharpe must beat buy-and-hold's.
4. **Drawdown:** the full-period max drawdown must be **at least 30% smaller** than buy-and-hold's. This is relative, per lesson E10.

## Data checks (before any result is computed)

A test is **skipped**, not passed or failed, if:
- there are fewer than 2,000 trading days before 2022; or
- a single daily move is beyond 40% (or 60% for crypto). Such a move is likely a bad print (lesson E11).

Skipped tests are listed in the queue with the reason. They don't enter the registry.

## Reported but never used for the verdict

- A regime table of 5-year blocks (lesson E9).
- CAGR and MaxDD for the strategy and for buy-and-hold.

## Schedule and actions

- **When:** every Saturday, GitHub Actions runs the next **15** tests from the queue (`.github/workflows/research.yml`).
- **For each test:**
  - The output is saved to `backtest/results/auto/<id>.txt`.
  - One row is added to `research/registry.csv`.
  - `research/RESEARCH_LOG.md` is rebuilt.
- **A PASS** is added to paper trading automatically: $100,000 virtual, or ₹1,00,000 for Indian indices. It uses the same template code.
- **Telegram:** a weekly summary of what was tested, what passed, and the bar.
- **Every day:** a paper strategy whose drawdown goes beyond 1.25× its backtest max drawdown (RED) is **paused automatically**. It still exits positions but takes no new entries, and you get a Telegram message. Only you can resume it.
- **When it ends:** after about 13 weeks the queue is empty and the job reports that. A new queue needs a new pre-registration document.

## Disclosure

Before the first official run, the runner was code-tested with `--dry-run` on the first three queue entries (A001–A003). That run saves nothing. No rule, template, market or criterion was changed afterwards. The official results for A001–A003 come from the first scheduled or manual run, like every other test.

## Why report (added 2026-12-14, after the first batch; descriptive only)

After each Saturday batch, `backtest/why_report.py` writes `research/WHY_REPORT.md` and sends a short Telegram summary. It covers:
- pass rates and median timing t by template and asset class;
- which criteria tests failed on;
- each strategy's worst drawdown: whether it was a crash, a whipsaw, high volatility or a slow grind, and whether the strategy lost more or less than just holding;
- its worst 12 months against buy-and-hold: whether it missed a rally in cash, got whipsawed, or was partly in cash;
- the major events from the fixed list in `research/events.csv` during which it lost more than 5%.

The report changes no verdict, rule, template or queue entry. Events that overlap a loss are hypotheses about the cause, not proof. An idea the report suggests can only be tested as a new, separately pre-registered queue.

## Schedule change (2026-12-15)

At the user's request, the research now runs **every day** instead of every Saturday: 5 queue-1 tests and 4 queue-2 tests a day (`.github/workflows/research.yml`). Only the pace changed. Every test, rule, bar and the queue order stay exactly as registered. Each day's Telegram summary includes a lesson of the day from the why report. When the queues are about a week from running out, it also asks for the next pre-registered queue, so the daily research doesn't stop.
