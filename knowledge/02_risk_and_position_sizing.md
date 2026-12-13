# 02 — Risk and Position Sizing

Distilled from: *Trade Your Way to Financial Freedom* (Van K. Tharp), *The Mathematics of Money Management* (Ralph Vince), Kelly criterion literature, Turtle Trading rules, *Market Wizards* interviews (Paul Tudor Jones, Ed Seykota, Bruce Kovner).

## Core ideas
- **Survival first.** Drawdowns are asymmetric: -50% needs +100% to recover. Keep drawdowns shallow.
- **R-multiples (Tharp).** Define 1R = the amount you lose if stopped out. Express every result in R. Evaluate a system by its **expectancy**:
  `Expectancy = (win% × avg win in R) − (loss% × avg loss in R)`.
  A 40% win rate with 2.5R average winners is strongly positive; a 70% win rate with 0.3R winners and 1R losers is negative.
- **Position size = risk budget / stop distance.**
  `shares = (equity × risk%) / (entry − stop)`
  Typical risk: 0.25%-1% of equity per trade. Beginners: 0.5% or lower.
- **Position sizing, not entries, determines results** (Tharp). Entries matter less than most people think.
- **Kelly criterion** gives the growth-optimal bet but is brutally volatile and sensitive to estimation error. Practitioners use fractional Kelly (¼ to ½) at most. For retail, a fixed small-fraction rule is safer.
- **Turtle rules:** size by volatility (ATR-based "N"), cap units per market, cap correlated exposure, add in ½N increments only when winning.
- **Correlation:** five long positions in banks is one trade, not five. Count correlated positions as one risk bucket.
- **Paul Tudor Jones:** "Don't ever average losers." Defense first; he sizes down when out of sync.
- **Daily/weekly loss limits** stop a bad day becoming a catastrophe. Hit the limit → stop trading until next session.

## Hard rules the agent must enforce
1. Every suggestion contains: entry, stop, target, R:R, position size, max loss in rupees.
2. Minimum R:R of 1.5 (prefer ≥ 2). Else SKIP.
3. Max risk per trade: 1% of equity (default 0.5%).
4. Max daily loss: 2% of equity → halt.
5. Max open correlated positions: 2.
6. No trade without a stop. No stop widening.
7. Leveraged derivatives (F&O): size by *premium or margin at risk to the stop*, not notional. Options buyers: premium is max loss, but time decay is a constant cost.
8. Costs (brokerage, STT, slippage) must be subtracted before judging R:R on small-range intraday setups.
