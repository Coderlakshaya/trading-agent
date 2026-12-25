# The research agents

The research runs by itself every day on GitHub Actions. No real money is used anywhere: every strategy that passes is traded on paper only.

| Agent | File | What it does |
|---|---|---|
| Orchestrator | `backtest/swarm.py`, called from `backtest/auto_research.py` | Each day, decides what runs. It gives every market desk a share of the day's tests and calls the idea agent when less than about a week of tests is left. |
| Idea agent | `backtest/idea_agent.py` | Reads what all earlier tests found and proposes the next queue of up to 60 tests. With an `ANTHROPIC_API_KEY` secret, Claude proposes them, with reasons. Without one, a systematic explorer proposes untested blocks, timeframes and markets. |
| Reviewer | `agent/grammar.py` (`causal_check`) | Rejects any rule that could see future prices, using synthetic data only. Also drops duplicates of anything tested before. |
| Market desks | `backtest/swarm.py` | India, US, World, Macro (commodities, bonds, real estate) and Crypto. Each runs the next queued tests of its own markets, so every market is tested every day. |
| Timeframe desks | `agent/grammar.py` | Daily, weekly and monthly versions of the rules. Results are reported per timeframe. |
| Paper agent | `agent/paper.py`, `agent/daily_job.py` | Trades every PASS on paper from the next day. It pauses a strategy that falls more than 1.5x its backtest drawdown. |

## The rules the agents keep

- **Fixed building blocks only.** The idea agent writes JSON specs from the blocks in `agent/grammar.py`: trend, crossover, momentum, breakout, RSI dip, z-score dip, with optional filters and timeframes. It never writes code.
- **Pre-registration.** Before any test of a new queue runs on real data, the queue, its rules (`research/strategy_specs.json`) and a rules document (`docs/rounds/auto-research-N.md`) are committed and pushed.
- **A rising bar.** The Bonferroni bar comes from every test ever planned (`research/swarm_state.json`). The more ideas the agents try, the harder each one must be to pass.
- **Run once.** No test is ever re-run or edited. A new idea is a new queue.

## Commands

- Telegram `/agents` shows the status of each agent and desk.
- `python backtest/swarm.py --status` shows the same locally.
- To ask for a new queue now, run the *Daily automated research* workflow with **ideas** ticked.
- To register ideas written in a Claude session, with no API key: read `python backtest/idea_agent.py --lessons`, write them as JSON, then run `python backtest/idea_agent.py --proposal ideas.json`. They get the same review and pre-registration.
- To let Claude write the ideas through the paid API, add the secret yourself in your terminal: `gh secret set ANTHROPIC_API_KEY`. Never paste a key in chat.

## Known limits

- Weekly and monthly bars are decided on the last trading day of the period. When that day is a holiday, live trading decides one day later than the backtest.
- With a fixed menu of blocks, the agents explore combinations; they do not invent new kinds of signals.
