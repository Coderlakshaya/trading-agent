# Automated research queue 5 (written by the idea agent, pre-registered 2026-12-25)

**Proposer:** systematic explorer (no ANTHROPIC_API_KEY). **Tests:** 60. **Bar:** timing t > **3.94** (Bonferroni over 621 planned tests).

**No test below was run on real data before this file was committed.** The rules come only from the building blocks in `agent/grammar.py`, and each passed the look-ahead check on synthetic prices.

## Plan

Earlier queues tested only daily rules. This queue explores weekly and monthly versions and new blocks (breakouts, z-score dips, momentum lookbacks) across every market class.

## Rules

- **S0001:** Weekly bars: hold while the close is above its level 26 bars earlier; else cash
- **S0002:** Monthly bars: hold while the close is above its 6-bar average; else cash
- **S0003:** Daily bars: hold while the close is above its level 63 bars earlier; else cash
- **S0004:** Weekly bars: hold while the close is above its 20-bar average; else cash
- **S0005:** Monthly bars: hold while the close is above its level 6 bars earlier; else cash
- **S0006:** Daily bars: hold while the 20-bar average is above the 100-bar average; else cash

## PASS criteria (same as queue 2, single asset)

1. Timing t > 3.94 (daily returns while holding vs while out).
2. Excess Sharpe beats buy-and-hold over the full period.
3. Excess Sharpe beats buy-and-hold in the 2022+ hold-out.
4. Maximum drawdown at least 30% smaller than buy-and-hold.

Costs, cash rates, data checks and the 2,000-days-before-2022 rule are those of queue 1. A PASS goes to paper trading automatically; a paper strategy that falls more than 1.5x its backtest drawdown is paused.

## Tests

| Id | Rule | Market | Why |
|---|---|---|---|
| G5-001 | S0001 | US high yield (HYG) | never tested: systematic exploration |
| G5-002 | S0001 | Oil (USO) | never tested: systematic exploration |
| G5-003 | S0001 | Bitcoin | never tested: systematic exploration |
| G5-004 | S0001 | Nifty 500 | never tested: systematic exploration |
| G5-005 | S0001 | China large caps (FXI) | never tested: systematic exploration |
| G5-006 | S0001 | US real estate (VNQ) | never tested: systematic exploration |
| G5-007 | S0001 | US Consumer discretionary (XLY) | never tested: systematic exploration |
| G5-008 | S0001 | France (EWQ) | never tested: systematic exploration |
| G5-009 | S0001 | Thailand (THD) | never tested: systematic exploration |
| G5-010 | S0001 | South Africa (EZA) | never tested: systematic exploration |
| G5-011 | S0002 | US 7-10y Treasuries (IEF) | never tested: systematic exploration |
| G5-012 | S0002 | Gold (GLD) | never tested: systematic exploration |
| G5-013 | S0002 | Bitcoin | never tested: systematic exploration |
| G5-014 | S0002 | Nifty MNC | never tested: systematic exploration |
| G5-015 | S0002 | South Korea (EWY) | never tested: systematic exploration |
| G5-016 | S0002 | US real estate (VNQ) | never tested: systematic exploration |
| G5-017 | S0002 | US Materials (XLB) | never tested: systematic exploration |
| G5-018 | S0002 | Hong Kong (EWH) | never tested: systematic exploration |
| G5-019 | S0002 | Emerging markets (EEM) | never tested: systematic exploration |
| G5-020 | S0002 | Sweden (EWD) | never tested: systematic exploration |
| G5-021 | S0003 | US 20y+ Treasuries (TLT) | never tested: systematic exploration |
| G5-022 | S0003 | Agriculture (DBA) | never tested: systematic exploration |
| G5-023 | S0003 | Bitcoin | never tested: systematic exploration |
| G5-024 | S0003 | Nifty Pharma | never tested: systematic exploration |
| G5-025 | S0003 | Malaysia (EWM) | never tested: systematic exploration |
| G5-026 | S0003 | US real estate (VNQ) | never tested: systematic exploration |
| G5-027 | S0003 | US Industrials (XLI) | never tested: systematic exploration |
| G5-028 | S0003 | China large caps (FXI) | never tested: systematic exploration |
| G5-029 | S0003 | France (EWQ) | never tested: systematic exploration |
| G5-030 | S0003 | US Materials (XLB) | never tested: systematic exploration |
| G5-031 | S0004 | US corporate bonds (LQD) | never tested: systematic exploration |
| G5-032 | S0004 | Commodities (DBC) | never tested: systematic exploration |
| G5-033 | S0004 | Bitcoin | never tested: systematic exploration |
| G5-034 | S0004 | Nifty Realty | never tested: systematic exploration |
| G5-035 | S0004 | Mexico (EWW) | never tested: systematic exploration |
| G5-036 | S0004 | US real estate (VNQ) | never tested: systematic exploration |
| G5-037 | S0004 | US Materials (XLB) | never tested: systematic exploration |
| G5-038 | S0004 | US Industrials (XLI) | never tested: systematic exploration |
| G5-039 | S0004 | S&P 500 (SPY) | never tested: systematic exploration |
| G5-040 | S0004 | Dow 30 (DIA) | never tested: systematic exploration |
| G5-041 | S0005 | US 7-10y Treasuries (IEF) | never tested: systematic exploration |
| G5-042 | S0005 | Gold (GLD) | never tested: systematic exploration |
| G5-043 | S0005 | Bitcoin | never tested: systematic exploration |
| G5-044 | S0005 | Nifty Midcap 50 | never tested: systematic exploration |
| G5-045 | S0005 | Indonesia (EIDO) | never tested: systematic exploration |
| G5-046 | S0005 | US real estate (VNQ) | never tested: systematic exploration |
| G5-047 | S0005 | US Energy (XLE) | never tested: systematic exploration |
| G5-048 | S0005 | Nifty PSU Bank | never tested: systematic exploration |
| G5-049 | S0005 | Nifty 500 | never tested: systematic exploration |
| G5-050 | S0005 | Nifty Realty | never tested: systematic exploration |
| G5-051 | S0006 | US high yield (HYG) | never tested: systematic exploration |
| G5-052 | S0006 | Gold (GLD) | never tested: systematic exploration |
| G5-053 | S0006 | Bitcoin | never tested: systematic exploration |
| G5-054 | S0006 | Nifty 50 | never tested: systematic exploration |
| G5-055 | S0006 | South Africa (EZA) | never tested: systematic exploration |
| G5-056 | S0006 | US real estate (VNQ) | never tested: systematic exploration |
| G5-057 | S0006 | US Utilities (XLU) | never tested: systematic exploration |
| G5-058 | S0006 | Malaysia (EWM) | never tested: systematic exploration |
| G5-059 | S0006 | Turkey (TUR) | never tested: systematic exploration |
| G5-060 | S0006 | Nifty Consumption | never tested: systematic exploration |

## Disclosure

On 2026-12-25 the first four tests of this queue (G5-001, G5-003, G5-004, G5-007) stopped with a code error before any
data was loaded: the rules registered earlier in the same run were not yet loaded. No result was computed, so they
were put back in the queue unchanged and the loader was fixed.
