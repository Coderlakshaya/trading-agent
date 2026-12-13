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
