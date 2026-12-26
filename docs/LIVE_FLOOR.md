# Market Monitor

A team of rule-based bots that watches 16 markets on 15-minute candles, trades on paper during the day, and writes down what happened and what the news said. It runs on GitHub Actions, so no computer has to stay on. It costs nothing and contains no code that can place an order.

Dashboard: https://coderlakshaya.github.io/trading-agent/dashboard/live.html

A round is planned every 15 minutes, but GitHub starts it late ([live-floor.yml](../.github/workflows/live-floor.yml)). The daily report comes on Telegram, without a sound, in the night. While the Telegram assistant is running, talk to the orchestrator with `/floor`, `/floor btc`, `/floor report`, `/floor news`, `/floor ipo`, `/floor sectors`, `/floor pause btc` and `/floor resume btc`.

## Who does what

| Bot | How many | Job |
|---|---|---|
| Orchestrator | 1 | Wakes each market's bots in that market's hours, looks up news, scores the bots, writes the daily report |
| Direction | 16 | Bullish, bearish or sideways: price against its 50- and 200-candle averages |
| Candles | 16 | Spots 8 candlestick patterns, then checks an hour later whether each was right |
| Moves | 16 | Spots candles at least 4 times their usual size; the orchestrator adds headlines from that time |
| Breakout, dip, trend | 48 | Intraday paper traders, at most 2 trades a day each |
| Last hour | 16 | Joins the day's direction for the last hour, if the day has moved clearly |
| Quick | 16 | Up to 6 short trades a day with the market's direction, at most an hour, only when the target is at least 3 times the costs |
| Swing | 16 | Daily candles: buys above the 20-day high, sells short below the 20-day low, out on a 10-day break the other way |
| Pullback | 16 | Daily candles: buys a sharp dip above the 200-day average, out on a close above the 5-day average |
| Long hold | 16 | Daily candles: holds while the price is above its 100-day average and began higher than 3 months before |
| Futures | 4 | One lot of the Nifty, Bank Nifty, Reliance and HDFC Bank future with the daily trend |
| Options | 24 | Option buyer, spread and range (iron condor) on those four and on SPY, QQQ, Apple and Nvidia |
| Research | 16 | One per market: what the registered tests said, which bots win or lose, how much is fees, with or against the trend |
| Finance | 1 | News on banks, companies, technology, industries, central banks and funds; which sectors really moved |
| IPO | 1 | Open and announced IPOs from NSE |
| Breadth | 6 | Trend and change of 580 names by market and sector: Nifty 100, S&P 100, FTSE 100, DAX, CAC 40, Hang Seng, 60 of the Nikkei 225, 25 commodities, 30 coins. Watched, not traded |
| Links | 1 | Which of the 16 markets rose and fell in the same weeks over the last year |
| Charts | 1 | Candles of 15 minutes, 1 hour, 4 hours and 1 day for the 16 markets, with patterns, markets that moved along and that day's headlines |

"Bot" means a small set of rules, not a separate AI. None of them invents rules by itself.

## Rules

- A decision uses only finished candles. A trade enters at the next candle's open. If a stop and a target fall inside the same candle, the stop counts.
- Intraday trades are closed the same day. Swing, pullback and long-hold trades are decided after a finished day and filled at the next day's open. A stop costs at most 0.25% of the practice account, before costs and price gaps.
- Costs are assumed per round trip: 0.06% in India, Asia and Europe, 0.04% in the US and commodities, 0.20% in crypto.
- Orders, set once a day from closed trades: 10 trades and losing on a market, half size; 30 and losing, rest (it keeps practising but does not count; futures and options open nothing new); a kind of bot losing clearly over all markets (30 trades, t below -2), half size. Size is never raised.
- The scalp trader was retired on 26 December 2026 after 29 crypto trades with none won: its target could be smaller than the fees. Its trades stay in the record.
- Futures and options use real quotes (NSE; Yahoo for the US), bought at the asked and sold at the bid price, one lot, one new trade a day per bot. Results are shares of a separate practice account of 20 lakh rupees (US: 100,000 dollars). Assumed fees are in `agent/live_fno.py`.
- The swing rules were not run over old prices here: that is what the registered tests are for. RSI(2) pullbacks passed on the US index and the UK fund there, without the stop used here.
- "Worth a real test" needs both: beating chance on 60 days of history, with the bar raised for all the comparisons made, and a positive average in at least 30 live cases. Even then the next step is a pre-registered test (see [RESEARCH_METHOD.md](RESEARCH_METHOD.md)), not real money.
- The 60-day study is practice. It is not one of the registered tests and changes no verdict in the research log.

## Limits

- Futures and options are looked at once a round, so a price can pass a stop before it is seen. Dividends on shares, margin calls and overnight interest are ignored.
- Prices come from a free feed and are 2 to 21 minutes late. This is far too slow for high-frequency trading.
- GitHub starts scheduled runs late, by 4 to 7 hours for this repository in December 2026, and skips some. The page shows the time of its last update. The next round works through every candle since the last one (up to 60 days back), so the trades are the same; they are only written down later. News is not looked up for moves older than 3 hours.
- Indices cannot be bought directly, and short selling has rules and costs that the paper trades ignore.
- The lists of companies were read in December 2026 and do not follow later index changes. Companies have daily figures only; the shorter candles are for the 16 markets.
- Headlines for older days fill in a few per round, back to 45 days. "Moved together" says nothing about which market leads.
- Holidays are not known in advance: the market shows "no new prices".
- Headlines are possible reasons for a move, never proven ones.
- "Up a month later" is a count from the past. When it is close to the figure for any day, the trend adds nothing.

Logs, reports and state are on the public [live-floor branch](https://github.com/Coderlakshaya/trading-agent/tree/live-floor), one commit a day.

To run a separate copy on your own computer with a round every 5 minutes: `.venv/bin/python agent/live_floor.py`, then http://localhost:8765. Its files stay in `journal/live/`. Test with `python tests/check_live_floor.py`.

## IPOs

`agent/live_ipo.py` reads NSE once an hour: open, announced and not yet listed issues, their lot size, official demand and the company's report. It also keeps a two-year record of main-board listings (`agent/ipo_past.json` is the starting record) and compares the first price and the price after 21 trading days with the issue price, grouped by demand. The four demand groups were fixed before the results were computed. This describes the past; it is not a tested strategy or a recommendation. Grey market premiums are left out because they are unofficial and SEBI warned against relying on them on 23 November 2026. On 16 December 2026 it told the firms it regulates not to publish them, and the main IPO sites checked on 26 December no longer showed them, so there is no reliable source to read.

An outside timer (cron-job.org) starts a round every 15 minutes, because GitHub's own schedule runs hours late.
