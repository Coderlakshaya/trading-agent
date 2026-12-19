# Research rounds

Each file holds the pre-registered rules, written before the run, followed by the RESULT section, filled in after a single run.

| Round | File | Tests | Passed |
|---|---|---|---|
| 1a | [round-1a-swing-v1.md](round-1a-swing-v1.md) | V1 trend breakout on NSE large caps (results: [backtest/RESULTS.md](../../backtest/RESULTS.md)) | — |
| 1b | [round-1b-momentum.md](round-1b-momentum.md) | V2 12-1 momentum, point-in-time Nifty 100 | — |
| 2 | [round-2.md](round-2.md) | A low-vol 30, B timed Nifty, C low-vol + timing | — |
| 3 | [round-3.md](round-3.md) | U1–U6: US multi-asset trend, dual momentum, sector momentum, RSI(2), turn-of-month | U1, U4 |
| 4 | [round-4.md](round-4.md) | C1, C2 Bitcoin; G1, G2 gold | C1, G2 |
| 5 | [round-5.md](round-5.md) | M1–M3 machine learning on Indian markets | — |
| 6 | [round-6.md](round-6.md) | I1–I3 India versions of the winners; C3 Ethereum | — |
| 7 | [round-7.md](round-7.md) | T1 Nasdaq trend, T2 oil + silver trend, D1 risk parity, D2 Permanent Portfolio | T1 (fragile), D2 |
| 8 | [round-8.md](round-8.md) | P1 India Permanent Portfolio | — (watch list) |
| auto | [auto-research.md](auto-research.md) | 190 pre-registered tests (5 templates × 39 markets), 5 a day on GitHub Actions; passes go to paper trading automatically | see the registry |
| auto 2 | [auto-research-2.md](auto-research-2.md) | 106 pre-registered tests of new ideas: volatility filter, fast re-entry, Treasuries instead of cash, country and sector rotation, low-volatility Nifty 100; 4 a day | see the registry |
| auto 3 | [auto-research-3.md](auto-research-3.md) | 88 pre-registered tests on 33 never-tested markets: RSI2 dip-buying, 50- and 100-day trend (Indian sectors), and four low-risk portfolios judged on risk-adjusted return; 4 a day after queue 2 | see the registry |
| auto 4 | [auto-research-4.md](auto-research-4.md) | 144 pre-registered tests of two walk-forward learners (a monthly rule selector and a monthly-retrained logistic model) on all 72 markets; no look-ahead, checked | see the registry |
| India events | [india-events.md](india-events.md) | 6 pre-registered tests of India-specific effects: Nifty 100 inclusion and exclusion (before and after), turn of the month on the Nifty 50, and a 52-week-high portfolio; run once | see the registry |

The code for each round is in `backtest/` (`backtest.py`, `momentum.py`, `round2.py` … `round8.py`), and the saved outputs are in `backtest/results/`.
