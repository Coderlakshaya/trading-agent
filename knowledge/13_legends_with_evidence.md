# 13. The great investors, checked against evidence

Read on 2027-01-01. File 05 lists what these people say. This file covers what the data says about why they won, and what our system can copy. Everything is paraphrased.

**How each source was read**
- **Full text extracted, key sections read:** [BA] *Buffett's Alpha* (Frazzini, Kabiller, Pedersen, FAJ 2018); [T] Thorp, *The Kelly Criterion in Blackjack, Sports Betting and the Stock Market* (2006 version); [Q] *Performance of quality factor in Indian Equity Market* (Jacob, Pradeep, Varma, IIMA 2022).
- **Part text, part machine summary:** [B83], [B89], [B92] Berkshire letters for 1983, 1989 and 1992; [W] Wikipedia on Renaissance and Jhunjhunwala; [7C] the7circles on Cornell's Medallion paper.
- **Abstract or search summary only:** [MP] McLean and Pontiff (2016); [BE] Bessembinder (2018); [NV] Novy-Marx and Velikov (2022); [NN] reviews of Graham's net-nets; [S] SEBI F&O studies.

## 1. Buffett: safe, good, cheap, held for decades, with cheap borrowed money
- 1976-2017: 18.6% a year above T-bills against the market's 7.5%. Volatility 23.5%, beta 0.69, Sharpe 0.79 against 0.49 [BA].
- **His Sharpe is less than 1.** The greatest record in investing is a modest edge, kept for four decades.
- Leverage averaged about 1.7 to 1, funded by insurance float costing about 1.72% a year, some 3 points below T-bills [BA]. We can't borrow like that, so we can't copy this part.
- Once safety (low beta) and quality are accounted for, the unexplained part is no longer significant [BA]. The style explains much of the record.
- A simple long-only version (50 stocks, no leverage) had a Sharpe of 0.61 against the market's 0.49, before trading costs and with some hindsight [BA].
- **It hurts for years.** From mid-1998 to February 2000 Berkshire fell 44% while the market rose 32% [BA].
- The edge shrank: in 2011-2015 Berkshire earned less than the market (10.8% against 12.1% a year above T-bills) [BA].
- Growth is part of value, and it only helps when new capital earns a high return [B92].
- His own mistakes: buying poor businesses because they were cheap, and following what other companies do [B89].
- High turnover costs owners: 100% yearly turnover at 1% commissions eats about a sixth of the earnings of a business making 12% on equity [B83].

## 2. Simons: a tiny edge, repeated, with costs under control
- Medallion 1988-2018: about 66% a year before fees and 39% after (arithmetic averages) [7C, W].
- A Renaissance executive is quoted as saying they were right about 50.75% of the time [7C]. This is a quote, not audited data.
- It takes thousands of short-term positions at once [7C]. The holding period, leverage and cost model are not public, so nobody outside can copy the method.
- Renaissance's own funds for outsiders did far worse [W]. Even they can't scale the edge.
- **For us:** a win rate near 50% is fine only when the average gain is larger than the cost. From 25 to 31 Dec 2026 our live floor earned +0.028% a trade before costs and lost 0.066% after them. Its problem is costs, so more trades of the same kind make it worse.

## 3. Thorp: how much to bet
- For a win/lose bet paying b to 1: fraction = (b x p - q) / b. For a stock-like asset: (return - cash rate) / variance [T].
- **No edge means a bet of zero.** A negative edge can't be fixed by a smaller size.
- Half Kelly keeps 3/4 of the growth. The chance of ever losing half the money falls from 1/2 to 1/8 [T].
- If the true edge is half of the estimate, full Kelly grows at zero. Betting 1.5x on that estimate leads to ruin [T].
- Estimates of an edge are usually too high, because of data mining and competition [T]. So size below half Kelly until live results confirm the edge.

## 4. Graham and Jhunjhunwala
- Graham's net-nets (price below 2/3 of current assets minus all liabilities) show very high returns in studies, but a review of ten papers judged those returns not achievable in practice [NN]. The stocks are few and tiny.
- Jhunjhunwala bought Titan around 2002-03 and it was still his largest holding when he died in 2022. He trimmed and added on the way [news search summary].
- He also settled an insider-trading case over Aptech with SEBI in 2021 [W]. Copy the patience, never the use of inside information.
- **Survivorship:** we study the one who held Titan, not the many who held a failure.

## 5. Facts that apply to everyone
- About 4% of US stocks made all the net gain over T-bills since 1926, and most single stocks did worse than T-bills [BE]. Picking a few stocks usually misses the winners. An index owns them all.
- Published strategies earn 26% less out of sample and 58% less after publication [MP]. Halve any number found in a paper.
- **India, quality:** companies with the best quality scores earned a four-factor alpha of 0.69% a month (1995-2021), and it held among the top 250 companies [Q]. Portfolio churn was about 87% a year against 249% for momentum. The paper reports returns before costs, and its worst long-only fall was still 58%.
- "Betting against beta" is disputed: much of it comes from how it is built and from tiny stocks, and costs reduce it [NV].
- About 91% of individual F&O traders in India lost money in FY25 [S].

## 6. Rules for our system
1. Judge every short-term rule after costs. If the gain before costs is smaller than the cost, stop it; don't resize it.
2. Prefer slow rules (monthly or slower). Low turnover is the one edge a small investor can always have.
3. Size with half Kelly at most, using a shrunken edge. No measured edge, no size.
4. Look for many small independent bets, not one big idea.
5. Expect a good long-term style to lose to the index for years. Decide the exit rule before starting.
6. Quality needs company accounts as they were known on each date. We don't have that data for India yet, so stock-level quality is **not tested here**. This is the most useful data to get next.

The first tests built from this file are in `docs/rounds/legends.md`.

## 7. What our own tests found
All five simple versions failed (`docs/rounds/legends.md`). None beat its benchmark's yearly return. Copying the label "quality", "safe" or "let winners run" was not enough, so the broad index stays the default for long-term money.
