# Research method

Most backtests online are overfitted: someone tries many variations and shows the best one. This project uses a few simple rules so that a "pass" means something.

## The rules

1. **Pre-register.** The rules, data, costs and pass criteria are written in `docs/rounds/round-N.md` *before* any code is run.
2. **Run once.** The official script runs one time, and its output is saved to `backtest/results/`. If a bug is found afterwards, it's fixed, the test is rerun once, and the rerun is disclosed.
3. **Hold-out.** 2022 onwards is the hold-out period, and every test must also hold up there.
4. **Realistic costs.** Costs per side:
   - Indian ETFs and indices: 0.10%
   - US ETFs: 0.05%
   - crypto: 0.15%
   - Indian stocks: 0.15%
5. **Fair comparison.** Sharpe ratios are measured **over cash** (T-bills, or 5.5% a year for India). A strategy that sits in cash shouldn't look good just because cash is low-risk.
6. **The bar rises.** The more ideas that are tested, the more likely one passes by luck. The required t-statistic follows a Bonferroni correction:

   | Tests run | Required t |
   |---|---|
   | 27 | 3.12 |
   | 100 | 3.48 |
   | 1,000 | 4.06 |

7. **No survivorship bias.** Stock tests use point-in-time Nifty 100 membership (`backtest/pit/`).
8. **Checks after the run aren't tests.** Robustness checks and sub-period ("regime") tables are listed in advance and reported, but they never turn a FAIL into a PASS.
9. **Everything is recorded:**
   - every test, pass or fail, in `research/registry.csv`;
   - every process mistake, with the rule it created, in `research/mistakes.csv`.

## Adding a new round

1. Check the current bar: `python3 research/log.py` prints the next required t.
2. Write `docs/rounds/round-N.md` with these sections:
   - why the idea might work, citing research;
   - exact rules and data;
   - costs and period;
   - PASS criteria, with drawdown criteria stated **relative** to the benchmark;
   - robustness checks, including a regime table;
   - an empty RESULT section.
3. Check the data before the run. Look at the date range, missing values and the biggest daily moves, and don't look at strategy results.
4. Write `backtest/roundN.py`, reusing the helpers in `round3.py`, `round4.py` and `round6.py`.
5. Run it **once**: `.venv/bin/python backtest/roundN.py | tee backtest/results/roundN_output.txt`.
6. Fill in the RESULT section, add one row per test to `research/registry.csv` and any mistakes to `research/mistakes.csv`, then run `python3 research/log.py`.
7. A pass may be added to paper trading (`agent/paper.py`). First replay it over history, and confirm that it reproduces the backtest.

## Automated research

`backtest/auto_research.py` runs the pre-registered queue in `research/auto_queue.csv`, 5 tests a day plus 4 from queue 2 (`.github/workflows/research.yml`). The queue, the templates (`agent/signals.py`) and the PASS bar were fixed and committed before the first run. A pass enters paper trading through the same signal code. Full rules: [rounds/auto-research.md](rounds/auto-research.md). New ideas never edit a queue: they get a new, separately pre-registered queue with its own higher bar, as [queue 2](rounds/auto-research-2.md) did.

## Reproducing a round

Price data isn't stored in git. Each script downloads what it needs into `backtest/data/` the first time it runs (Yahoo Finance and FRED, both free). Yahoo sometimes revises old prices, so a rerun may differ slightly in the last decimal from the saved output in `backtest/results/`. The saved outputs are the official results.

## Lessons learned the hard way

The full list is in `research/mistakes.csv`. A few highlights:

- Using today's index members creates survivorship bias. It made a failing strategy look good.
- Yahoo's prices for Indian ETFs contain splits and bad prints. Always check the biggest moves before using a series.
- A test that starts at a crash peak flatters any trend rule. Always look at sub-periods.
- A drawdown bar of fixed points means different things at different scales. Use relative bars.
