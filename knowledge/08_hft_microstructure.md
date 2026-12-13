# 08 — HFT and Market Microstructure

Researched 2026-12-12. [search] = from search-result summaries of the papers.

## The main models
| Model | What it says | Source |
|---|---|---|
| **Avellaneda-Stoikov (2008)** market making | A market maker quotes bid/ask around a *reservation price* that shifts with inventory; inputs are risk aversion, volatility and time left. Goal: earn the spread while keeping inventory near zero. Assumes the dynamics are known perfectly, which isn't realistic. Extensions: Guéant-Lehalle-Fernandez-Tapia (inventory limits, solved via linear ODEs); reinforcement-learning tuning (PLOS ONE 2022). | [search] arXiv 1105.3115; math.nyu.edu/~avellane/HighFrequencyTrading.pdf |
| **Cont-Kukanov-Stoikov (2014)** order flow imbalance | Over short intervals, price changes are mostly driven by OFI (net pressure at the best bid/ask). The relationship is linear, with slope inversely proportional to market depth. | [search] *J. Financial Econometrics* 12(1); arXiv 1011.6402 |
| **Kyle (1985)** | Lambda (λ) = price-impact coefficient; market depth = 1/λ. An informed trader minimises impact by trading slowly in small pieces. Impact is linear in the model (real data is closer to square-root). | [search] secondary sources |
| **Almgren-Chriss (2000)** | Optimal execution trades off market impact (trading fast) against timing risk (trading slowly). Minimise expected cost + λ·variance. Risk-neutral → trade evenly over time; more risk-averse → front-load. | [search] Wikipedia, arXiv 1206.5324 |
| **Budish-Cramton-Shim (2015)** | Continuous order books create a latency-arbitrage arms race; they propose frequent batch auctions. Aquilina-Budish-O'Neill (2021): the top 6 firms win over 80% of races; latency arbitrage is a ~0.5 bp tax on trading, about $5B a year in global equities. | [search] *QJE* 130(4); NBER w29011 |

## Implications for this project (a retail, seconds-latency, human-approved agent)
1. **We cannot do HFT.** Races are won in microseconds by a handful of co-located firms. TradingView alert → webhook → Claude → phone approval takes seconds to minutes. Any strategy relying on intraday micro-moves is competing with them and will lose.
2. **What transfers:**
   - **Costs and impact are real.** Model slippage explicitly; trade liquid names only; avoid the first and last minutes of the session, when spreads are widest.
   - **Order flow / volume confirmation** (an OFI-like idea at daily scale): require above-average volume on breakouts.
   - **Execution (Almgren-Chriss):** with small retail size, impact is negligible, so use limit orders near the touch and don't chase.
3. **So:** prefer *slower* horizons (days to months), where retail isn't structurally disadvantaged and where the academic evidence (time-series momentum, medium-term momentum) actually lives.
