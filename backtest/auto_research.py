"""Automated research runner (rules: docs/rounds/auto-research.md).

    python backtest/auto_research.py --init         # create research/auto_queue.csv once (refuses to overwrite)
    python backtest/auto_research.py --batch 15     # run the next 15 queued tests, promote passes, report
    python backtest/auto_research.py --batch 2 --dry-run   # run without saving, promoting, Telegram or push
"""
import argparse
import csv
import math
import random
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
import backtest as bt  # noqa: E402
import signals  # noqa: E402

QUEUE = ROOT / "research" / "auto_queue.csv"
REGISTRY = ROOT / "research" / "registry.csv"
OUTDIR = HERE / "results" / "auto"
HOLDOUT = pd.Timestamp("2022-01-01")
PRIOR_TESTS = 27
DAILY_Q1, DAILY_Q2 = 5, 4          # tests per day from each queue (schedule only; the rules are unchanged)
SEED = 2026

MARKETS = [  # symbol, label, class
    ("SPY", "S&P 500 (SPY)", "us"), ("QQQ", "Nasdaq-100 (QQQ)", "us"), ("IWM", "Russell 2000 (IWM)", "us"), ("DIA", "Dow 30 (DIA)", "us"),
    ("EFA", "Developed ex-US (EFA)", "intl"), ("EEM", "Emerging markets (EEM)", "intl"), ("EWJ", "Japan (EWJ)", "intl"),
    ("EWG", "Germany (EWG)", "intl"), ("EWU", "UK (EWU)", "intl"), ("EWZ", "Brazil (EWZ)", "intl"), ("FXI", "China large caps (FXI)", "intl"),
    ("INDA", "India MSCI (INDA)", "intl"), ("EWY", "South Korea (EWY)", "intl"), ("EWT", "Taiwan (EWT)", "intl"),
    ("EWA", "Australia (EWA)", "intl"), ("EWC", "Canada (EWC)", "intl"), ("EWH", "Hong Kong (EWH)", "intl"), ("EWW", "Mexico (EWW)", "intl"),
    ("^NSEI", "Nifty 50", "india"), ("^NSEBANK", "Nifty Bank", "india"), ("^CNXIT", "Nifty IT", "india"),
    ("^CNXPHARMA", "Nifty Pharma", "india"), ("^CNXAUTO", "Nifty Auto", "india"), ("^CNXFMCG", "Nifty FMCG", "india"),
    ("^CNXMETAL", "Nifty Metal", "india"), ("^CNXENERGY", "Nifty Energy", "india"), ("^CNXREALTY", "Nifty Realty", "india"),
    ("^NSEMDCP50", "Nifty Midcap 50", "india"),
    ("GLD", "Gold (GLD)", "commodity"), ("SLV", "Silver (SLV)", "commodity"), ("USO", "Oil (USO)", "commodity"),
    ("DBA", "Agriculture (DBA)", "commodity"), ("DBC", "Commodities (DBC)", "commodity"),
    ("TLT", "US 20y+ Treasuries (TLT)", "bond"), ("IEF", "US 7-10y Treasuries (IEF)", "bond"),
    ("HYG", "US high yield (HYG)", "bond"), ("LQD", "US corporate bonds (LQD)", "bond"),
    ("VNQ", "US real estate (VNQ)", "reit"), ("BTC-USD", "Bitcoin", "crypto"),
]
DUPLICATES = {("TREND200", "QQQ"): "T1", ("RSI2", "SPY"): "U4", ("RSI2", "^NSEI"): "I1",
              ("TREND50", "BTC-USD"): "C1", ("TREND200", "^NSEI"): "B (round 2)"}
COST = {"us": 0.0005, "intl": 0.0005, "commodity": 0.0005, "bond": 0.0005, "reit": 0.0005, "india": 0.0010, "crypto": 0.0015}
MAX_MOVE = {"crypto": 0.60}
QCOLS = ["id", "order", "template", "symbol", "label", "asset_class", "status", "note", "registered"]


def n_planned():
    return PRIOR_TESTS + sum(1 for r in read_queue() if r["status"] != "duplicate")


def t_bar():
    return NormalDist().inv_cdf(1 - 0.05 / (2 * n_planned()))


