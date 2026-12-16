"""Queue 2 runner (rules: docs/rounds/auto-research-2.md). Called by auto_research.py after queue 1 each Saturday.

    python backtest/auto_research2.py --init              # create research/auto_queue2.csv once
    python backtest/auto_research2.py --batch 2 --dry-run # run without saving anything
"""
import argparse
import csv
import math
import random
import sys
from datetime import date
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "agent"))
import auto_research as ar  # noqa: E402
import backtest as bt  # noqa: E402
import portfolios as pf  # noqa: E402
import signals  # noqa: E402

QUEUE = ROOT / "research" / "auto_queue2.csv"
BAR = 3.78
SEED = 2027
SAFE_CLASSES = {"us", "intl", "commodity", "reit", "crypto"}
SPIKE = 0.25


def read_queue(path=None):
    path = path or QUEUE
    return list(csv.DictReader(open(path))) if path.exists() else []


def write_queue(rows, path=None):
    with open(path or QUEUE, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ar.QCOLS)
        w.writeheader()
        w.writerows(rows)


def init_queue():
    if QUEUE.exists():
        raise SystemExit("research/auto_queue2.csv already exists; it is registered once and never regenerated.")
    combos = [(t, s, lbl, cls) for t in ("VOLFILT", "FASTBACK") for s, lbl, cls in ar.MARKETS]
    combos += [("SAFE200", s, lbl, cls) for s, lbl, cls in ar.MARKETS if cls in SAFE_CLASSES]
    combos += [(k, "-", v["label"], v["cls"]) for k, v in pf.PORTFOLIOS.items()]
    random.Random(SEED).shuffle(combos)
    rows = [{"id": f"B{i:03d}", "order": i, "template": t, "symbol": s, "label": lbl, "asset_class": cls,
             "status": "queued", "note": "", "registered": str(date.today())}
            for i, (t, s, lbl, cls) in enumerate(combos, 1)]
    write_queue(rows)
    print(f"registered {len(rows)} queue-2 tests; bar t > {BAR}")


def check(lines, checks):
    passed = all(ok for _, ok in checks)
    return lines + [f"{d} -> {'PASS' if ok else 'FAIL'}" for d, ok in checks] + [f"VERDICT: {'PASS' if passed else 'FAIL'}"], passed


def table(rows):
    return [f"{'':14s}{'CAGR':>8s}{'MaxDD':>8s}{'xSharpe':>9s}",
            *(f"{n:14s}{s['cagr']:8.1%}{s['dd']:8.1%}{s['sh']:9.2f}" for n, s in rows)]


def run_single(q, BAR=BAR):
    t, sym, cls = q["template"], q["symbol"], q["asset_class"]
    per = 365 if cls == "crypto" else 252
    c = bt.load_full(sym).Close.dropna()
    if (c.index < ar.HOLDOUT).sum() < 2000:
        return {"skip": f"only {(c.index < ar.HOLDOUT).sum()} trading days before 2022 (need 2,000)"}
    big = c.pct_change().abs().max()
    if big > ar.MAX_MOVE.get(cls, 0.40):
        return {"skip": f"suspect data: a {big:.0%} daily move ({c.pct_change().abs().idxmax().date()})"}
    pos = signals.TEMPLATES[t][0](c).shift(1)
    r = c.pct_change()
    ok = pos.notna() & r.notna()
    alt_sym = signals.ALT.get(t)
    if alt_sym:
        alt = bt.load_full(alt_sym).Close.pct_change().reindex(r.index)
        ok &= alt.notna()
    r, pos = r[ok], pos[ok]
    rf = ar.cash_rate(cls, r.index)
    out_r = alt[ok] if alt_sym else rf
    cost = ar.COST[cls] * (2 if alt_sym else 1)
    strat = pos * r + (1 - pos) * out_r - pos.diff().abs().fillna(pos.iloc[0]) * cost
    d = r - out_r if alt_sym else r
    inn, out = d[pos == 1], d[pos == 0]
    tval = ((inn.mean() - out.mean()) / math.sqrt(inn.var() / len(inn) + out.var() / len(out))
            if len(inn) > 30 and len(out) > 30 else float("nan"))
    H = strat.index >= ar.HOLDOUT
    s_f, b_f = ar.stats(strat, rf, per), ar.stats(r, rf, per)
    s_h, b_h = ar.stats(strat[H], rf[H], per), ar.stats(r[H], rf[H], per)
    lines = [f"{q['id']}: {t} on {q['label']} ({sym}), {r.index[0].date()} -> {r.index[-1].date()}",
             f"rule: {signals.TEMPLATES[t][2]}; cost {cost:.2%}/switch",
             f"in market {pos.mean():.0%}; switches/yr {pos.diff().abs().sum() / (len(pos) / per):.1f}",
             *table([("strategy", s_f), ("buy & hold", b_f), ("strat 2022+", s_h), ("B&H 2022+", b_h)])]
    lines, passed = check(lines, [
        (f"timing t {tval:.2f} > {BAR:.2f}", bool(tval > BAR)),
        (f"excess Sharpe {s_f['sh']:.2f} > B&H {b_f['sh']:.2f}", bool(s_f["sh"] > b_f["sh"])),
        (f"hold-out excess Sharpe {s_h['sh']:.2f} > B&H {b_h['sh']:.2f}", bool(s_h["sh"] > b_h["sh"])),
        (f"MaxDD {s_f['dd']:.1%} at least 30% smaller than B&H {b_f['dd']:.1%}", bool(abs(s_f["dd"]) <= 0.7 * abs(b_f["dd"])))])
    key = (f"t {tval:.2f}; xSharpe {s_f['sh']:.2f} vs {b_f['sh']:.2f}; hold-out {s_h['sh']:.2f} vs {b_h['sh']:.2f}; "
           f"DD {s_f['dd']:.0%} vs {b_f['dd']:.0%}; CAGR {s_f['cagr']:.1%} vs {b_f['cagr']:.1%}")
    return {"passed": passed, "text": "\n".join(lines), "key": key, "bt_dd": s_f["dd"], "t": tval,
            "family": signals.TEMPLATES[t][1], "rules": signals.TEMPLATES[t][2]}


