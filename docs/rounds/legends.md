# Queue L: ideas from the great investors (pre-registered 2027-01-01)

**Tests:** 5. **Bar:** 3.96 (Bonferroni over 670 planned tests). Sources: `knowledge/13_legends_with_evidence.md`.

**No test below was run on real data before this file was committed.** The rules were checked on random synthetic prices only. On real data, only the number of available days was checked.

| Id | Rule | Benchmark | Idea |
|---|---|---|---|
| L001 | Hold SPHQ (US quality companies) | SPY | Buffett: own good businesses |
| L002 | 1/3 each SPHQ (quality), SPLV (low volatility), VTV (value), monthly | SPY | *Buffett's Alpha*: quality, safe and cheap, without his leverage |
| L003 | The 5 calmest of 27 country ETFs, monthly | Equal weight of all | Safe assets, tested on countries |
| L004 | Nifty 100: one equal stake when a stock joins, never trimmed, sold when it leaves | Equal weight of all, monthly | Buffett, Jhunjhunwala: let winners run |
| L005 | Nifty 100: among stocks above their 200-day average, the 20 worst over 21 days, monthly | Equal weight of all, monthly | Simons: many small bets. Buying short-term losers is a published idea, not his known method |

## PASS criteria

**L001-L003 (judged on risk, as in queue 3), all four:** Sharpe-difference z > 3.96; 2022+ excess Sharpe above the benchmark; maximum drawdown at least 20% smaller; yearly return no more than 2 points lower.

**L004-L005 (judged on return, as in queue 2), all four:** monthly excess-return t > 3.96; excess Sharpe above the benchmark over the full period; the same in 2022+; maximum drawdown no more than 10% deeper.

Costs are those of queue 1: 0.05% a side for ETFs, 0.10% a side for India. At least 1,000 trading days before 2022 are needed. Each test runs once. A PASS goes to paper trading.

## Known limits, written before the run

- **The bar is very hard for slow strategies.** With so many earlier tests, even a real long-term edge may not reach 3.96. A FAIL here means "not proven", not "proven useless". The bar is not lowered for famous names.
- These ideas are published and the ETFs' past is widely known, so 2022+ is not fully unseen data.
- SPHQ changed the index it follows during its life. SPLV started in 2011, so L002 is short.
- Some old Nifty 100 members have no Yahoo prices, which flatters the India results. L004 is hurt most by this, because it depends on single stocks.
- A low-volatility version of the Nifty 100 was already tested (B038) and is not repeated.
- Quality of Indian companies is not tested: it needs accounts as they were known on each date.
