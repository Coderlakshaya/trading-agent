# Round 4 — Crypto and Gold (rules fixed BEFORE testing, 2026-12-12)

Four tests, each run **once**. Bonferroni: 5% / 4 → bar **t > 2.5**. **Hold-out: 2022-now.**
Signals at the close; positions from the **next** day (no look-ahead). Cash earns T-bills (^IRX) for USD strategies.
Costs: crypto 0.15% per side (exchange fee + slippage); gold ETF 0.05% per side; Indian portfolio 0.10% per side.

| # | Idea | Evidence | Rules | Pass (all required) |
|---|---|---|---|---|
| C1 | **Bitcoin moving-average trend** | Detzel et al. 2021 (*Financial Management*): price-to-MA ratios predict daily BTC returns in and out of sample; but a later paper finds no out-of-sample predictability for BTC | Hold BTC tomorrow if today's close > its 50-day SMA, else T-bills. 2015-now | (a) next-day mean return when "above MA" minus when "below", Welch t > 2.5 (full); (b) full Sharpe > BTC buy-and-hold; (c) hold-out Sharpe > buy-and-hold |
| C2 | **Bitcoin weekly time-series momentum** | Liu & Tsyvinski (*RFS* 2021): significant weekly TSMOM; a 1-sd higher weekly return → +3.16% next week | Hold BTC next week (Mon-Sun) if this week's return > 0, else T-bills. 2015-now | (a) next-week return after up weeks minus after down weeks, Welch t > 2.5; (b) full Sharpe > buy-and-hold; (c) hold-out Sharpe > buy-and-hold |
| G1 | **Gold trend (GLD)** | Commodity trend / TSMOM (Moskowitz-Ooi-Pedersen 2012; Hurst et al. 2017) | Month-end: hold GLD if close > 10-month SMA, else T-bills; fill next open. 2005-now | Full MAR > GLD buy-and-hold; hold-out MaxDD ≥ 5 pts better; full CAGR ≥ buy-and-hold − 2 pts |
| G2 | **Gold as diversifier for an Indian investor** | Indian studies: gold weakly or negatively correlated with Nifty; 10-20% allocation lowers volatility (industry sources pro-gold; IIMA cites a dissent). Erb & Harvey 2013: gold is a poor short-term inflation hedge | 80% Nifty 50 TR + 20% gold in INR (GLD × USD/INR), rebalanced each January vs 100% Nifty. 2009-now | Full Sharpe > Nifty; full MAR > Nifty; hold-out MaxDD better than Nifty |

---
## RESULT (run once, 2026-12-12): **2 PASS (C1, G2), 2 FAIL**

| Test | Key numbers | Verdict |
|---|---|---|
| **C1 BTC 50-day MA** | Sharpe 1.41 vs 1.01; MaxDD −58% vs −83%; hold-out 21.8%/yr vs 0.5%; next-day return above MA 0.33% vs −0.01% below, **t = 3.24** | **PASS** |
| C2 BTC weekly momentum | t = 1.25; full Sharpe 0.90 < 1.01 | FAIL |
| G1 gold trend | Cut hold-out DD (−26% vs −35%) but lower MAR and CAGR overall | FAIL |
| **G2 80% Nifty + 20% gold (INR)** | Same return (14.2% vs 14.1%), **MaxDD −29% vs −38%**, Sharpe 1.01 vs 0.85; daily correlation −0.03 | **PASS** |

### Robustness checks (run after the result; not new tests)
- C1 holds for every MA from 20 to 200 days, with 1 or 2 days of delay: all beat buy-and-hold Sharpe in the full period and the hold-out. It is not a lucky parameter.
- **But Indian tax kills C1's return edge:** 109 round trips with only 29% winners; at 30% tax on each winner with no loss set-off, it compounds 47.2%/yr vs 47.7% for buy-and-hold taxed once at the end. What remains is the **smaller drawdown** (−58% vs −83%), which is still a huge drawdown.
- The Bitcoin sample (2015+) includes huge bull runs; future returns will not look like this.

Notes: Indian crypto gains are taxed at 30% plus 1% TDS per sale (not modelled; this hurts frequent-trading crypto strategies a lot). Gold in INR is a proxy (GLD includes a 0.4% fee; actual Indian gold ETFs track domestic prices).
