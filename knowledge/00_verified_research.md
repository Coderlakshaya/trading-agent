# 00 — Verified Research Findings (read first; this file overrides the others)

Researched 2026-12-12. Each finding names the source actually read and how it was read:
**[read]** = document text read directly; **[search]** = from search-result summaries of the source, not the full text.
Anything in files 01-07 not confirmed here comes from the model's training knowledge and should be treated as unverified.

## A. Strategy evidence

1. **Original Turtle rules** [read: Garner, "Tuning up the Turtle", *Active Trader* Feb 2010, quoting Curtis Faith, *The Original Turtle Trading Rules* (2003), with Trading Blox backtests]
   - System 1: long above 20-day high / short below 20-day low; exit at the opposite 10-day extreme. Skip the signal if the previous one in that market would have won; if skipped, enter on a 55-day breakout instead. System 2 used 55-day breakouts.
   - Volatility N = 20-day ATR (exponential average). Unit = 1% of account / (N × dollars per point).
   - Stop 2N from the last unit added (≈ 2% risk per unit). Add a unit every 0.5N in favor, up to 4 units per market; raise earlier stops by 0.5N on each add.
   - Unit caps: 4 in one market, 6 in closely correlated markets, 10 in loosely correlated, 12 in one direction.
   - Drawdown rule: for every 10% drop in equity, reduce the notional account by 20% for sizing.
   - **Key result:** backtest 1970-2009 on the original portfolio gave 72% CAGR but a 66% max drawdown and an 85-month longest drawdown, and the system was **essentially unprofitable from the early 1990s onward**. A slower revision (90-day breakout entry, 45-day exit, 5-ATR stop, 50/300-day MA trend filter, scale-out profits, sector-risk caps, 100+ markets) gave 35% CAGR, 15.6% max drawdown and a MAR ratio of 2.26 vs 1.09.
   - **Lesson:** fast breakouts decayed; slower trend systems with trend filters and diversification held up. Edges change over time.

2. **Time-series momentum** [search: Moskowitz, Ooi & Pedersen, *JFE* 104(2), 2012, 228-250]
   - A market's own past 1-12-month return predicts its future return in all 58 liquid futures studied (equity indices, currencies, commodities, bonds). Returns partly reverse over longer horizons. A diversified portfolio did best in extreme markets.
   - Caveat: Huang, Li, Wang & Zhou (*JFE* 2020), "Time-series momentum: Is it there?", argue the evidence is weaker than claimed.

3. **Cross-sectional momentum in India** [search: NSE research papers (Joshipura, 1995-2008; CNX 100 study, 2003-2011), IIM Bangalore study, 2024 Nifty 500 study]
   - Medium-horizon (6-12 month) momentum profits are broadly found in Indian stocks, consistent with Jegadeesh & Titman (1993), with long-run reversal. Evidence is mixed across samples; one cross-country study (Griffin et al.) found insignificant profits for India.

4. **Technical rules and data snooping** [read: Sullivan, Timmermann & White, LSE FMG DP 303 (1998), *Journal of Finance* 54(5), 1999]
   - Over ~100 years of the Dow, the best of a large universe of technical rules looked very significant on its own (nominal p ≈ 0.000). Out of sample, though, the best rule on the DJIA (1987-1996) had a Reality Check p-value of 0.341, and on S&P 500 futures (1984-1996) 0.908: **not significant once you account for how many rules were searched.** Switching each day to whichever rule had done best so far earned 2.8% a year on the DJIA and −5.5% on S&P futures.
   - **Lesson:** a great backtest of one hand-picked indicator rule is weak evidence. Use few rules, decided in advance, and test them out of sample.

5. **Backtest overfitting** [search: Bailey, Borwein, López de Prado & Zhu, "The Probability of Backtest Overfitting"; Bailey & López de Prado, "The Deflated Sharpe Ratio", *JPM* 2014]
   - The more variants you try, the more likely the "best" backtest is overfit. The Deflated Sharpe Ratio corrects a reported Sharpe for the number of trials and for non-normal returns (skew, kurtosis). CSCV estimates the probability of overfitting.

## B. Practitioner principles (secondary summaries only, not the books themselves)

6. **Mark Douglas, *Trading in the Zone*** [search: summaries] — five truths: anything can happen; you don't need to know what happens next to make money; wins and losses are randomly distributed for any given edge (this one is from model knowledge, not the search results); an edge is only a higher probability; every moment is unique. Aim: a probabilistic mindset so no single trade matters emotionally.
7. **Market Wizards** [search: commentary on Schwager] — the most consistent theme is capital protection and cutting losses. Seykota: rule-based systematic trading, the psychological side dominates. Paul Tudor Jones: defense first, formed by a 1979 cotton loss of 60-70% of his accounts. Great traders are not great forecasters, and very different styles can work.
8. **Van Tharp** [search] — R = initial risk set by the stop; expectancy = mean R-multiple; position sizing drives drawdown and risk of ruin. Critiques: it assumes one trade at a time and ignores correlation.
9. **Minervini** [search, secondary only] — the Trend Template is a pass/fail stage-2 uptrend screen, with the 200-day MA rising at least ~1 month (better 4-5 months). Stop losses at most 7-8%, risk 1-2% per trade. The full 8 criteria were **not verified** (source blocked).

## C. HFT and microstructure → see 08_hft_microstructure.md
## D. India rules, losses and broker → see 09_india_rules_and_broker.md
