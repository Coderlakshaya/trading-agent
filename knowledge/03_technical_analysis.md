# 03 — Technical Analysis Toolkit

Distilled from: *Technical Analysis of the Financial Markets* (John Murphy), *Encyclopedia of Chart Patterns* (Bulkowski, statistics-based), *Evidence-Based Technical Analysis* (Aronson), *Trading for a Living* (Alexander Elder), *Come Into My Trading Room* (Elder), Dow theory, Wyckoff method, Steve Nison on candlesticks.

## Honest framing
Most indicators are transformations of price and volume and are largely redundant with each other. Aronson's critique: many TA rules fail out-of-sample once data-mining bias is accounted for. Use few tools, test them, and prefer simple.

## Trend and structure
- Trend = higher highs/higher lows (up) or lower highs/lower lows (down). Trade with the higher-timeframe trend.
- Support/resistance are zones, not lines. Broken resistance often becomes support.
- Multi-timeframe (Elder's "triple screen"): higher timeframe for direction, middle for the setup, lower for timing entry.
- Moving averages: 20/50 EMA for pullback entries, 50/200 for regime. Above a rising 200 = bull regime.
- Regime filter: ADX > 20-25 suggests trending (use trend/breakout tools); ADX < 20 suggests range (fade extremes or stand aside).

## Momentum / oscillators
- RSI(14): in an uptrend it tends to hold 40-80; in a downtrend 20-60. Overbought is not a sell signal in strong trends.
- MACD: momentum confirmation, divergences are warnings, not triggers.
- Divergence needs a structural break to be actionable.

## Volatility
- ATR(14) for stops and sizing. Typical stop 1.5-2.5 × ATR.
- Bollinger squeeze (low band width) often precedes expansion; direction unknown until breakout.

## Volume and Wyckoff
- Breakouts on rising volume are more reliable; low-volume breakouts fail more often.
- Wyckoff cycle: accumulation → markup → distribution → markdown. Look for springs / upthrusts at range edges, "effort vs result" divergences.

## Patterns (Bulkowski-style realism)
- Patterns work better in the direction of the prevailing trend.
- Patterns fail often (exact rates vary by pattern and study; not verified here). The edge comes from stops and payoff ratio, not certainty. See 00_verified_research.md §4: individual indicator rules rarely survive data-snooping tests.
- Candlesticks (Nison): engulfing, hammer, shooting star, doji matter *at key levels* only.

## Setups the agent understands
1. **Trend pullback:** uptrend, pullback to 20/50 EMA or prior breakout level, reversal candle, volume pickup.
2. **Breakout:** tight base/consolidation, close above resistance on ≥ 1.5× average volume.
3. **Range fade:** range-bound regime, rejection at range edge with confirming candle.
4. **Failed breakout reversal:** break of level, fast return inside range.

## Avoid
- Trading into major support/resistance with no room (< 1.5R to next level).
- Entries > 2 ATR extended from the moving average.
- Signals during first 15 min after open and last 10 min before close (noise/liquidity), unless the strategy is explicitly built for them.
