"""India event research (rules: docs/rounds/india-events.md). Runs each test ONCE and records it.

    python backtest/india_events.py           # run all six, write results and registry rows (refuses a rerun)
    python backtest/india_events.py --smoke   # check the code paths on real data, printing no results
"""
import csv
import math
import sys
from datetime import date
from pathlib import Path
from statistics import NormalDist

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "agent"))
import auto_research as ar  # noqa: E402
import auto_research2 as ar2  # noqa: E402
import backtest as bt  # noqa: E402

SOURCE = "docs/rounds/india-events.md"
PRIOR = 555
TESTS = ["EV1", "EV2", "EV3", "EV4", "EV5", "EV6"]
BAR = round(NormalDist().inv_cdf(1 - 0.05 / (2 * (PRIOR + len(TESTS)))), 2)
OUT = HERE / "results" / "events"
PIT = ROOT / "backtest" / "pit" / "broad_intervals_NIFTY100.csv"
COST = 0.002


def events():
    d = pd.read_csv(PIT, parse_dates=["start", "end"])
    inc = d[~d.start_is_index_start][["current_symbol", "symbol_at_entry", "start"]].rename(columns={"start": "when"})
    exc = d[d.end.notna()][["current_symbol", "symbol_at_entry", "end"]].rename(columns={"end": "when"})
    return inc, exc


def stock(cur, entry):
    for t in dict.fromkeys([cur, entry]):
        c = ar2.loader(f"{t}.NS")
        if c is not None and len(c) > 100:
            return c
    return None


def abnormal(ev, nifty, lo, hi):
    """Per event: stock minus Nifty return over trading days [lo, hi] around the event day (day 0)."""
    rows, missing = [], 0
    for e in ev.itertuples():
        c = stock(e.current_symbol, e.symbol_at_entry)
        if c is None:
            missing += 1
            continue
        idx = nifty.index
        i0 = idx.searchsorted(e.when)
        a, b = i0 + lo - 1, i0 + hi          # price at the close before day lo, and at the close of day hi
        if a < 0 or b >= len(idx):
            continue
        d0, d1 = idx[a], idx[b]
        s = c.reindex(idx).ffill()
        if pd.isna(s.loc[d0]) or pd.isna(s.loc[d1]):
            continue
        rows.append((idx[i0], s.loc[d1] / s.loc[d0] - (nifty.loc[d1] / nifty.loc[d0])))
    df = pd.DataFrame(rows, columns=["date", "ab"])
    return df, missing


def clustered_t(df):
    g = df.groupby("date").ab.mean()
    return g.mean(), g.std() / math.sqrt(len(g)) if len(g) > 1 else np.nan, len(g), g


def event_test(tid, name, ev, nifty, lo, hi):
    df, missing = abnormal(ev, nifty, lo, hi)
    m, se, n, g = clustered_t(df)
    t = m / se
    h = g[g.index >= ar.HOLDOUT]
    checks = [(f"|t| {abs(t):.2f} > {BAR:.2f}", bool(abs(t) > BAR)),
              (f"2022+ mean {h.mean():+.2%} has the same sign as the full mean {m:+.2%} ({len(h)} dates)",
               bool(len(h) and np.sign(h.mean()) == np.sign(m))),
              (f"|mean| {abs(m):.2%} > round-trip cost {COST:.2%}", bool(abs(m) > COST))]
    lines = [f"{tid}: {name}", f"window: trading days {lo} to {hi} around the effective date; abnormal = stock - Nifty 50",
             f"events with prices: {len(df)}; without prices: {missing}; index-change dates: {n}",
             f"mean abnormal return per date {m:+.2%}; median per event {df.ab.median():+.2%}; "
             f"share of events positive {(df.ab > 0).mean():.0%}"]
    return lines, checks, f"mean {m:+.2%} over {n} dates ({len(df)} events), t {t:.2f}; 2022+ {h.mean():+.2%}", t