def clean(c):
    c = c.dropna()
    med = c.rolling(5, center=True, min_periods=1).median()
    return c.where((c / med - 1).abs() <= SPIKE).ffill()


def loader(sym):
    try:
        c = bt.load_full(sym).Close
        return clean(c) if len(c.dropna()) else None
    except Exception:
        return None


def run_portfolio(q, BAR=BAR):
    name, cls = q["template"], q["asset_class"]
    p = pf.PORTFOLIOS[name]
    closes = pf.load_closes(name, loader)
    missing = len(pf.universe(name)) - closes.shape[1]
    s, b, holds = pf.simulate(name, closes, ar.COST[cls])
    if (s.index < ar.HOLDOUT).sum() < 1000:
        return {"skip": f"only {(s.index < ar.HOLDOUT).sum()} trading days before 2022 (need 1,000)"}
    rf = ar.cash_rate(cls, s.index)
    ms, mb = (1 + s).resample("ME").prod() - 1, (1 + b).resample("ME").prod() - 1
    diff = ms - mb
    tval = diff.mean() / diff.std() * math.sqrt(len(diff))
    H = s.index >= ar.HOLDOUT
    s_f, b_f = ar.stats(s, rf, 252), ar.stats(b, rf, 252)
    s_h, b_h = ar.stats(s[H], rf[H], 252), ar.stats(b[H], rf[H], 252)
    last = max(holds)
    lines = [f"{q['id']}: {p['label']}, {s.index[0].date()} -> {s.index[-1].date()}",
             f"rule: {p['desc']}; benchmark: equal weight of all eligible members; cost {ar.COST[cls]:.2%}/side on turnover",
             f"universe symbols without prices: {missing}; latest holdings ({last.date()}): {', '.join(holds[last])}",
             *table([("strategy", s_f), ("benchmark", b_f), ("strat 2022+", s_h), ("bench 2022+", b_h)])]
    lines, passed = check(lines, [
        (f"monthly excess-return t {tval:.2f} > {BAR:.2f}", bool(tval > BAR)),
        (f"excess Sharpe {s_f['sh']:.2f} > benchmark {b_f['sh']:.2f}", bool(s_f["sh"] > b_f["sh"])),
        (f"hold-out excess Sharpe {s_h['sh']:.2f} > benchmark {b_h['sh']:.2f}", bool(s_h["sh"] > b_h["sh"])),
        (f"MaxDD {s_f['dd']:.1%} no more than 10% deeper than benchmark {b_f['dd']:.1%}", bool(abs(s_f["dd"]) <= 1.1 * abs(b_f["dd"])))])
    key = (f"t {tval:.2f}; xSharpe {s_f['sh']:.2f} vs {b_f['sh']:.2f}; hold-out {s_h['sh']:.2f} vs {b_h['sh']:.2f}; "
           f"DD {s_f['dd']:.0%} vs {b_f['dd']:.0%}; CAGR {s_f['cagr']:.1%} vs {b_f['cagr']:.1%}")
    return {"passed": passed, "text": "\n".join(lines), "key": key, "bt_dd": s_f["dd"], "t": tval,
            "family": p["family"], "rules": p["desc"]}


