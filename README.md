# Portfolio Assistant (+ research lab)

The **portfolio assistant** helps you stick to a simple, evidence-based plan: index fund core, SIP, rebalance, don't panic. It never places orders.

Why this design: five trading strategies were tested honestly and none beat the index (backtest/RESULTS.md, MOMENTUM.md, ROUND2.md). The best evidence (research in `knowledge/`, Buffett's letters) favors a low-cost index core held with discipline. The low-volatility index matched the Nifty's return with a smaller drawdown (ROUND2.md, post-hoc).

## Setup
```bash
pip install -r requirements.txt
cp portfolio.example.json portfolio.json      # EXAMPLE funds/weights, not advice; choose your own
python agent/assistant.py find nifty 50 index # look up AMFI scheme codes, put them in portfolio.json
python agent/assistant.py units 1 523.41      # units you hold in fund #1 (repeat per fund)
python agent/assistant.py status
```
Telegram bot (same bot token/chat id as before, in `.env`):
```bash
set -a; source .env; set +a
python agent/assistant.py serve
```

## What it does
| Feature | How |
|---|---|
| Live values | Daily NAVs from AMFI (portal.amfiindia.com) |
| `/status` | Value, allocation vs target, drift flags, drawdown from peak |
| `/sip` | Splits your SIP toward the underweight funds (rebalancing without selling) |
| `/rebalance` | Only when a fund drifts beyond the band (default ±5%); warns about tax and exit loads |
| Daily check (18:30 IST) | SIP-day reminder; rebalance alert (at most every 30 days); calm-down nudge at −10/−20/−30% |
| `/check <idea>` | Claude judges an idea against **your written rules** plus the research and our failed backtests: ALIGNED / BREAKS MY RULES / UNTESTED |
| `/units n u` | Update holdings after you buy |

## Paper trading (the two Round-3 passes, no real money)
| Strategy | Rules | Expectation from backtest |
|---|---|---|
| U1 multi-asset trend | SPY/EFA/IEF/VNQ/DBC 20% each, only above its 10-month SMA, else T-bills; monthly | ~5%/yr, max DD ~−15% (vs −47%) |
| U4 RSI(2) SPY dips | Buy next open if SPY > SMA200 and RSI(2) < 10; sell next open after close > SMA5 | ~+0.2-0.5% per trade, in market ~11% |
| C1 Bitcoin trend (Round 4) | Hold BTC while daily close > 50-day SMA, else T-bills; switch at that close; 0.15%/side | MaxDD ~−58% vs −83%; ~9 round trips/yr, ~29% win. Indian 30% tax (no loss set-off) erases most of the return edge |
| G2 Nifty 80 + gold 20 (Round 4) | 80% Nifty 50 + 20% gold in INR, rebalanced to 80/20 each January; 0.10% on the amount traded; ₹1,00,000 notional | Same return as Nifty, MaxDD ~−29% vs −38%. Paper uses the Nifty price index (no dividends) |
| D2 Permanent Portfolio (Round 7) | 25% each in SPY, TLT, GLD and T-bills, rebalanced to 25x4 on the first US trading day of each year; 0.05% on the amount traded; $100,000 | 60/40-like return minus about 1 point, MaxDD ~−17% vs −31%. Benchmark: 60/40 SPY/TLT |
| P1 India Permanent Portfolio (Round 8, **watch list, not a pass**) | 25% each in Nifty 50, LTGILTBEES (gilt ETF), GOLDBEES and cash at 5.5%, rebalanced each January; 0.10% on the amount traded; ₹1,00,000 | Collecting new data to re-judge it. Backtest (monthly): 9.4%/yr, month-end MaxDD −5% (daily about −11%). Benchmark: 60% Nifty / 40% gilt ETF. A filter removes Yahoo's bad ETF price prints |

`python agent/assistant.py paper` (or `/paper` in Telegram) updates and shows the paper ledger (`journal/paper_ledger.json`). The daily job sends fills and signals. U4 signals arrive the evening after a US close, before the next US open. Verified: replaying from 2022 reproduces the backtest exactly (same 47 U4 entries; same U1 growth). Judge after 6+ months.

**See it on TradingView:** `tradingview/` has Pine scripts for U4 (SPY) and C1 (BTC) with the same rules, for visual checking in Strategy Tester. Steps and expected numbers are in `tradingview/HOW_TO.md`. `tradingview/compare.py` lists our engine's trades so you can compare them with TradingView's "List of trades".

## Research lab (kept for testing new ideas properly)
- `knowledge/`: verified research, Buffett, HFT, India rules, lessons from failures
- `backtest/`: point-in-time backtester. Write rules first (like ROUND2.md), run once, judge on the 2022+ hold-out.
- `agent/server.py`: TradingView webhook → Claude → Telegram pipeline (suggestion-only); no validated strategy feeds it yet.

### Trade booking and learning (agent/review.py)
- Every position is booked when it closes: profit or loss in $ and %, holding days, entry and exit reasons, and the worst and best move while held.
- Each booked trade is reviewed against a reference built by replaying the same engine over 2007-2026: normal win, normal loss, or UNUSUAL loss, plus notes on gaps and deep drawdowns.
- `/report` gives each strategy a health status. GREEN is fine. AMBER means the average trade is worse than bad luck explains. RED means a drawdown beyond the backtest.
- `/pause U4` stops new entries, while exits still run; `/resume U4` undoes it. The agent never changes a strategy's rules by itself.
- Every Sunday it sends the report and rewrites `knowledge/12_paper_trading_lessons.md`, which the AI analyst reads.
- Telegram: `/paper` `/trades` `/report` `/pause X` `/resume X`

## Running it every day
1. Open `.env` in a text editor and paste your **Telegram bot token** (from @BotFather → /newbot) and your **Anthropic API key**. Never paste them into chat.
2. Send any message to your new bot in Telegram, then run `./check_setup.sh`. It prints your chat id; put that in `.env` as `TELEGRAM_CHAT_ID`, then run the check again until everything says OK.
3. Start it with `./run.sh` and leave that terminal open. The daily check runs at 18:30 IST: paper trading fills and signals, plus portfolio alerts once `portfolio.json` exists. Telegram `/paper` works any time.
The computer must be awake for it to run; any missed days are caught up the next time it runs.

## Research notes (every algorithm we've ever tested)
- `research/registry.csv`: one row per pre-registered test (rules, pass bar, result, verdict, status, lesson). Failures stay forever.
- `research/mistakes.csv`: every process mistake, its impact, and the rule it created.
- `research/RESEARCH_LOG.md`: readable summary built from both files with `python3 research/log.py`. It covers the scoreboard, what worked by family, every test, the mistakes, and the method. It also shows how high the significance bar must be for the next test, given how many tests have already been run.
- After each round: add the rows, then rerun `python3 research/log.py`.