def tom_test(nifty):
    r = nifty.pct_change().dropna()
    r = r[r.index >= "2008-01-01"]
    s = pd.Series(r.index, index=r.index)
    ym = [r.index.year, r.index.month]
    pos_from_start = s.groupby(ym).cumcount()
    pos_from_end = s.groupby(ym).cumcount(ascending=False)
    tom = (pos_from_start < 3) | (pos_from_end == 0)
    a, b = r[tom], r[~tom]
    t = (a.mean() - b.mean()) / math.sqrt(a.var() / len(a) + b.var() / len(b))
    H = r.index >= ar.HOLDOUT
    dh = r[tom & H].mean() - r[~tom & H].mean()
    d = a.mean() - b.mean()
    checks = [(f"|t| {abs(t):.2f} > {BAR:.2f}", bool(abs(t) > BAR)),
              (f"2022+ difference {dh:+.3%} has the same sign as the full {d:+.3%}", bool(np.sign(dh) == np.sign(d))),
              (f"|per-day difference| {abs(d):.3%} > round-trip cost {COST:.2%}", bool(abs(d) > COST))]
    lines = ["EV5: Turn of the month on the Nifty 50 (last day + first 3 days of each month)",
             f"{r.index[0].date()} -> {r.index[-1].date()}; turn-of-month days {len(a)}, other days {len(b)}",
             f"mean daily return: turn of month {a.mean():+.3%}, other days {b.mean():+.3%}; "
             f"annualised if held only on those days: {(1 + a).prod() ** (252 / len(r)) - 1:+.1%} vs "
             f"{(1 + b).prod() ** (252 / len(r)) - 1:+.1%}"]
    return lines, checks, f"TOM {a.mean():+.3%}/day vs {b.mean():+.3%}, t {t:.2f}; 2022+ diff {dh:+.3%}", t


def run(smoke=False):
    reg = list(csv.DictReader(open(ar.REGISTRY)))
    if not smoke and any(r["round"] == "event" for r in reg):
        raise SystemExit("The India event tests have already run once; they are never rerun.")
    nifty = ar2.loader("^NSEI")
    inc, exc = events()
    results = []
    for tid, name, ev, lo, hi in [("EV1", "Nifty 100 inclusion, 20 days before the effective date", inc, -20, -1),
                                  ("EV2", "Nifty 100 inclusion, 60 days after the effective date", inc, 0, 60),
                                  ("EV3", "Nifty 100 exclusion, 20 days before the effective date", exc, -20, -1),
                                  ("EV4", "Nifty 100 exclusion, 60 days after the effective date", exc, 0, 60)]:
        results.append((tid, name, "event study") + event_test(tid, name, ev, nifty, lo, hi))
    results.append(("EV5", "Turn of the month, Nifty 50", "calendar") + tom_test(nifty))
    q = {"id": "EV6", "template": "HIGH52_N100", "symbol": "-", "label": "52-week-high 20 of the Nifty 100",
         "asset_class": "india"}
    res = ar2.run_portfolio(q, BAR)
    results.append(("EV6", q["label"], "momentum (52-week high)", res["text"].splitlines(), [], res["key"], res["t"],
                    res["passed"]))
    if smoke:
        for r in results:
            print(r[0], "OK")
        return
    OUT.mkdir(parents=True, exist_ok=True)
    cols = list(reg[0].keys())
    summary = []
    for r in results:
        tid, name, family, lines, checks, key, t = r[:7]
        if checks:
            passed = all(ok for _, ok in checks)
            text = lines + [f"{d} -> {'PASS' if ok else 'FAIL'}" for d, ok in checks] + \
                [f"VERDICT: {'PASS' if passed else 'FAIL'}"]
        else:
            passed, text = r[7], lines
        (OUT / f"{tid}.txt").write_text("\n".join(text) + "\n")
        reg.append({"id": tid, "round": "event", "date": str(date.today()), "name": name, "market": "India (Nifty 100 / Nifty 50)",
                    "family": family, "rules": SOURCE, "pass_bar": f"|t| > {BAR:.2f}; 2022+ same sign; beats cost",
                    "key_result": key, "verdict": "PASS" if passed else "FAIL",
                    "status": "candidate (needs its own trading rule)" if passed else "rejected", "lesson": "",
                    "source": SOURCE})
        summary.append(f"{tid} {'PASS' if passed else 'FAIL'}: {name}: {key}")
    with open(ar.REGISTRY, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(reg)
    print("\n".join(summary))


if __name__ == "__main__":
    run(smoke="--smoke" in sys.argv)
