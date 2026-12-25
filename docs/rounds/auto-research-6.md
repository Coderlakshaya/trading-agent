# Automated research queue 6 (written by the idea agent, pre-registered 2026-12-25)

**Proposer:** Claude, in a Claude Code session (no API key). **Tests:** 27. **Bar:** timing t > **3.95** (Bonferroni over 648 planned tests).

**No test below was run on real data before this file was committed.** The rules come only from the building blocks in `agent/grammar.py`, and each passed the look-ahead check on synthetic prices.

## Plan

Each idea starts from a reason why a pattern could exist, not from a parameter grid. The proposer had read all earlier results: buying dips inside uptrends was the strongest family on US and other foreign markets, while daily trend rules did little there and somewhat better on commodities, Indian sectors and Bitcoin. So this queue asks whether dip-buying also works at a slower, weekly pace, and tries slow breakouts only where moves tend to build over months: commodities, cyclical Indian sectors and Bitcoin. It is kept small on purpose, because every extra test raises the bar.

## Rules

- **S0007:** Weekly bars: buy when RSI(2) is below 10.0, sell after a close above the 3-bar average; only while the close is above its 40-bar average; else cash
- **S0008:** Weekly bars: buy on a close at a new 52-bar high, sell on a close at a new 26-bar low; else cash
- **S0009:** Monthly bars: buy on a close at a new 12-bar high, sell on a close at a new 6-bar low; else cash
- **S0010:** Daily bars: buy when the close is 2.0 standard deviations below its 20-bar average, sell back at the average; only while volatility is below its 80th percentile of the past year; else cash

## PASS criteria (same as queue 2, single asset)

1. Timing t > 3.95 (daily returns while holding vs while out).
2. Excess Sharpe beats buy-and-hold over the full period.
3. Excess Sharpe beats buy-and-hold in the 2022+ hold-out.
4. Maximum drawdown at least 30% smaller than buy-and-hold.

Costs, cash rates, data checks and the 2,000-days-before-2022 rule are those of queue 1. A PASS goes to paper trading automatically; a paper strategy that falls more than 1.5x its backtest drawdown is paused.

## Tests

| Id | Rule | Market | Why |
|---|---|---|---|
| G6-001 | S0007 | S&P 500 (SPY) | Forced or nervous selling inside an uptrend pays buyers who supply liquidity; tests whether that premium also exists over weeks |
| G6-002 | S0007 | Nasdaq-100 (QQQ) | Forced or nervous selling inside an uptrend pays buyers who supply liquidity; tests whether that premium also exists over weeks |
| G6-003 | S0007 | Dow 30 (DIA) | Forced or nervous selling inside an uptrend pays buyers who supply liquidity; tests whether that premium also exists over weeks |
| G6-004 | S0007 | UK (EWU) | Forced or nervous selling inside an uptrend pays buyers who supply liquidity; tests whether that premium also exists over weeks |
| G6-005 | S0007 | Germany (EWG) | Forced or nervous selling inside an uptrend pays buyers who supply liquidity; tests whether that premium also exists over weeks |
| G6-006 | S0007 | France (EWQ) | Forced or nervous selling inside an uptrend pays buyers who supply liquidity; tests whether that premium also exists over weeks |
| G6-007 | S0007 | Australia (EWA) | Forced or nervous selling inside an uptrend pays buyers who supply liquidity; tests whether that premium also exists over weeks |
| G6-008 | S0007 | Canada (EWC) | Forced or nervous selling inside an uptrend pays buyers who supply liquidity; tests whether that premium also exists over weeks |
| G6-009 | S0007 | Switzerland (EWL) | Forced or nervous selling inside an uptrend pays buyers who supply liquidity; tests whether that premium also exists over weeks |
| G6-010 | S0007 | Netherlands (EWN) | Forced or nervous selling inside an uptrend pays buyers who supply liquidity; tests whether that premium also exists over weeks |
| G6-011 | S0008 | Commodities (DBC) | New supply takes months or years to respond to price, so commodity moves can persist; a one-year high marks the start |
| G6-012 | S0008 | Oil (USO) | New supply takes months or years to respond to price, so commodity moves can persist; a one-year high marks the start |
| G6-013 | S0008 | Agriculture (DBA) | New supply takes months or years to respond to price, so commodity moves can persist; a one-year high marks the start |
| G6-014 | S0008 | Silver (SLV) | New supply takes months or years to respond to price, so commodity moves can persist; a one-year high marks the start |
| G6-015 | S0008 | Gold (GLD) | New supply takes months or years to respond to price, so commodity moves can persist; a one-year high marks the start |
| G6-016 | S0008 | Bitcoin | Bitcoin's supply cannot respond to price and new buyers tend to arrive in waves, so big moves may persist |
| G6-017 | S0009 | Nifty Metal | Cyclical Indian sectors follow long credit and capex cycles, and investors may adjust to them slowly |
| G6-018 | S0009 | Nifty Realty | Cyclical Indian sectors follow long credit and capex cycles, and investors may adjust to them slowly |
| G6-019 | S0009 | Nifty PSU Bank | Cyclical Indian sectors follow long credit and capex cycles, and investors may adjust to them slowly |
| G6-020 | S0009 | Nifty Infrastructure | Cyclical Indian sectors follow long credit and capex cycles, and investors may adjust to them slowly |
| G6-021 | S0009 | Nifty Auto | Cyclical Indian sectors follow long credit and capex cycles, and investors may adjust to them slowly |
| G6-022 | S0009 | Nifty PSE | Cyclical Indian sectors follow long credit and capex cycles, and investors may adjust to them slowly |
| G6-023 | S0010 | US Consumer staples (XLP) | In defensive sectors during calm markets, a sharp drop is more often flow than news, so it should reverse |
| G6-024 | S0010 | US Utilities (XLU) | In defensive sectors during calm markets, a sharp drop is more often flow than news, so it should reverse |
| G6-025 | S0010 | US Health care (XLV) | In defensive sectors during calm markets, a sharp drop is more often flow than news, so it should reverse |
| G6-026 | S0010 | Nifty FMCG | In defensive sectors during calm markets, a sharp drop is more often flow than news, so it should reverse |
| G6-027 | S0010 | Nifty Pharma | In defensive sectors during calm markets, a sharp drop is more often flow than news, so it should reverse |
