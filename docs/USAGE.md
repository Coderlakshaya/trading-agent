# Usage

All commands run from the project folder. `./run.sh <command>` loads `.env` for you. Alternatively, use `.venv/bin/python agent/assistant.py <command>`.

## Paper trading

| Terminal | Telegram | What it does |
|---|---|---|
| `./run.sh paper` | `/paper` | Updates the ledger with new prices and shows every strategy's status |
| `./run.sh trades` | `/trades` | The booked trades, with entry and exit reasons and an automatic review |
| `./run.sh report` | `/report` | Health check against the backtest: GREEN, AMBER or RED |
| — | `/pause U4`, `/resume U4` | Stops or restarts *new entries* for one strategy. Exits still run. |

The ledger is `journal/paper_ledger.json`. Every closed position is booked with:
- profit or loss;
- holding days;
- entry and exit reasons;
- the worst and best move while it was held.

Each booked trade is then reviewed against a reference built by replaying the same engine over 2007–2026.

### The strategies

| ID | Strategy | Rules | Backtest expectation |
|---|---|---|---|
| U1 | Multi-asset trend | SPY, EFA, IEF, VNQ and DBC at 20% each. Each is held only above its 10-month SMA, otherwise T-bills. Monthly. | About 5% a year; MaxDD about −15% vs −47% |
| U4 | RSI(2) dip-buying on SPY | Buy at the next open if SPY > SMA200 and RSI(2) < 10. Sell at the next open after a close above SMA5. | About +0.2–0.5% per trade; in the market about 11% of the time |
| C1 | Bitcoin trend | Hold BTC while its daily close > 50-day SMA, otherwise T-bills. 0.15% per side. | MaxDD about −58% vs −83% |
| G2 | Nifty 80 / gold 20 | 80% Nifty 50 and 20% gold in INR, rebalanced every January | Same return as Nifty; MaxDD about −29% vs −38% |
| D2 | Permanent Portfolio | SPY, TLT, GLD and T-bills at 25% each, rebalanced every January | About 1 point a year below 60/40; MaxDD about −17% vs −31% |
| P1 | India Permanent Portfolio *(watch list)* | Nifty 50, a gilt ETF, a gold ETF and cash at 25% each, rebalanced every January | Being tracked to collect new data; not a pass |

The full rules and results are in [docs/rounds/](rounds/).

## Research agents

Send `/agents` on Telegram to see the status of each agent and desk. See [AGENTS.md](AGENTS.md) for how they work.

