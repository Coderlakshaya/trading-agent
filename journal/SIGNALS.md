# SIGNAL SHEET 2027-01-03 (closes up to 2026-12-31 US, 2027-01-01 India)

What each tested rule says. Rule output, not personal advice; no order is placed. You decide.

Action today: G2 REBALANCE 80% Nifty 50 / 20% gold; D2 REBALANCE 25% each SPY / TLT / GLD / cash; P1 REBALANCE 25% each Nifty / gilt ETF / gold ETF / cash

## HOLD: U1 multi-asset trend

- **Why:** decides only at month-end (next: 2026-12-31). Now: SPY out (-1.2% vs 10-month avg); EFA out (-2.6% vs 10-month avg); IEF held (-1.6% vs 10-month avg); VNQ held (+1.8% vs 10-month avg); DBC out (-6.2% vs 10-month avg)
- **Evidence:** Backtest: CAGR 4.8% vs 5.8%; MaxDD -14.5% vs -47%; hold-out DD -7.4% vs -18.3%. Paper so far: -0.5%.
- **How it works:** Trend rules don't predict; they step aside when a fall is already under way and come back once it recovers. They lose a little in choppy markets to avoid big losses in long falls.

## STAY OUT: U4 RSI(2) SPY dips

- **Why:** -1.5% vs its 200-day average 734.29: no uptrend, so no dip-buying
- **Evidence:** Backtest: 268 trades, 73% wins, +0.49%/trade, t 4.83; hold-out +0.23%; verified on TradingView. Paper so far: +0.2%.
- **How it works:** Dip-buying in an uptrend: short, sharp drops inside a rising market have tended to bounce within days. The 200-day filter keeps it out of falling markets, where dips keep falling.

## STAY OUT: C1 Bitcoin trend

- **Why:** 9.9% below its 50-day average 52,623.92; buys back on a close above it
- **Evidence:** Backtest: Sharpe 1.41 vs 1.01; MaxDD -58% vs -83%; t 3.24; verified on TradingView. Paper so far: +0.2%.
- **How it works:** Trend rules don't predict; they step aside when a fall is already under way and come back once it recovers. They lose a little in choppy markets to avoid big losses in long falls.

## REBALANCE: G2 Nifty 80 + gold 20 (INR)

- **Why:** no timing: hold the mix, rebalance back to target on the first trading day of the year (next: January 2027)
- **Evidence:** Backtest: 14.2% vs 14.1%; MaxDD -29% vs -38%; Sharpe 1.01 vs 0.85; correlation -0.03. Paper so far: -2.7%.
- **How it works:** A fixed mix of assets that don't fall together, rebalanced once a year: it sells what rose and buys what fell, without any forecast.

## REBALANCE: D2 Permanent Portfolio 25x4

- **Why:** no timing: hold the mix, rebalance back to target on the first trading day of the year (next: January 2027)
- **Evidence:** Backtest: xSharpe 0.70 vs 0.59; DD -16.9% vs -31.4%; hold-out DD -16.1% vs -26.8%; CAGR 6.9% vs 8.0%. Paper so far: -1.5%.
- **How it works:** A fixed mix of assets that don't fall together, rebalanced once a year: it sells what rose and buys what fell, without any forecast.

## REBALANCE: P1 India Permanent Portfolio (watch)

- **Why:** no timing: hold the mix, rebalance back to target on the first trading day of the year (next: January 2027)
- **Evidence:** Backtest: xSharpe 0.72 vs 0.56; MAR 1.98 vs 0.64; DD -4.8% vs -17.1%; CAGR 9.4% vs 10.9%; hold-out DD -4.8% vs -8.8% (4 pts). Paper so far: -1.3%.
- **How it works:** A fixed mix of assets that don't fall together, rebalanced once a year: it sells what rose and buys what fell, without any forecast.

## STAY OUT: A106 RSI2 on UK (EWU)

- **Why:** -0.8% vs its 200-day average 46.26: no uptrend, so no dip-buying
- **Evidence:** Backtest: t 3.84; xSharpe 0.64 vs 0.24; hold-out 0.67 vs 0.42; DD -12% vs -64%; CAGR 6.1% vs 5.2%. Paper so far: +0.2%.
- **How it works:** Dip-buying in an uptrend: short, sharp drops inside a rising market have tended to bounce within days. The 200-day filter keeps it out of falling markets, where dips keep falling.

---

BUY / SELL: the rule changed its mind at this close; paper trading acts at the next open (Bitcoin: at the close). HOLD: in the market, rule unchanged. STAY OUT / WAIT: out of the market, rule unchanged. REBALANCE: a scheduled reset of a fixed mix.