# ---------- queue -------------------------------------------------------------------------
def read_queue():
    return list(csv.DictReader(open(QUEUE))) if QUEUE.exists() else []


def write_queue(rows):
    with open(QUEUE, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=QCOLS)
        w.writeheader()
        w.writerows(rows)


def init_queue():
    if QUEUE.exists():
        raise SystemExit("research/auto_queue.csv already exists; the queue is registered once and never regenerated.")
    combos = [(t, s, lbl, cls) for t in signals.TEMPLATES for s, lbl, cls in MARKETS]
    random.Random(SEED).shuffle(combos)
    rows, n = [], 0
    for t, s, lbl, cls in combos:
        dup = DUPLICATES.get((t, s))
        if not dup:
            n += 1
        rows.append({"id": f"A{n:03d}" if not dup else f"dup-{t}-{s}", "order": n if not dup else "", "template": t,
                     "symbol": s, "label": lbl, "asset_class": cls, "status": "duplicate" if dup else "queued",
                     "note": f"already tested as {dup}" if dup else "", "registered": str(date.today())})
    write_queue(rows)
    print(f"registered {n} tests (+{len(rows) - n} duplicates); bar t > {t_bar():.2f}")


# ---------- one test ----------------------------------------------------------------------
def cash_rate(cls, idx):
    per = 365 if cls == "crypto" else 252
    if cls == "india":
        return pd.Series(0.055 / per, index=idx)
    irx = bt.load_full("^IRX").Close
    return (irx / 100 / per).clip(lower=0).reindex(idx).ffill().bfill()


def stats(r, rf, per):
    eq = (1 + r).cumprod()
    cagr = eq.iloc[-1] ** (per / len(r)) - 1
    dd = float((eq / eq.cummax() - 1).min())
    ex = r - rf
    sh = ex.mean() / ex.std() * math.sqrt(per) if ex.std() > 0 else float("nan")
    return {"cagr": cagr, "dd": dd, "sh": sh}


