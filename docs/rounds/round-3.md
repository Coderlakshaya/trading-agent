# Round 3 — US + Multi-Market Ideas (rules fixed BEFORE testing, 2026-12-12)

Six tests, each run **once**. Bonferroni: 5% / 6 → significance bar **t > 2.65**. **Hold-out: 2022-now.**
Instruments are ETFs and indices only (no individual US stocks: Yahoo lacks delisted US stocks, which would bring back survivorship bias). Prices are dividend-adjusted. Signals at the close; trades at the **next open**, except the calendar test (U5/U6), whose dates are known in advance (market-on-close orders are realistic there).
Costs: US ETFs 0.05% per side; Indian index exposure 0.10% per side. Cash earns the 13-week T-bill yield (^IRX).

| # | Idea | Evidence | Rules | Benchmark | Pass (all required) |
|---|---|---|---|---|---|
| U1 | **Multi-asset trend (Faber GTAA-5)** | Faber 2007/2018; Hurst-Ooi-Pedersen 2017 (trend profitable 1880-2016, strong in crises) | SPY, EFA, IEF, VNQ, DBC at 20% each; at month-end hold an asset only if its close > its 10-month SMA, else that 20% goes to T-bills | Same 5 ETFs, equal weight, rebalanced monthly (EW-5) | Full MAR > EW-5's; hold-out MaxDD ≥ 5 pts better than EW-5's; full CAGR ≥ EW-5 − 2 pts |
| U2 | **Dual momentum (Antonacci GEM)** | Antonacci; replication warns the lookback choice looks lucky | Month-end: if SPY 12-month return > T-bill 12-month return, hold whichever of SPY/EFA has the higher 12-month return, else IEF | SPY | Hold-out CAGR > SPY; full Sharpe > SPY; monthly excess vs SPY t > 2.65 |
| U3 | **Sector momentum** | Moskowitz & Grinblatt 1999; sector-ETF papers; reported weakening after 2000 | 9 original SPDR sectors; month-end: top 3 by 12-1 momentum, equal weight | Equal-weight 9 sectors (EW-9) and SPY | Hold-out CAGR > EW-9 and SPY; monthly excess vs EW-9 t > 2.65 |
| U4 | **RSI(2) mean reversion on SPY (Connors)** | Practitioner and vendor evidence; little independent testing | Buy next open when SPY close > 200-day SMA and RSI(2) < 10; sell next open after a close > 5-day SMA | Per-trade stats | Net mean trade return t > 2.65 (full); hold-out mean net trade > 0 |
| U5 | **Turn-of-the-month, US (SPY)** | Lakonishok & Smidt 1988; McConnell & Xu 2008 | TOM window = last trading day of the month + first 3 of the next | Non-TOM days | Daily mean (TOM − other) t > 2.65 (full, Welch); hold-out difference > 0 |
| U6 | **Turn-of-the-month, India (Nifty 50)** | Bodla & Kiran 2006; 2023 Indian study (TOM significant 2007-2023) | Same window on ^NSEI | Non-TOM days | Same as U5 |

Data starts: U1 2007 (DBC history + 10-month warm-up); U2 2003; U3 2000; U4 1994; U5 1994; U6 2008.
For U5/U6 I'll also report a net-of-cost "TOM only, else T-bills" strategy vs buy-and-hold, for information.

If all fail, the conclusion from rounds 1-2 stands.

---
## RESULT (run once, 2026-12-12): **2 PASS (U1, U4), 4 FAIL**

| Test | Key numbers | Verdict |
|---|---|---|
| **U1 multi-asset trend** | CAGR 4.8% vs EW-5 5.8% (SPY 10.4%); **MaxDD −14.5% vs −47.0%**; hold-out DD −7.4% vs −18.3%; 2008: −3.3% vs −26.1% | **PASS** (risk reducer, *not* a return booster) |
| U2 dual momentum | 8.6% vs SPY 10.9%; hold-out 5.7% vs 9.6%; t = −1.25 | FAIL |
| U3 sector momentum | Hold-out 13.2% vs 9.6%, but full-period excess vs EW-9 is 0.02%/month, t = 0.21 (a lucky recent stretch) | FAIL |
| **U4 RSI(2) on SPY** | 268 trades, 73% wins, **+0.49% net per trade, t = 4.83**; hold-out +0.23%/trade (t = 1.19, weaker); positive in every 5-year block since 1994; still +0.29%/trade with tripled costs; in market only 11% of the time | **PASS** (genuine edge per trade, but decaying) |
| U5 US turn-of-month | t = 1.38 | FAIL |
| U6 India turn-of-month | 0.130%/day vs 0.021%/day, **t = 2.32** (would pass a single-test bar of 2.0, not the corrected 2.65); hold-out still positive; TOM-only Sharpe 0.91 vs 0.53 | FAIL (near miss, worth watching) |

### Honest interpretation
- **U1** does what trend following is known for: it cuts crashes (2008, 2022) at the cost of lower return than stocks alone. It suits someone who values a smoother ride; it won't make you rich faster.
- **U4** has a real edge per trade, but it is invested only 11% of the time, so its compounded return (3.9%/yr) is far below holding SPY (10.5%). It's useful as a *complement* (cash earning T-bills otherwise), or as a signal for adding to a long-term position on dips. The edge is weakening (1.18% per trade in 1995-99 → ~0.2-0.6% recently).
- Indian residents: US ETFs need the LRS route (TCS and tax rules apply), or Indian fund-of-funds. Check with a tax advisor.
