# India event research (pre-registered 2026-12-19, before any run)

Queues 1–4 tested timing rules built from a market's own daily prices. Rules like these are watched by everyone, which may be why almost none of them survived. This round looks somewhere else: **events and effects specific to Indian stocks**, where fewer people look.

**No test below was run before this document and its code were committed.** `backtest/india_events.py` runs each test **once**, writes `backtest/results/events/EV#.txt` and a registry row (round `event`), and refuses to run again.

## Data

- **Index membership:** the point-in-time Nifty 100 list in `backtest/pit/broad_intervals_NIFTY100.csv` (2015–2026). It has 139 inclusions and 139 exclusions.
  - The **event date** is the first trading day on or after the date the membership starts or ends.
  - These are the dates the change **takes effect**. The announcement usually comes about 2–4 weeks earlier, and its date is not in the data.
- **Prices:** Yahoo daily prices, adjusted, `.NS`.
  - Delisted symbols without prices are left out, and each result reports how many there were.
  - The 25% spike filter from queue 2 is applied.
- **Abnormal return:** the stock's return minus the Nifty 50 (`^NSEI`) return over the same days.
- **Clustering:** index changes come in batches on the same date. Each test therefore averages the abnormal returns of all events on one date first, then runs the t-test **across dates**, so one batch counts once.

## The six tests

| Id | Test | Measure |
|---|---|---|
| EV1 | Inclusion, before | abnormal return from day −20 to day −1 before the effective date (the run-up after the announcement) |
| EV2 | Inclusion, after | abnormal return from day 0 to day +60 (does the inclusion pop reverse or continue?) |
| EV3 | Exclusion, before | abnormal return from day −20 to day −1 |
| EV4 | Exclusion, after | abnormal return from day 0 to day +60 (forced selling over, bounce?) |
| EV5 | Turn of the month, Nifty 50 | daily Nifty return on the last trading day of a month and the first 3 of the next, against all other days (Welch t), 2008 onwards |
| EV6 | 52-week-high portfolio | each month hold the 20 Nifty 100 members (as of that date) whose close is nearest their 252-day high, equal weight. The benchmark is equal weight of all eligible members, as in queue 2's portfolios; the cost is 0.10%/side on turnover |

**PASS for EV1–EV5 (all three):**
1. |t| > **3.92**. Two-sided: a reliable fall is as usable as a rise.
2. The 2022+ part has the same sign as the full-period mean (the hold-out).
3. The mean effect is bigger than a 0.20% round-trip cost (for EV5, the per-day difference counts).

**PASS for EV6:** queue 2's four portfolio criteria, with the bar t > **3.92**.

**Bar:** 555 tests were planned before this round. With these 6 the total is 561, and Bonferroni gives **3.92**.

## Honest limits

- **Effective dates, not announcement dates:** EV1 measures the run-up between the announcement and the effective date only partly.
- **Survivorship:** delisted stocks with no prices drop out of the exclusion tests, and those are probably the weakest stocks.
- **Same dates in every test:** EV1–EV4 share the same index-change dates, so they are not independent of each other.
- **What a pass means:** it is evidence of an effect, not a ready strategy. A pass would need its own pre-registered trading rule and paper trading.

## Disclosure

Before registration, `india_events.py --smoke` ran all six tests on real data. It printed only "OK" per test, never a result, and saved nothing. The only other look at the data was a count of the events available: 139 inclusions and 139 exclusions.