For intraday practice, open the [live dashboard](https://coderlakshaya.github.io/trading-agent/dashboard/live.html) and send `/floor` on Telegram. See [LIVE_FLOOR.md](LIVE_FLOOR.md).

## Trade Co-pilot

Before a trade, send `/trade TATAMOTORS buy 100000 1` (symbol, side, capital, % of capital you accept to lose). The reply is a checklist:
- **Trend:** the stock against its 50- and 200-day averages, and the market's trend.
- **Short term:** RSI(2), the 5-day move and volatility against its usual level.
- **Events:** the next results date and the week's headlines.
- **Size:** a stop-loss two daily ranges away, and a size so that hitting the stop costs at most your chosen risk.
- **History:** what followed past days that looked like today, next to all days.
- **Warnings:** for example, buying below the 200-day, chasing a run-up, or results due soon.

Log your trades with `/bought SYMBOL QTY PRICE STOP` and `/sold SYMBOL QTY PRICE`. Then `/review` shows your record:
- win rate, payoff and profit factor;
- trades without a stop;
- stops that were moved or ignored;
- whether you hold losers longer than winners.

The journal (`journal/my_trades.csv`) stays on your computer. It is git-ignored and never published.

## Investor autopilot

- **Goal planning:** `/goal 5000000 15 200000` gives the monthly SIP that reaches a goal at 8%, 10% and 12% a year, flat and with a 10% yearly step-up. It also shows the goal in today's money at 6% inflation.
- **Tax harvesting:** `/harvest` lists which long-term equity fund lots to sell and buy back to use the yearly Rs 1,25,000 tax-free long-term gain. It needs purchase `lots` for each fund in `portfolio.json`; see `portfolio.example.json`.
- Both are arithmetic, not advice. Check the current tax rules before acting.

## Signal Sheet

With the 18:30 IST update, Telegram gets a **Signal Sheet**: for each strategy in paper trading, what its tested rule says at the latest close.

| Action | Meaning |
|---|---|
| BUY or SELL | the rule changed its mind at this close |
| HOLD | in the market, nothing changed |
| STAY OUT or WAIT | out of the market, nothing changed |
| REBALANCE | a scheduled reset of a fixed mix |

Each line also says **why**, for example how far the price is from the average the rule watches. The full sheet in [journal/SIGNALS.md](../journal/SIGNALS.md) adds:
- the backtest evidence;
- the paper result so far;
- a short note on how the rule works.

Send `/signals` on Telegram to see the latest sheet again. The sheet is rule output, not personal advice: no order is placed, and the decision is yours.

## Dashboard

```bash
./run.sh dashboard        # updates paper trading, then writes dashboard/index.html
open dashboard/index.html # macOS; on Linux use xdg-open
```

`dashboard/index.html` is one self-contained page, with no external scripts. It shows:
- every paper strategy against its benchmark (both indexed to 100), with hover values and its health status;
- the booked trades, with their automatic reviews;
- the research scoreboard, with pass rates by strategy family and a filterable table of all tests.

The assistant rebuilds it after every daily update. It follows your system's light or dark mode.

**Publishing.** After each daily update, `agent/publish.py` commits and pushes only the generated files: the paper ledger, the dashboard and the paper-trading lessons. GitHub Pages then serves the dashboard at `https://<user>.github.io/trading-agent/`.
- It never stages anything else.
- It blocks the push if the changes look like they contain a secret.
- Set `AUTO_PUBLISH=0` in `.env` to turn it off.
- On a fork, enable Pages under **Settings → Pages → Deploy from branch → main / root**.

## Long-term portfolio (optional, needs `portfolio.json`)

| Terminal | Telegram | What it does |
|---|---|---|
| `./run.sh status` | `/status` | Value, allocation vs target, drift, and drawdown from the peak |
| `./run.sh sip [amount]` | `/sip` | How to split this month's SIP toward the underweight funds |
| `./run.sh rebalance` | `/rebalance` | Rebalancing advice, only when a fund drifts beyond the band |
| `./run.sh units 1 523.41` | `/units 1 523.41` | Updates the units you hold |
| `./run.sh check "idea"` | `/check idea` | Claude judges an idea against your written rules: ALIGNED, BREAKS MY RULES or UNTESTED |
| `./run.sh find nifty 50` | — | Searches AMFI scheme codes |

## Research

```bash
.venv/bin/python backtest/round8.py         # rerun any round (results are saved in backtest/results/)
python3 research/log.py                     # rebuild research/RESEARCH_LOG.md from the CSVs
.venv/bin/python tradingview/compare.py     # list engine trades to compare with TradingView
```

See [RESEARCH_METHOD.md](RESEARCH_METHOD.md) to add a new round.

## TradingView webhook (advanced, optional)

`agent/server.py` accepts TradingView alerts and sends Claude's suggestion to Telegram. It never places orders. It needs a paid TradingView plan for webhooks and a public URL:

```bash
.venv/bin/uvicorn agent.server:app --port 8000
```

## Daily market journal

Every morning at 09:00 IST, before the research batch, `backtest/market_journal.py` writes `journal/market/<date>.md` and sends a short Telegram summary. It covers:
- about 85 markets worldwide:
  - India: Nifty 50, Sensex, Bank, Next 50, Nifty 500, Midcap, VIX and 14 sectors;
  - the US: S&P 500, equal-weight S&P, Nasdaq, Dow, Russell 2000, VIX and 11 sectors;
  - Europe, Asia-Pacific, the Americas and Israel;
  - US yields from 3 months to 30 years, bond funds and bond volatility;
  - six currencies including the dollar index and USD/INR;
  - eight commodities;
  - three cryptocurrencies;
- a world summary by region, and how many major markets are below their 200-day average;
- breadth: the share of Nifty 100 stocks that rose and that are above their 200-day average, 1-year highs and lows, and equal-weight versus size-weighted US performance;
- each market's 1-day and 5-day move, and whether the move was unusual (more than 2.5× its normal daily range);
- the 5 biggest risers and fallers among today's Nifty 100 members and 24 US mega caps, with headlines that name the company;
- headlines (title, source and link only) on India, the RBI and the Indian economy, the US, the Fed and the US economy, Europe and Asia, commodities, crypto, and Indian and US IPOs;
- trend status (above or below the 50- and 200-day averages), which is what the trend strategies react to;
- what historically followed similar days, including how the US session relates to the next Nifty session.

Every day's numbers are also appended to `research/market_log.csv`, so patterns can be studied over time.

The optional "why it moved" section is written by Claude from the day's headlines only, and it marks causes as likely, not proven. To turn it on, add an Anthropic API key as the repository secret `ANTHROPIC_API_KEY`. Without it, the journal still runs.

Run it by hand with `python backtest/market_journal.py`, or with `--no-ai` to skip the Claude section.
