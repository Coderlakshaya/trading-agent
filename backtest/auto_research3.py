"""Queue 3 runner (rules: docs/rounds/auto-research-3.md). Called by auto_research.py once queue 2 is finished.

    python backtest/auto_research3.py --init              # create research/auto_queue3.csv once
    python backtest/auto_research3.py --batch 2 --dry-run # run without saving anything
"""
import argparse
import math
import random
import sys
from datetime import date
from pathlib import Path
from statistics import NormalDist

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "agent"))
import auto_research as ar  # noqa: E402
import auto_research2 as ar2  # noqa: E402
import portfolios as pf  # noqa: E402

QUEUE = ROOT / "research" / "auto_queue3.csv"
SEED = 2028
PRIOR = 323                       # tests planned before queue 3 (27 manual + 190 queue 1 + 106 queue 2)
SOURCE = "docs/rounds/auto-research-3.md"

MARKETS3 = [  # symbol, label, class: markets never tested before
    ("EWQ", "France (EWQ)", "intl"), ("EWI", "Italy (EWI)", "intl"), ("EWP", "Spain (EWP)", "intl"),
    ("EWL", "Switzerland (EWL)", "intl"), ("EWN", "Netherlands (EWN)", "intl"), ("EWD", "Sweden (EWD)", "intl"),
    ("EWK", "Belgium (EWK)", "intl"), ("VGK", "Europe (VGK)", "intl"),
    ("EWS", "Singapore (EWS)", "intl"), ("EWM", "Malaysia (EWM)", "intl"), ("EZA", "South Africa (EZA)", "intl"),
    ("THD", "Thailand (THD)", "intl"), ("ECH", "Chile (ECH)", "intl"), ("TUR", "Turkey (TUR)", "intl"),
    ("EIDO", "Indonesia (EIDO)", "intl"), ("EPOL", "Poland (EPOL)", "intl"),
    ("^CNXPSUBANK", "Nifty PSU Bank", "india"), ("^CNXINFRA", "Nifty Infrastructure", "india"),
    ("^CNXPSE", "Nifty PSE", "india"), ("^CNXCONSUM", "Nifty Consumption", "india"), ("^CNXMNC", "Nifty MNC", "india"),
    ("NIFTY_FIN_SERVICE.NS", "Nifty Financial Services", "india"), ("^NSMIDCP", "Nifty Next 50", "india"),
    ("^CRSLDX", "Nifty 500", "india"),
    ("XLK", "US Tech (XLK)", "us"), ("XLF", "US Financials (XLF)", "us"), ("XLE", "US Energy (XLE)", "us"),
    ("XLV", "US Health care (XLV)", "us"), ("XLY", "US Consumer discretionary (XLY)", "us"),
    ("XLP", "US Consumer staples (XLP)", "us"), ("XLI", "US Industrials (XLI)", "us"),
    ("XLB", "US Materials (XLB)", "us"), ("XLU", "US Utilities (XLU)", "us"),
]
LOWRISK = ["RISKPAR_GLOBAL", "RISKPAR_INDIA_SECTOR", "LOWVOL_INDIA_SECTOR", "LOWVOL_US_SECTOR"]


def combos():
    c = [(t, s, lbl, cls) for t in ("RSI2", "TREND50") for s, lbl, cls in MARKETS3]
    india = [m for m in ar.MARKETS if m[2] == "india"] + [m for m in MARKETS3 if m[2] == "india"]
    c += [("TREND100", s, lbl, cls) for s, lbl, cls in india]
    c += [(k, "-", pf.PORTFOLIOS[k]["label"], pf.PORTFOLIOS[k]["cls"]) for k in LOWRISK]
    return c


N_TESTS = len(combos())
BAR = round(NormalDist().inv_cdf(1 - 0.05 / (2 * (PRIOR + N_TESTS))), 2)


def init_queue():
    if QUEUE.exists():
        raise SystemExit("research/auto_queue3.csv already exists; it is registered once and never regenerated.")
    c = combos()
    random.Random(SEED).shuffle(c)
    rows = [{"id": f"Q{i:03d}", "order": i, "template": t, "symbol": s, "label": lbl, "asset_class": cls,
             "status": "queued", "note": "", "registered": str(date.today())}
            for i, (t, s, lbl, cls) in enumerate(c, 1)]
    ar2.write_queue(rows, QUEUE)
    print(f"registered {len(rows)} queue-3 tests; bar {BAR}")