def run_one(q):
    t, sym, cls = q["template"], q["symbol"], q["asset_class"]
    per = 365 if cls == "crypto" else 252
    df = bt.load_full(sym)
    c = df.Close.dropna()
    if (c.index < HOLDOUT).sum() < 2000:
        return {"skip": f"only {(c.index < HOLDOUT).sum()} trading days before 2022 (need 2,000)"}
    big = c.pct_change().abs().max()
    if big > MAX_MOVE.get(cls, 0.40):
        return {"skip": f"suspect data: a {big:.0%} daily move ({c.pct_change().abs().idxmax().date()})"}
    sig = signals.TEMPLATES[t][0](c)
    pos = sig.shift(1)
    r = c.pct_change()
    ok = pos.notna() & r.notna()
    r, pos = r[ok], pos[ok]
    rf = cash_rate(cls, r.index)
    cost = COST[cls]
    strat = pos * r + (1 - pos) * rf - pos.diff().abs().fillna(pos.iloc[0]) * cost
    inn, out = r[pos == 1], r[pos == 0]
    tval = ((inn.mean() - out.mean()) / math.sqrt(inn.var() / len(inn) + out.var() / len(out))
            if len(inn) > 30 and len(out) > 30 else float("nan"))
    H = strat.index >= HOLDOUT
    s_f, b_f = stats(strat, rf, per), stats(r, rf, per)
    s_h, b_h = stats(strat[H], rf[H], per), stats(r[H], rf[H], per)
    bar = t_bar()
    checks = [(f"timing t {tval:.2f} > {bar:.2f}", bool(tval > bar)),
              (f"excess Sharpe {s_f['sh']:.2f} > B&H {b_f['sh']:.2f}", bool(s_f["sh"] > b_f["sh"])),
              (f"hold-out excess Sharpe {s_h['sh']:.2f} > B&H {b_h['sh']:.2f}", bool(s_h["sh"] > b_h["sh"])),
              (f"MaxDD {s_f['dd']:.1%} at least 30% smaller than B&H {b_f['dd']:.1%}", bool(abs(s_f["dd"]) <= 0.7 * abs(b_f["dd"])))]
    passed = all(ok for _, ok in checks)
    lines = [f"{q['id']}: {t} on {q['label']} ({sym}), {r.index[0].date()} -> {r.index[-1].date()}",
             f"rule: {signals.TEMPLATES[t][2]}; cost {cost:.2%}/side; cash {'5.5%/yr' if cls == 'india' else 'T-bills'}",
             f"in market {pos.mean():.0%}; switches/yr {pos.diff().abs().sum() / (len(pos) / per):.1f}",
             f"{'':14s}{'CAGR':>8s}{'MaxDD':>8s}{'xSharpe':>9s}",
             *(f"{n:14s}{s['cagr']:8.1%}{s['dd']:8.1%}{s['sh']:9.2f}" for n, s in
               [("strategy", s_f), ("buy & hold", b_f), ("strat 2022+", s_h), ("B&H 2022+", b_h)]),
             "regime table (CAGR strategy / buy & hold), reported only:"]
    for y0 in range(r.index[0].year // 5 * 5, r.index[-1].year + 1, 5):
        m = (r.index.year >= y0) & (r.index.year < y0 + 5)
        if m.sum() > per // 2:
            a, b = stats(strat[m], rf[m], per), stats(r[m], rf[m], per)
            lines.append(f"  {y0}-{y0 + 4}: {a['cagr']:+.1%} / {b['cagr']:+.1%}")
    lines += [f"{d} -> {'PASS' if ok else 'FAIL'}" for d, ok in checks] + [f"VERDICT: {'PASS' if passed else 'FAIL'}"]
    key = (f"t {tval:.2f}; xSharpe {s_f['sh']:.2f} vs {b_f['sh']:.2f}; hold-out {s_h['sh']:.2f} vs {b_h['sh']:.2f}; "
           f"DD {s_f['dd']:.0%} vs {b_f['dd']:.0%}; CAGR {s_f['cagr']:.1%} vs {b_f['cagr']:.1%}")
    return {"passed": passed, "text": "\n".join(lines), "key": key, "bt_dd": s_f["dd"], "bar": bar, "t": tval}


# ---------- batch -------------------------------------------------------------------------
def run_batch(n, dry_run=False):
    rows = read_queue()
    if not rows:
        raise SystemExit("No queue: run with --init first.")
    todo = sorted((r for r in rows if r["status"] == "queued"), key=lambda r: int(r["order"]))[:n]
    if not todo:
        return "Automated research: the queue is finished. A new queue needs a new pre-registered document.", []
    reg = list(csv.DictReader(open(REGISTRY)))
    cols = list(reg[0].keys())
    done, passes, skipped = [], [], []
    for q in todo:
        try:
            res = run_one(q)
        except Exception as e:
            res = {"skip": f"error: {e}"[:150]}
        if "skip" in res:
            q["status"], q["note"] = "skipped", res["skip"]
            skipped.append(q)
            print(f"{q['id']} SKIPPED: {res['skip']}")
            continue
        print(res["text"].splitlines()[0], "->", "PASS" if res["passed"] else "FAIL")
        q["status"], q["note"] = "done", ("PASS" if res["passed"] else "FAIL")
        tmpl = signals.TEMPLATES[q["template"]]
        reg.append({"id": q["id"], "round": "auto", "date": str(date.today()), "name": f"{q['template']} on {q['label']}",
                    "market": q["label"], "family": tmpl[1], "rules": tmpl[2],
                    "pass_bar": f"timing t > {res['bar']:.2f}; xSharpe > B&H full and 2022+; MaxDD at least 30% smaller",
                    "key_result": res["key"], "verdict": "PASS" if res["passed"] else "FAIL",
                    "status": "paper trading (auto)" if res["passed"] else "rejected", "lesson": "",
                    "source": "docs/rounds/auto-research.md"})
        done.append((q, res))
        if res["passed"]:
            passes.append((q, res))
        if not dry_run:
            OUTDIR.mkdir(parents=True, exist_ok=True)
            (OUTDIR / f"{q['id']}.txt").write_text(res["text"] + "\n")
    left = sum(1 for r in rows if r["status"] == "queued")
    if dry_run:
        return f"DRY RUN: {len(done)} tested, {len(passes)} passed, {len(skipped)} skipped (nothing saved)", passes
    write_queue(rows)
    with open(REGISTRY, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(reg)
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "research" / "log.py")], check=True, capture_output=True)
    if passes:
        import paper
        for q, res in passes:
            paper.add_auto(q["id"], q["template"], q["symbol"], q["label"], q["asset_class"], res["bt_dd"])
    total_auto = sum(1 for r in rows if r["status"] == "done")
    summary = [f"Daily research {date.today()}: queue 1 {len(done)} tests, {len(passes)} passed, {len(skipped)} skipped.",
               f"Bar: timing t > {t_bar():.2f}. Queue: {total_auto} done, {left} left."]
    summary += [f"PASS {q['id']} {q['template']} on {q['label']}: {res['key']} -> added to paper trading" for q, res in passes]
    best = sorted(done, key=lambda x: -(x[1]["t"] if x[1]["t"] == x[1]["t"] else -99))[:3]
    if not passes and best:
        summary.append("Closest this week: " + "; ".join(f"{q['template']} {q['symbol']} ({res['key'].split(';')[0]})" for q, res in best))
    return "\n".join(summary), passes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", action="store_true")
    ap.add_argument("--batch", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--journal-only", action="store_true", help="write and send only the market journal")
    ap.add_argument("--batch2", type=int, default=0, help="queue-2 tests to run (default: the daily number)")
    ap.add_argument("--no-journal", action="store_true", help="skip the market journal (extra manual batches)")
    ap.add_argument("--ideas", action="store_true", help="ask the idea agent for a new queue now")
    a = ap.parse_args()
    if a.journal_only:
        import daily_job
        import market_journal
        import publish
        daily_job.send_all([market_journal.build()])
        print(publish.publish(publish.RESEARCH))
        return
    if a.init:
        init_queue()
        return
    import os
    if os.environ.get("GITHUB_EVENT_NAME") == "schedule":     # backup schedule: skip if today's batch ran
        dates = [r["date"] for r in csv.DictReader(open(REGISTRY)) if r["round"].startswith("auto")]
        if dates and max(dates) == str(date.today()):
            print(f"Today's batch already ran ({max(dates)}); this was a backup schedule. Nothing to do.")
            return
    journal_msg = None
    if not a.dry_run and not a.no_journal:       # daily market journal first (India + US + global, news, IPOs)
        try:
            import market_journal
            journal_msg = market_journal.build()
        except Exception as e:                   # descriptive; never block the research run
            print("market journal failed:", e)
    n1, n2 = a.batch or DAILY_Q1, a.batch2 or DAILY_Q2
    import auto_research2
    import auto_research3
    import auto_research4
    import auto_research_legends
    import swarm
    summary = ""
    try:                                         # idea agent: register the next queue before the tests run out
        msg = swarm.ensure_pipeline(dry_run=a.dry_run, force=a.ideas)
        if msg:
            summary += msg + "\n\n"
    except Exception as e:
        summary += f"Idea agent failed: {e}"[:300] + "\n\n"

    def left(m):
        return sum(1 for r in m.read_queue() if r["status"] == "queued")
    desk_budget = 0
    slot1 = next((m for m in (sys.modules[__name__], auto_research4) if left(m)), None)
    if slot1 is None:
        desk_budget += n1
    else:
        s1, _ = slot1.run_batch(n1, dry_run=a.dry_run)
        summary += s1
    slot2 = next((m for m in (auto_research2, auto_research3, auto_research_legends) if left(m)), None)   # else: the desks
    if slot2 is None:
        desk_budget += n2
    else:
        try:
            s2, _ = slot2.run_batch(n2, dry_run=a.dry_run)
            summary += "\n\n" + s2
        except Exception as e:
            summary += f"\n\n{slot2.__name__} failed: {e}"[:300]
    if desk_budget:                              # queues written by the idea agent, routed to the market desks
        try:
            summary += "\n\n" + swarm.run_day(desk_budget, dry_run=a.dry_run)
        except Exception as e:
            summary += f"\n\nMarket desks failed: {e}"[:300]
    if a.dry_run:
        return
    import daily_job
    import publish
    msgs = ([journal_msg] if journal_msg else []) + [summary]
    try:
        import why_report
        msgs.append(why_report.build())
    except Exception as e:                       # the report is descriptive; never block the research run
        print("why report failed:", e)
    try:
        daily_job.send_all(msgs)
    except Exception as e:
        print("Telegram failed:", e)
    print(publish.publish(publish.RESEARCH))


if __name__ == "__main__":
    main()
