# Automated research, queue 4: walk-forward learners (pre-registered 2026-12-19, before any run)

Queues 1–3 test **fixed** rules: each rule is the same from the first day of data to the last. Queue 4 tests two strategies that **learn**. Every month they update what they do using only the prices seen so far. This is how a model can adapt to a changing market without overfitting: it never sees the data it is judged on.

**No queue 4 rule was run on real data before this document and `research/auto_queue4.csv` were committed.** The smoke test and the look-ahead check are disclosed below.

## The two learners (code: `agent/signals.py`)

Both decide at each **month-end close**, using only prices up to that close, and keep that decision until the next month-end. The first decision needs 3 years (756 trading days) of history.

| Id | What it learns | Rule |
|---|---|---|
| **WFSEL** (walk-forward selector) | which rule suits this market lately | Score a menu of 9 rules on the last 3 years. The score is the daily Sharpe of the rule's returns with cash at 0, minus 0.1% per switch. Follow the best rule's own daily signal for the next month. The menu is buy-and-hold plus the 8 rules tested earlier: TREND200, TREND100, TREND50, GOLDEN, TSMOM, RSI2, FASTBACK and VOLFILT. |
| **WFLOGIT** (walk-forward logistic model) | when this market's next month tends to be positive | Retrain an L2-regularised logistic regression (numpy, Newton steps, L2 weight 1) on **every past day whose 21-day-ahead outcome is already known**, that is days up to 21 trading days before the decision. Features: 1-, 3- and 12-month return, distance to the 50- and 200-day averages, 20-day volatility, and RSI(2). Hold for the next month if the predicted chance of a positive next 21 days is above the training sample's base rate, else cash. |

**Look-ahead check:** `tests/check_no_lookahead.py` runs on random synthetic prices. For each learner it computes the signal on the full history and on the history cut at five points. The two must agree on every day before the cut. Both learners pass. The check was also run on a learner that deliberately peeks 5 days ahead, and it caught that learner.

## Markets and criteria

- **Markets:** all 72 used so far, the 39 from queue 1 and the 33 from queue 3. Both learners run on each, so **144 tests**.
- **Ids:** W001–W144, order shuffled once with seed 2029.
- **Mechanics as in queues 1–3:** costs, cash rates, data checks, the period and the 2022+ hold-out. The backtest charges its normal cost on every switch. The 0.1% inside WFSEL's scoring is only for choosing.

**PASS (all four):**
1. Timing t > **3.92**.
2. Excess Sharpe beats buy-and-hold over the full period.
3. Excess Sharpe beats buy-and-hold in the 2022+ hold-out.
4. MaxDD is at least 30% smaller than buy-and-hold's.

**Bar:** 411 tests were planned before queue 4. With 144 more, the total is 555, and Bonferroni gives **3.92**.

## Honest limits, stated before any result

- **The learners are new, but their parts are not.** The menu and the features were chosen by people who had already seen the queue 1–3 results on these markets. Learning month by month removes look-ahead in time. It does not remove the designer's knowledge of the history. The 2022+ hold-out and paper trading are the cleaner tests.
- **No tuning.** The 3-year window, the 21-day horizon, the L2 weight and the threshold are fixed here, once. If they look wrong later, a new queue must be registered; this one is never edited.
- **When the learners decide:** they act at month-end only. Inside a month, WFSEL follows its chosen rule's daily signal, and WFLOGIT is fully in or out.

## Schedule and actions

- **Daily:** queue 4 takes queue 1's slot once queue 1 is finished (5 tests a day). It also takes the second slot after queue 3 (4 a day).
- **Results:** each test writes `backtest/results/auto/W###.txt` and one registry row (round `auto4`).
- **A PASS goes into paper trading automatically.** The learner then keeps retraining every month-end on the newest data, which is the point of the design. The Signal Sheet shows what it currently does, and RED strategies are auto-paused as before.

## Disclosure

Before registration, the queue-4 code was smoke-tested on real data: WFSEL on SPY and Bitcoin, WFLOGIT on Nifty IT and France. The script printed only "OK" and the run time, never a result, and saved nothing.
