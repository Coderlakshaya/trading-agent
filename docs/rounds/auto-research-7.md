# Automated research queue 7 (written by the idea agent, pre-registered 2026-12-27)

**Proposer:** Claude, weekly scheduled session (no API key). **Tests:** 17. **Bar:** timing t > **3.96** (Bonferroni over 665 planned tests).

**No test below was run on real data before this file was committed.** The rules come only from the building blocks in `agent/grammar.py`, and each passed the look-ahead check on synthetic prices.

## Plan

The proposer had read all earlier results before writing this queue, so these ideas are not independent of them. Dip-buying had been the strongest family on US and other foreign markets, trend rules did little on most of them, and none of the walk-forward learner tests run so far had passed. Rather than adjust past near-misses, each group here starts from a separate reason: long-run overreaction, forced selling, slow price adjustment in credit, dealer hedging around Treasury auctions, slow news in smaller companies, and commodity cycles reaching producers. None of these reasons is certain to apply after costs, and several rules will trade rarely, which makes the bar harder to reach. The queue is kept small because every extra test raises the bar.

## Rules

- **S0008:** Weekly bars: buy on a close at a new 52-bar high, sell on a close at a new 26-bar low; else cash
- **S0011:** Monthly bars: buy when the close is 1.5 standard deviations below its 36-bar average, sell back at the average; else cash
- **S0012:** Weekly bars: buy when the close is 2.0 standard deviations below its 20-bar average, sell back at the average; else cash
- **S0013:** Weekly bars: hold while the close is above its level 4 bars earlier; else cash
- **S0014:** Daily bars: buy when the close is 1.5 standard deviations below its 10-bar average, sell back at the average; else cash
- **S0015:** Weekly bars: hold while the close is above its level 13 bars earlier; else cash

## PASS criteria (same as queue 2, single asset)

1. Timing t > 3.96 (daily returns while holding vs while out).
2. Excess Sharpe beats buy-and-hold over the full period.
3. Excess Sharpe beats buy-and-hold in the 2022+ hold-out.
4. Maximum drawdown at least 30% smaller than buy-and-hold.

Costs, cash rates, data checks and the 2,000-days-before-2022 rule are those of queue 1. A PASS goes to paper trading automatically; a paper strategy that falls more than 1.5x its backtest drawdown is paused.

## Tests

| Id | Rule | Market | Why |
|---|---|---|---|
| G7-001 | S0011 | Japan (EWJ) | Investors may extrapolate years of bad national news too far, so a country market far below its 3-year average may recover slowly |
| G7-002 | S0011 | Italy (EWI) | Investors may extrapolate years of bad national news too far, so a country market far below its 3-year average may recover slowly |
| G7-003 | S0011 | Hong Kong (EWH) | Investors may extrapolate years of bad national news too far, so a country market far below its 3-year average may recover slowly |
| G7-004 | S0011 | Mexico (EWW) | Investors may extrapolate years of bad national news too far, so a country market far below its 3-year average may recover slowly |
| G7-005 | S0011 | Brazil (EWZ) | Investors may extrapolate years of bad national news too far, so a country market far below its 3-year average may recover slowly |
| G7-006 | S0012 | Emerging markets (EEM) | Foreign funds facing withdrawals must sell emerging markets quickly; prices pushed down by forced selling may recover over weeks |
| G7-007 | S0012 | Thailand (THD) | Foreign funds facing withdrawals must sell emerging markets quickly; prices pushed down by forced selling may recover over weeks |
| G7-008 | S0012 | Indonesia (EIDO) | Foreign funds facing withdrawals must sell emerging markets quickly; prices pushed down by forced selling may recover over weeks |
| G7-009 | S0013 | US high yield (HYG) | Many corporate bonds trade rarely, so credit news may enter prices over weeks and one month's direction may carry on |
| G7-010 | S0013 | US corporate bonds (LQD) | Many corporate bonds trade rarely, so credit news may enter prices over weeks and one month's direction may carry on |
| G7-011 | S0014 | US 20y+ Treasuries (TLT) | Dealers tend to make room for Treasury auctions by selling beforehand, so short price dips may reverse once supply is absorbed |
| G7-012 | S0014 | US 7-10y Treasuries (IEF) | Dealers tend to make room for Treasury auctions by selling beforehand, so short price dips may reverse once supply is absorbed |
| G7-013 | S0015 | Russell 2000 (IWM) | Companies below the largest tier get less analyst coverage, so news may spread slowly and a quarter's direction may persist |
| G7-014 | S0015 | Nifty Next 50 | Companies below the largest tier get less analyst coverage, so news may spread slowly and a quarter's direction may persist |
| G7-015 | S0008 | US Energy (XLE) | Commodity cycles last years and reach producers' profits with a delay, so producer-heavy markets may keep moving after a one-year high |
| G7-016 | S0008 | Chile (ECH) | Commodity cycles last years and reach producers' profits with a delay, so producer-heavy markets may keep moving after a one-year high |
| G7-017 | S0008 | South Africa (EZA) | Commodity cycles last years and reach producers' profits with a delay, so producer-heavy markets may keep moving after a one-year high |
