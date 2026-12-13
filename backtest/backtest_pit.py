"""Survivorship-bias-reduced rerun of Strategy v1: only stocks IN the Nifty 100 on each date
may be entered. Membership: marketcalls/india-index-pit-universe (MIT), validated by its author
against 10 archived NSE constituent files. Coverage starts 2015, so the test runs 2016-now
(2015 used as indicator warm-up for most names; 252-day indicators need history before entry).

Also reruns the ORIGINAL biased universe over the same 2016-now window for an apples-to-apples
comparison.
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import backtest as bt  # noqa: E402
from universe import INDEX, SECTOR_OF, SYMBOLS  # noqa: E402

PIT = Path(__file__).parent / "pit" / "broad_intervals_NIFTY100.csv"
START = "2016-01-01"
KEYWORDS = [("BANK", "FIN"), ("FINANC", "FIN"), ("INSURANCE", "FIN"), ("CAPITAL", "FIN"),
            ("HOUSING", "FIN"), ("PHARMA", "PHARMA"), ("LAB", "PHARMA"), ("HEALTH", "PHARMA"),
            ("STEEL", "METALS"), ("METAL", "METALS"), ("ZINC", "METALS"), ("MINING", "METALS"),
            ("CEMENT", "MATERIALS"), ("CHEMICAL", "MATERIALS"), ("MOTOR", "AUTO"), ("AUTO", "AUTO"),
            ("TYRE", "AUTO"), ("POWER", "ENERGY"), ("PETROLEUM", "ENERGY"), ("OIL", "ENERGY"),
            ("GAS", "ENERGY"), ("ENERGY", "ENERGY"), ("TECH", "IT"), ("INFO", "IT"), ("SOFTWARE", "IT"),
            ("CONSULTANCY", "IT"), ("SPIRITS", "CONSUMER"), ("FOODS", "CONSUMER"), ("PAINT", "CONSUMER"),
            ("RETAIL", "CONSUMER"), ("TELE", "OTHER"), ("REALTY", "OTHER"), ("PROPERT", "OTHER"),
            ("ELECTRONICS", "INDUSTRIAL"), ("AERONAUTICS", "INDUSTRIAL"), ("ENGINEERING", "INDUSTRIAL")]


def sector_for(sym, company):
    if sym in SECTOR_OF:
        return SECTOR_OF[sym]
    up = company.upper()
    for k, sec in KEYWORDS:
        if k in up:
            return sec
    return "UNK_" + sym      # unknown: its own bucket (sector cap not enforced for it)


def main():
    iv = pd.read_csv(PIT, parse_dates=["start", "end"])
    iv["end"] = iv["end"].fillna(pd.Timestamp("2099-01-01"))
    members = {}
    for r in iv.itertuples():
        members.setdefault(r.current_symbol, []).append((r.start, r.end))
    company = dict(zip(iv.current_symbol, iv.company))
    alias = dict(zip(iv.current_symbol, iv.symbol_at_entry))

    data, missing = {}, []
    for sym in members:
        df = None
        for tick in dict.fromkeys([sym, alias.get(sym, sym)]):
            try:
                df = bt.load(f"{tick}.NS")
            except Exception:
                df = None
            if df is not None and len(df) > 300:
                break
        if df is None or len(df) <= 300:
            missing.append(sym)
            continue
        data[sym] = bt.indicators(df)

    # How much index membership (stock-days after START) is missing price data?
    def member_days(sym):
        return sum(max(0, (min(e, pd.Timestamp.today()) - max(s, pd.Timestamp(START))).days)
                   for s, e in members[sym])
    tot = sum(member_days(s) for s in members)
    miss = sum(member_days(s) for s in missing)
    print(f"PIT symbols: {len(members)}; with prices: {len(data)}; missing: {len(missing)} "
          f"= {miss / tot:.1%} of Nifty-100 membership-days since {START}")
    print("missing:", ", ".join(f"{s} ({company[s][:28]})" for s in missing))

    sector = {s: sector_for(s, company[s]) for s in data}
    unk = [s for s, v in sector.items() if v.startswith("UNK_")]
    print(f"sector unknown for {len(unk)}: {unk}")

    def eligible(sym, t):
        return any(s <= t < e for s, e in members[sym])

    idx = bt.load(INDEX)
    regime = idx.Close > idx.Close.rolling(200).mean()
    eq_pit, tr_pit = bt.run(data, regime, start=START, eligible=eligible, sector_of=sector)
    eq_pit6, _ = bt.run(data, regime, cash_yield=0.06, start=START, eligible=eligible, sector_of=sector)

    biased = {s: bt.indicators(bt.load(f"{s}.NS")) for s in SYMBOLS if (bt.CACHE / f"{s}.NS.csv").exists()}
    eq_b, tr_b = bt.run(biased, regime, start=START)

    px = idx.Close.reindex(eq_pit.index).ffill()
    yrs = (px.index - px.index[0]).days / 365.25
    bench = px / px.iloc[0] * bt.CAPITAL * (1 + bt.NIFTY_DIV_YIELD) ** yrs

    rows = []
    for lbl, s, e in [("2016-2021", START, bt.HOLDOUT), ("2022-now (hold-out)", bt.HOLDOUT, None),
                      ("full 2016-now", START, None)]:
        cut = (lambda x: x[s:e]) if e else (lambda x: x[s:])
        rows += [
            {"who": "v1 biased universe (old)", **bt.stats(cut(eq_b), lbl), **bt.trade_stats(tr_b, s, e)},
            {"who": "v1 point-in-time Nifty100", **bt.stats(cut(eq_pit), lbl), **bt.trade_stats(tr_pit, s, e)},
            {"who": "v1 PIT + 6% idle cash", **bt.stats(cut(eq_pit6), lbl)},
            {"who": "Nifty 50 buy&hold (TR approx)", **bt.stats(cut(bench), lbl)},
        ]
    out = pd.DataFrame(rows).astype(object).fillna("")
    pd.set_option("display.width", 220)
    print(out.to_string(index=False))
    t = pd.DataFrame([x.__dict__ for x in tr_pit])
    top = t.sort_values("pnl", ascending=False)
    print("PIT: share of P&L from top 10% trades:", round(top.pnl.head(len(t) // 10).sum() / t.pnl.sum(), 2))
    print("PIT top trades:\n", top.head(5)[["sym", "entry_date", "exit_date", "r"]].to_string(index=False))
    res = Path(__file__).parent / "results"
    out.to_csv(res / "summary_pit.csv", index=False)
    t.to_csv(res / "trades_pit.csv", index=False)
    pd.DataFrame({"pit": eq_pit, "pit_cash6": eq_pit6, "biased": eq_b, "nifty_tr": bench}).to_csv(res / "equity_pit.csv")


if __name__ == "__main__":
    main()
