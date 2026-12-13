"""List the trades our engine's U4 and C1 rules make since a start date, to check against TradingView.

    ./run.sh is not needed:  .venv/bin/python tradingview/compare.py [2022-01-01]

Writes journal/tradingview_compare_u4.csv and journal/tradingview_compare_c1.csv
(the same columns TradingView's "List of trades" tab shows) and prints a summary
with and without interest on cash, since the Pine scripts leave interest out.
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "agent"))
import paper  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "journal"


def u4_trades(spy: pd.DataFrame, start: pd.Timestamp):
    ind = spy.assign(sma200=spy.Close.rolling(200).mean(), sma5=spy.Close.rolling(5).mean(),
                     rsi=paper.rsi2(spy.Close))
    idx, rows, holding, pending, entry = ind.index, [], False, None, None
    for i, t in enumerate(idx):
        if pending:                                   # fill at this bar's open
            kind, sig_t = pending
            if kind == "BUY":
                entry = {"signal": sig_t, "entry_date": t, "entry_px": ind.Open[t]}
                holding = True
            else:
                rows.append({**entry, "exit_signal": sig_t, "exit_date": t, "exit_px": ind.Open[t]})
                holding = False
            pending = None
        if t < start or pd.isna(ind.sma200[t]):
            continue
        tgt, _ = paper.u4_target(ind, t, holding)
        if tgt is not None and i + 1 < len(idx):
            pending = ("BUY" if tgt else "SELL", t)
    return pd.DataFrame(rows), (entry if holding else None)


def c1_trades(btc: pd.Series, start: pd.Timestamp):
    sma = btc.rolling(50).mean()
    rows, entry = [], None
    for t in btc.index[btc.index >= start]:
        up = btc[t] > sma[t]
        if up and entry is None:
            entry = {"entry_date": t, "entry_px": btc[t]}
        elif not up and entry is not None:
            rows.append({**entry, "exit_date": t, "exit_px": btc[t]})
            entry = None
    return pd.DataFrame(rows), entry


def finish(df, cost, name, last_px, open_lot):
    if df.empty:
        return df
    df["ret_net_%"] = ((df.exit_px / df.entry_px) * (1 - cost) / (1 + cost) - 1) * 100
    growth = (1 + df["ret_net_%"] / 100).prod()
    open_txt = ""
    if open_lot:
        g = last_px / open_lot["entry_px"] * (1 - cost) / (1 + cost)
        growth *= g
        open_txt = f", plus 1 OPEN trade since {open_lot['entry_date'].date()} ({(g - 1) * 100:+.2f}% if closed now)"
    wins = (df["ret_net_%"] > 0).mean() * 100
    print(f"{name}: {len(df)} closed trades, {wins:.0f}% winners, avg {df['ret_net_%'].mean():+.2f}%{open_txt}")
    print(f"   growth WITHOUT interest on cash (what TradingView shows): {(growth - 1) * 100:+.2f}%")
    for c in df.columns:
        if c.endswith("date") or c.endswith("signal"):
            df[c] = pd.to_datetime(df[c]).dt.date
    return df.round(4)


def main():
    start = pd.Timestamp(sys.argv[1] if len(sys.argv) > 1 else "2022-01-01")
    data = paper.download()
    spy, btc = data["SPY"], data["BTC-USD"].Close
    OUT.mkdir(exist_ok=True)

    u4, u4_open = u4_trades(spy, start)
    u4 = finish(u4, paper.COST, "U4 (SPY)", spy.Close.iloc[-1], u4_open)
    u4.to_csv(OUT / "tradingview_compare_u4.csv", index=False)

    c1, c1_open = c1_trades(btc, start)
    c1 = finish(c1, paper.COST_C1, "C1 (BTC)", btc.iloc[-1], c1_open)
    c1.to_csv(OUT / "tradingview_compare_c1.csv", index=False)
    print(f"Saved journal/tradingview_compare_u4.csv and _c1.csv (trades since {start.date()}).")


if __name__ == "__main__":
    main()