def sharpe_z(a, b):
    """Jobson-Korkie test with Memmel's correction: is Sharpe(a) > Sharpe(b)? a, b: monthly excess returns."""
    T = len(a)
    s1, s2 = a.mean() / a.std(), b.mean() / b.std()
    rho = a.corr(b)
    v = (2 * (1 - rho) + 0.5 * (s1 ** 2 + s2 ** 2 - 2 * s1 * s2 * rho ** 2)) / T
    return (s1 - s2) / math.sqrt(v)


def run_lowrisk(q, BAR=BAR):
    """Low-risk portfolios: judged on risk-adjusted return and drawdown, not on extra return."""
    name, cls = q["template"], q["asset_class"]
    p = pf.PORTFOLIOS[name]
    closes = pf.load_closes(name, ar2.loader)
    missing = len(pf.universe(name)) - closes.shape[1]
    s, b, holds = pf.simulate(name, closes, ar.COST[cls])
    if (s.index < ar.HOLDOUT).sum() < 1000:
        return {"skip": f"only {(s.index < ar.HOLDOUT).sum()} trading days before 2022 (need 1,000)"}
    rf = ar.cash_rate(cls, s.index)
    m = lambda x: (1 + x).resample("ME").prod() - 1   # noqa: E731
    z = sharpe_z(m(s) - m(rf), m(b) - m(rf))
    H = s.index >= ar.HOLDOUT
    s_f, b_f = ar.stats(s, rf, 252), ar.stats(b, rf, 252)
    s_h, b_h = ar.stats(s[H], rf[H], 252), ar.stats(b[H], rf[H], 252)
    last = max(holds)
    lines = [f"{q['id']}: {p['label']}, {s.index[0].date()} -> {s.index[-1].date()}",
             f"rule: {p['desc']}; benchmark: {', '.join(p['bench']) if 'bench' in p else 'equal weight of all eligible members'}; cost {ar.COST[cls]:.2%}/side on turnover",
             f"universe symbols without prices: {missing}; latest holdings ({last.date()}): {', '.join(holds[last])}",
             *ar2.table([("strategy", s_f), ("benchmark", b_f), ("strat 2022+", s_h), ("bench 2022+", b_h)])]
    lines, passed = ar2.check(lines, [
        (f"Sharpe-difference z {z:.2f} > {BAR:.2f}", bool(z > BAR)),
        (f"hold-out excess Sharpe {s_h['sh']:.2f} > benchmark {b_h['sh']:.2f}", bool(s_h["sh"] > b_h["sh"])),
        (f"MaxDD {s_f['dd']:.1%} at least 20% smaller than benchmark {b_f['dd']:.1%}", bool(abs(s_f["dd"]) <= 0.8 * abs(b_f["dd"]))),
        (f"CAGR {s_f['cagr']:.1%} no more than 2 points below benchmark {b_f['cagr']:.1%}", bool(s_f["cagr"] >= b_f["cagr"] - 0.02))])
    key = (f"z {z:.2f}; xSharpe {s_f['sh']:.2f} vs {b_f['sh']:.2f}; hold-out {s_h['sh']:.2f} vs {b_h['sh']:.2f}; "
           f"DD {s_f['dd']:.0%} vs {b_f['dd']:.0%}; CAGR {s_f['cagr']:.1%} vs {b_f['cagr']:.1%}")
    return {"passed": passed, "text": "\n".join(lines), "key": key, "bt_dd": s_f["dd"], "t": z,
            "family": p["family"], "rules": p["desc"],
            "bar_text": f"Sharpe z > {BAR:.2f}; 2022+ Sharpe beats benchmark; DD 20% smaller; CAGR within 2 points"}


def runner(q):
    if q["template"] in LOWRISK:
        return run_lowrisk(q)
    if q["template"] in pf.PORTFOLIOS:
        return ar2.run_portfolio(q, BAR)
    return ar2.run_single(q, BAR)


def read_queue():
    return ar2.read_queue(QUEUE)


def run_batch(n, dry_run=False):
    return ar2.run_batch(n, dry_run, queue=QUEUE, bar=BAR, rnd="auto3", source=SOURCE,
                         title="Queue 3 (ideas from queues 1-2)", runner=runner)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", action="store_true")
    ap.add_argument("--batch", type=int, default=4)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.init:
        init_queue()
        return
    print(run_batch(a.batch, dry_run=a.dry_run)[0])


if __name__ == "__main__":
    main()
