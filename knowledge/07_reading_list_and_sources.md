# 07 — Reading List and Live Sources

The knowledge files in this folder are *my own distillations*. For depth, read the originals. I can't ingest full copyrighted books into the agent, but you can add your own notes (or books you own) to `knowledge/` as `.md` files and the agent loads them automatically.

## Books (priority order)
1. *Trading in the Zone* — Mark Douglas (psychology)
2. *Market Wizards* (series) — Jack Schwager
3. *Reminiscences of a Stock Operator* — Edwin Lefèvre
4. *Trade Your Way to Financial Freedom* — Van Tharp (expectancy, sizing)
5. *Technical Analysis of the Financial Markets* — John Murphy
6. *Evidence-Based Technical Analysis* — David Aronson (skepticism)
7. *Trade Like a Stock Market Wizard* — Mark Minervini
8. *How to Make Money in Stocks* — William O'Neil
9. *Following the Trend* — Andreas Clenow
10. *Systematic Trading* — Robert Carver
11. *The Intelligent Investor* — Benjamin Graham
12. *The Most Important Thing* — Howard Marks
13. *Fooled by Randomness* — Nassim Taleb
14. *Thinking, Fast and Slow* — Daniel Kahneman
15. *Options as a Strategic Investment* — McMillan / *Option Volatility and Pricing* — Natenberg (if trading options)
16. *Advances in Financial Machine Learning* — Marcos López de Prado (backtest rigor)

## Free live sources (the agent's news feed uses RSS from these; edit `agent/sources.json`)
- Economic Times Markets, Moneycontrol, Business Standard Markets, Mint
- RBI press releases, SEBI circulars, NSE/BSE announcements (corporate actions, results calendar)
- Reuters / Bloomberg market headlines (RSS availability varies)
- Fed / FOMC calendar, US economic calendar

## Blogs / research worth following
- Howard Marks memos (Oaktree), Aswath Damodaran (valuation), Ben Carlson, Alpha Architect (evidence-based factor research), Quantocracy (quant blogs), Mark Minervini / Linda Raschke interviews.

## What "learning" means in this project
- **Static knowledge:** the `knowledge/` folder is injected into the agent's context on every decision.
- **Fresh knowledge:** news RSS is fetched before each decision.
- **Experience:** every suggestion and outcome goes into `journal/trades.jsonl`; `agent/learn.py` analyses it and writes `knowledge/90_learned_lessons.md`, which the agent reads next time.
- This does **not** change the model's weights. It is retrieval + feedback, which is the right tool here (cheaper, auditable, and you can edit what the agent believes).
