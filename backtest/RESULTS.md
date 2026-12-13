# Strategy v1 Backtest — Results (run 2026-12-12)

Rules exactly as in docs/rounds/round-1a-swing-v1.md; nothing tuned. Signals on close, fills at next open. Costs: ~0.25% buy, ~0.23% sell (charges plus slippage). Universe: 105 current large-cap NSE stocks. Benchmark: Nifty 50 price index plus a ~1.3%/yr dividend approximation (the NIFTYBEES data on Yahoo has split errors).

| Period | Strategy | Strategy + 6% on idle cash | Nifty 50 buy & hold |
|---|---|---|---|
| 2010-2021 (development) | CAGR 6.6%, MaxDD −13.8% | 10.5%, −10.5% | 12.0%, −38.3% |
| **2022-now (hold-out)** | **5.7%, −13.8%** | **8.7%, −10.9%** | **9.5%, −16.0%** |
| Full 2010-now | 6.3%, −18.7% | 9.9%, −16.5% | 11.3%, −38.3% |

Trades: 555 · win rate 37% · avg win +2.9R · avg loss −1.0R · expectancy **+0.45R per trade** · avg hold 52 days · average 4.7 of 8 slots filled.

## What it means
1. **The edge is real but small.** Positive expectancy in both the development and hold-out periods, with the classic trend-following shape (§1 of the research): few wins, big winners.
2. **It did not beat simply holding the Nifty on return**, in any period, even with idle cash earning 6%.
3. **It did much better on risk:** max drawdown −14% to −19%, against −38% for the index (2020 crash). Return per unit of drawdown (MAR) was higher with the cash yield.
4. **Fragile:** the top 10% of trades produced 188% of total profit, so the other 90% lost money net. Missing a few big winners (e.g. by skipping alerts) would wipe out the edge.
5. **Results are flattering (an upper bound):**
   - *Survivorship bias:* the universe is today's large caps, and several of the biggest winners (Adani Ent., Trent) are in the list *because* they rose.
   - *Execution:* exits happen at the next open after a close-based signal, which is reasonable, but real slippage on gap days can be worse.
   - *Quality veto:* the Buffett veto isn't tested, because there's no historical fundamentals data.

## Rerun without survivorship bias (point-in-time Nifty 100, 2016-now)

Membership source: [marketcalls/india-index-pit-universe](https://github.com/marketcalls/india-index-pit-universe) (MIT), which its author validated against 10 archived NSE constituent files. Coverage starts in 2015, so this test runs 2016-now. A stock can be *entered* only while it is in the Nifty 100; open positions may be held after removal. Prices were found for 175 of 192 past members; the 17 missing (including Reliance Capital, IDFC, HDFC Ltd, Mindtree) are 2.3% of membership-days. Several missing names collapsed, so a little bias remains in the strategy's favor. Run: `python backtest/backtest_pit.py`.

| Period | v1, old biased list | **v1, point-in-time** | v1 PIT + 6% idle cash | Nifty 50 buy & hold |
|---|---|---|---|---|
| 2016-2021 | 8.8% CAGR, −13.8% DD | **3.4%, −12.8%** | 6.6%, −11.6% | 15.8%, −38.3% |
| 2022-now (hold-out) | 5.7%, −13.6% | **0.7%, −20.4%** | 4.0%, −16.2% | 9.5%, −16.0% |
| Full 2016-now | 7.3%, −18.7% | **2.2%, −21.3%** | 5.4%, −17.2% | 13.1%, −38.3% |

PIT trades: 394 · win rate 34% · expectancy **+0.18R** (was +0.48R on the biased list) · hold-out expectancy +0.13R · top 10% of trades = 473% of profit.

**Conclusion:** about two-thirds of the apparent edge was survivorship bias. On honest data, v1 earns less than a liquid fund, and in the 2022+ hold-out it has no meaningful edge and a drawdown as deep as the index's. **Strategy v1 fails validation. Do not trade it.**

## Original verdict (biased universe, superseded by the section above)
As a standalone way to grow money, v1 loses to a Nifty index fund. That matches Buffett's 2013 advice in knowledge/10. It is defensible only as a **lower-drawdown** sleeve, with idle cash parked in a liquid fund. Do not risk real money on it before fixing survivorship bias (point-in-time index membership) and paper trading.
