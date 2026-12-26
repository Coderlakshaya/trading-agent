# Trading Research Agent

An evidence-first research lab and paper-trading assistant for Indian and US markets.

The project tests trading ideas the way a scientist would. Rules are written down before any data is run, each test runs once, and every idea is judged on a hold-out period it never saw. Ideas that survive are paper-traded with virtual money, and the assistant reports on them daily through Telegram.

**📊 Live dashboard: [coderlakshaya.github.io/trading-agent](https://coderlakshaya.github.io/trading-agent/)** (updated daily)

> **Disclaimer.** This is a research and learning project, not financial advice. It **never places real orders**. Past backtest results do not guarantee future returns.

---

## Highlights

- **27 pre-registered strategy tests** across Indian stocks, US ETFs, crypto, gold, bonds and machine learning. Every result is kept, including the 21 failures.
- **Paper trading of six strategies**, with every trade booked and reviewed against its backtest, plus a health report (GREEN / AMBER / RED).
- **Runs in the cloud** on GitHub Actions, so the daily update doesn't need your computer.
- **Research agents:** an orchestrator, an idea agent that writes and pre-registers new test queues by itself, a look-ahead reviewer, market desks (India, US, World, Macro, Crypto) on daily, weekly and monthly rules, and a paper agent ([how they work](docs/AGENTS.md)).
- **Market Monitor:** 230 rule-based agents: 16 markets on 15-minute and daily candles, futures and options at real quotes, 580 companies, coins and commodities by sector, and which markets move together. They paper trade intraday and swing rules, log the news behind big moves and report to an orchestrator, with a [live dashboard](https://coderlakshaya.github.io/trading-agent/dashboard/live.html) ([how it works](docs/LIVE_FLOOR.md)).
- **Trade Co-pilot (Telegram):** `/trade SYMBOL buy` gives a pre-trade checklist with trend, events, news, a volatility-based stop and position size, and the history of similar days. `/bought`, `/sold` and `/review` keep a private trade journal and show your habits.
- **Investor autopilot:** `/goal` plans the SIP for a goal, and `/harvest` finds the tax-free long-term gains to book each year.
- **India event research:** pre-registered tests of index inclusions and exclusions, the turn of the month and 52-week highs ([results](docs/rounds/india-events.md)).
- **Daily Signal Sheet:** every evening, what each tested rule says at the latest close (BUY / SELL / HOLD / STAY OUT), why, and the evidence behind it ([journal/SIGNALS.md](journal/SIGNALS.md)). It is rule output, not advice, and no order is ever placed.
- **Daily market journal:** every morning it records what moved in about 85 markets worldwide (India, the US, Europe, Asia, the Americas, bonds, currencies, commodities and crypto), market breadth, the biggest movers with their headlines, IPO news, trend status, and what historically followed similar days ([journal/market](journal/market), running log in [research/market_log.csv](research/market_log.csv)).
- **Automated research:** every day, 5 more pre-registered tests run across 39 markets, plus 4 tests of newer ideas ([queue 2](docs/rounds/auto-research-2.md), finished; now [queue 3](docs/rounds/auto-research-3.md): dip-buying and trend rules on 33 never-tested markets, and low-risk portfolios; then [queue 4](docs/rounds/auto-research-4.md): two walk-forward learners that retrain every month on past data only) (US, international, Indian sectors, commodities, bonds, crypto). Passes join paper trading automatically, and RED strategies are paused automatically ([rules](docs/rounds/auto-research.md)). A daily [why report](research/WHY_REPORT.md) explains the patterns: which markets and strategies work, what their worst periods looked like, and which events were happening then.
- **Telegram assistant** that sends a daily update at 18:30 IST and a weekly report, and answers commands such as `/paper`, `/trades` and `/report`.
- **Honest statistics:**
  - a 2022+ hold-out period;
  - Sharpe measured over cash;
  - a significance bar that rises as more ideas are tested (Bonferroni);
  - a public log of every process mistake.
- **[Live dashboard](https://coderlakshaya.github.io/trading-agent/)**: every paper strategy against its benchmark, booked trades, and the research scoreboard. It's rebuilt and pushed automatically every day.
- **TradingView Pine scripts** for visually checking two of the strategies.

## What we found

| Result | Strategies |
|---|---|
| ✅ **Passed** (paper trading) | **U1** multi-asset trend · **U4** RSI(2) dip-buying on SPY · **C1** Bitcoin 50-day trend · **G2** Nifty 80 / gold 20 · **D2** Permanent Portfolio |
| ⚠️ **Passed, fragile** | **T1** Nasdaq-100 200-day trend: its edge depends on the 2000 start date |
| 👀 **Watch list** | Low-volatility 30 · India turn-of-month · Ethereum trend · Risk parity · **P1** India Permanent Portfolio (paper-tracked) |
| ❌ **Failed** | Breakout and momentum on NSE stocks, Nifty timing, machine-learning prediction, calendar effects, volatility targeting, and others |

**The main lesson:** what worked was **diversification across assets** and **trend-following on crash-prone assets**. Both reduce drawdowns more than they raise returns. Clever timing and ML price prediction did not survive honest testing.

Full details: [research/RESEARCH_LOG.md](research/RESEARCH_LOG.md).

## Quick start

```bash
git clone https://github.com/Coderlakshaya/trading-agent.git
cd trading-agent
./setup.sh                                  # creates .venv, installs packages, creates .env
.venv/bin/python agent/assistant.py paper   # paper-trading status, no keys needed
```

To get the Telegram assistant running, follow **[docs/SETUP.md](docs/SETUP.md)**. It takes about 10 minutes.

## Documentation

| Guide | What it covers |
|---|---|
| [docs/SETUP.md](docs/SETUP.md) | Installation, API keys, the Telegram bot, and keeping it running |
| [docs/USAGE.md](docs/USAGE.md) | Every command (terminal and Telegram), and the paper-trading strategies |
| [docs/RESEARCH_METHOD.md](docs/RESEARCH_METHOD.md) | How a strategy is tested, and how to add your own research round |
| [docs/rounds/](docs/rounds/) | The pre-registered rules and results of every research round |
| [tradingview/HOW_TO.md](tradingview/HOW_TO.md) | Loading the Pine scripts into TradingView and comparing trades |

## Project structure

```
trading-agent/
├── agent/            Assistant, paper-trading engine, trade reviews, Telegram, AI analyst
├── backtest/         Backtest engine and one script per research round (round2.py … round8.py)
│   ├── pit/          Point-in-time Nifty 100 membership (removes survivorship bias)
│   └── results/      Saved outputs of every official run
├── research/         registry.csv (every test), mistakes.csv (every process error), RESEARCH_LOG.md
├── docs/             Setup, usage, research method, and the rules of each round
├── knowledge/        Curated notes (research, risk, Buffett, Indian rules) that the AI analyst reads
├── journal/          Paper-trading ledger and assistant state (created and updated automatically)
├── dashboard/        index.html, the self-contained dashboard (rebuilt daily)
├── tradingview/      Pine scripts and a trade-comparison tool
├── .github/          GitHub Actions: the daily update runs in the cloud at 18:30 IST
├── setup.sh          One-time setup
├── run.sh            Starts the assistant (Telegram + daily check)
└── check_setup.sh    Checks keys, Telegram and data access without printing secrets
```

## Requirements

- Python 3.11 or newer, on macOS, Linux or Windows (WSL).
- Free market data from Yahoo Finance (`yfinance`) and AMFI. No paid data is needed.
- Optional:
  - an Anthropic API key, for the AI rule checker;
  - a Telegram bot token, for messages.

## License

[MIT](LICENSE). Use, modify and share freely. The disclaimer above still applies: this is not financial advice.

## Credits

- Point-in-time Nifty 100 membership data: [marketcalls/india-index-pit-universe](https://github.com/marketcalls/india-index-pit-universe) (MIT).
- Strategy ideas come from the published research cited in each round's rules: Faber, Connors, Moskowitz–Ooi–Pedersen, Browne, and others.