def run_batch(n, dry_run=False, queue=None, bar=BAR, rnd="auto2", source="docs/rounds/auto-research-2.md",
              title="Queue 2 (new ideas)", runner=None):
    """Run the next n tests of a queue. Queue 3 calls this with its own file, bar, round and runner."""
    queue = queue or QUEUE
    rows = read_queue(queue)
    todo = sorted((r for r in rows if r["status"] == "queued"), key=lambda r: int(r["order"]))[:n]
    if not todo:
        return f"{title.split(' (')[0]} is finished. A new queue needs a new pre-registered document.", []
    reg = list(csv.DictReader(open(ar.REGISTRY)))
    cols = list(reg[0].keys())
    done, passes, skipped = [], [], []
    for q in todo:
        try:
            res = (runner(q) if runner else
                   run_portfolio(q, bar) if q["template"] in pf.PORTFOLIOS else run_single(q, bar))
        except Exception as e:
            res = {"skip": f"error: {e}"[:150]}
        if "skip" in res:
            q["status"], q["note"] = "skipped", res["skip"]
            skipped.append(q)
            print(f"{q['id']} SKIPPED: {res['skip']}")
            continue
        print(res["text"].splitlines()[0], "->", "PASS" if res["passed"] else "FAIL")
        q["status"], q["note"] = "done", ("PASS" if res["passed"] else "FAIL")
        name = q["label"] if q["template"] in pf.PORTFOLIOS else f"{q['template']} on {q['label']}"
        reg.append({"id": q["id"], "round": rnd, "date": str(date.today()), "name": name, "market": q["label"],
                    "family": res["family"], "rules": res["rules"],
                    "pass_bar": res.get("bar_text", f"t > {bar:.2f}; xSharpe beats benchmark full and 2022+; drawdown criterion"),
                    "key_result": res["key"], "verdict": "PASS" if res["passed"] else "FAIL",
                    "status": "paper trading (auto)" if res["passed"] else "rejected", "lesson": "",
                    "source": source})
        done.append((q, res))
        if res["passed"]:
            passes.append((q, res))
        if not dry_run:
            ar.OUTDIR.mkdir(parents=True, exist_ok=True)
            (ar.OUTDIR / f"{q['id']}.txt").write_text(res["text"] + "\n")
    left = sum(1 for r in rows if r["status"] == "queued")
    if dry_run:
        return f"DRY RUN {title}: {len(done)} tested, {len(passes)} passed, {len(skipped)} skipped (nothing saved)", passes
    write_queue(rows, queue)
    with open(ar.REGISTRY, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(reg)
    if passes:
        import paper
        for q, res in passes:
            kind = "portfolio" if q["template"] in pf.PORTFOLIOS else "single"
            paper.add_auto(q["id"], q["template"], q["symbol"], q["label"], q["asset_class"], res["bt_dd"],
                           alt=signals.ALT.get(q["template"]), kind=kind)
    summary = [f"{title}: {len(done)} tests, {len(passes)} passed, {len(skipped)} skipped. "
               f"Bar t > {bar:.2f}. {sum(1 for r in rows if r['status'] == 'done')} done, {left} left."]
    summary += [f"PASS {q['id']} {q['template']} {q['label']}: {res['key']} -> added to paper trading" for q, res in passes]
    best = sorted(done, key=lambda x: -(x[1]["t"] if x[1]["t"] == x[1]["t"] else -99))[:3]
    if not passes and best:
        summary.append("Closest: " + "; ".join(
            f"{q['template']}{'' if q['symbol'] == '-' else ' ' + q['symbol']} (t {res['t']:.2f})" for q, res in best))
    return "\n".join(summary), passes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", action="store_true")
    ap.add_argument("--batch", type=int, default=12)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.init:
        init_queue()
        return
    print(run_batch(a.batch, dry_run=a.dry_run)[0])


if __name__ == "__main__":
    main()
