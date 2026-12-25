# The live practice floor

A team of rule-based bots that watches 16 markets on 15-minute candles, trades on paper during the day, and writes down what happened and what the news said. It runs on your own computer, costs nothing, and contains no code that can place an order.

```bash
.venv/bin/python agent/live_floor.py
```

Then open http://localhost:8765. In Telegram, talk to the orchestrator with `/floor`, `/floor btc`, `/floor report`, `/floor news`, `/floor ipo`, `/floor sectors`, `/floor pause btc` and `/floor resume btc`.

## Who does what

| Bot | How many | Job |
|---|---|---|
| Orchestrator | 1 | Wakes each market's bots in that market's hours, looks up news, scores the bots, writes the daily report |
| Direction | 16 | Bullish, bearish or sideways: price against its 50- and 200-candle averages |
| Candles | 16 | Spots 8 candlestick patterns, then checks an hour later whether each was right |
| Moves | 16 | Spots candles at least 4 times their usual size; the orchestrator adds headlines from that time |
| Breakout, dip, trend | 48 | Intraday paper traders, at most 2 trades a day each |
| Scalp | 16 | Up to 10 trades a day with the market's direction, out at a small profit |
| Finance | 1 | News on banks, companies, technology, industries, central banks and funds; which sectors really moved |
| IPO | 1 | Open and announced IPOs from NSE |

"Bot" means a small set of rules, not a separate AI. None of them invents rules by itself.

## Rules

- A decision uses only finished candles. A trade enters at the next candle's open. If a stop and a target fall inside the same candle, the stop counts.
- Every trade is closed the same day. A stop costs at most 0.25% of the practice account, before costs and price gaps.
- Costs are assumed per round trip: 0.06% in India, Asia and Europe, 0.04% in the US and commodities, 0.20% in crypto.
- A trader that is losing after 30 live trades on a market keeps practising, but its trades no longer count in the practice account.
- "Worth a real test" needs both: beating chance on 60 days of history, with the bar raised for all the comparisons made, and a positive average in at least 30 live cases. Even then the next step is a pre-registered test (see [RESEARCH_METHOD.md](RESEARCH_METHOD.md)), not real money.
- The 60-day study is practice. It is not one of the registered tests and changes no verdict in the research log.

## Limits

- Prices come from a free feed and are 2 to 21 minutes late. This is far too slow for high-frequency trading.
- When the computer sleeps, the bots stop. On the next start they work through the candles they missed (up to 60 days). News is not looked up for old moves.
- Indices cannot be bought directly, and short selling has rules and costs that the paper trades ignore.
- Holidays are not known in advance: the market shows "no new prices".
- Headlines are possible reasons for a move, never proven ones.
- "Up a month later" is a count from the past. When it is close to the figure for any day, the trend adds nothing.

Logs, reports and state stay in `journal/live/`, which is not committed. Test with `python tests/check_live_floor.py`.
