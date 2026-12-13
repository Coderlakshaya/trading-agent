# Seeing U4 and C1 on TradingView

These two scripts follow **the same rules** as our paper engine. TradingView only shows the strategies; the official P&L record stays in our engine (Telegram `/paper`, `/trades`).

| File | Chart to open | Timeframe |
|---|---|---|
| `u4_rsi2_spy.pine` | `AMEX:SPY` | 1D |
| `c1_btc_trend.pine` | `BITSTAMP:BTCUSD` (or `COINBASE:BTCUSD`) | 1D |

## Add a script (about 2 minutes, free account is fine)
1. Open tradingview.com, open the chart named in the table and set it to **1D**.
2. For SPY only: click **ADJ** at the bottom right of the chart (adjust for dividends). Our data is dividend-adjusted.
3. At the bottom of the screen, open **Pine Editor**, delete what's there and paste the whole `.pine` file.
4. Click **Save** (give it a name), then **Add to chart**.
5. Open **Strategy Tester** at the bottom: **Overview** shows the P&L, **List of trades** shows every trade.

You'll see green shading while the strategy holds, buy/sell arrows, and a status box at the top right saying what the next action is.

## Checking it against our engine
1. Open the script's settings (gear icon) and set **Start trading from** to `2022-01-01`.
2. Compare with the trade lists from our engine:
   - `journal/tradingview_compare_u4.csv`
   - `journal/tradingview_compare_c1.csv`

   To regenerate them: `.venv/bin/python tradingview/compare.py 2022-01-01`
3. Compare **dates and % returns**, not prices. TradingView's dividend-adjusted SPY price differs a little from Yahoo's.

Expected result (since 2022-01-01, run on 2026-12-13):

| | Trades | Winners | Avg trade | Growth without interest |
|---|---|---|---|---|
| U4 | 47 | 66% | +0.23% | +10.85% |
| C1 | 52 | 21% | +2.54% | +142.67% |

Small differences are normal: different data vendors close a day or price a little differently. A different **number** of trades or many different dates means something is wrong. Tell me and I'll investigate.

**Why TradingView shows less than `/paper`:** our engine also earns US T-bill interest on cash while a strategy is out of the market. The scripts don't model that.

### Verified on TradingView (2026-12-13)
- **U4 on AMEX:SPY:** 160 trades since 2007 and 47 since 2022, the same as our engine. Dates and % returns match to 0.01% (checked the 14 most recent trades).
- **C1 on BITSTAMP:BTCUSD:** 53 trades vs our 52. All dates match except two borderline days where Bitstamp's close sat a hair above the 50-day average and Yahoo's didn't:
  - Feb 14 vs Feb 13, 2022 (entry one day apart);
  - an extra 1-day trade on Bitstamp, Dec 26 → 27, 2022 (−1.6%).

  Returns differ by about 0.1–0.3% per trade because the two vendors' prices differ slightly.
- **Free-plan limits:** only one session at a time (close TradingView in other browsers) and only one saved script. U4 is the saved one; C1 has to be pasted again after a reload.

## Alerts (optional)
Both scripts send alerts. On the chart, click **Alert** and choose the strategy as the condition. TradingView then notifies you when a buy or sell signal fires. This is optional, because our Telegram bot already tells you every day.

## Limits
- **U1** (5-ETF trend) can't be one TradingView chart. It stays in our engine only.
- Never connect these to a broker for automatic orders. They are for checking, not trading.
