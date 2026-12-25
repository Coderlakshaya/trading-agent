"""Orchestrator: routes the daily research to market desks and keeps the pipeline of new ideas full.

Agents (all run inside the daily GitHub Actions job, no real money anywhere):
- Orchestrator (this file): decides each day what runs, gives every market desk a share of the day's tests,
  and calls the idea agent when the queues are about to run out.
- Idea agent (backtest/idea_agent.py): proposes, reviews and pre-registers the next queue.
- Reviewer (agent/grammar.py causal_check): rejects any rule that could see future prices.
- Market desks: India, US, World, Macro (commodities, bonds, real estate) and Crypto. Each runs the next queued
  tests of its own markets, so every market is tested every day.
- Timeframe desks: daily, weekly and monthly rules are reported separately.
- Paper agent (agent/paper.py, agent/daily_job.py): trades every PASS on paper and pauses it if it fails live.

    python backtest/swarm.py --status          # what each desk has done and has left
    python backtest/swarm.py --budget 6 --dry-run
"""
import argparse
import csv
import json
import math
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "agent"))
import auto_research as ar  # noqa: E402
import auto_research2 as ar2  # noqa: E402
import idea_agent  # noqa: E402

DESKS = {"india": "India desk", "us": "US desk", "reit": "Macro desk", "intl": "World desk", "commodity": "Macro desk",
         "bond": "Macro desk", "crypto": "Crypto desk"}
TF = {"D": "daily", "W": "weekly", "M": "monthly"}
DAILY = ar.DAILY_Q1 + ar.DAILY_Q2


def queues():
    """Queues written by the idea agent, oldest first."""
    st = idea_agent.state()
    return [(int(k), v) for k, v in sorted(st["queues"].items(), key=lambda x: int(x[0]))]


def left_total() -> int:
    n = 0
    for f in idea_agent.LEGACY_QUEUES:
        n += sum(1 for r in ar2.read_queue(ROOT / "research" / f) if r["status"] == "queued")
    for _, q in queues():
        n += sum(1 for r in ar2.read_queue(ROOT / q["path"]) if r["status"] == "queued")
    return n


def ensure_pipeline(dry_run=False, force=False) -> str | None:
    """Ask the idea agent for a new queue when less than about a week of tests is left."""
    left = left_total()
    if force or math.ceil(left / DAILY) <= 7:
        return idea_agent.register(dry_run=dry_run)
    return None


def pick(budget: int):
    """Round-robin over desks: each desk takes its next queued test in turn until the budget is used."""
    by_desk = {}
    for qn, q in queues():
        rows = ar2.read_queue(ROOT / q["path"])
        for r in sorted((r for r in rows if r["status"] == "queued"), key=lambda r: int(r["order"])):
            by_desk.setdefault(DESKS.get(r["asset_class"], "World desk"), []).append((qn, r))
    out, names = [], sorted(by_desk)
    k = date.today().toordinal() % max(1, len(names))      # a different desk goes first each day
    names = names[k:] + names[:k]
    while len(out) < budget and any(by_desk.values()):
        for d in names:
            if by_desk[d] and len(out) < budget:
                out.append((d,) + by_desk[d].pop(0))
    return out


def run_day(budget: int, dry_run=False) -> str:
    import grammar as g
    import paper
    import signals
    signals.TEMPLATES.update(g.templates())     # rules registered earlier in this same run
    chosen = pick(budget)
    if not chosen:
        return "Desks: no queued tests (the idea agent registers the next queue)."
    qs = dict(queues())
    files = {qn: ar2.read_queue(ROOT / qs[qn]["path"]) for qn in {c[1] for c in chosen}}
    reg = list(csv.DictReader(open(ar.REGISTRY)))
    cols = list(reg[0].keys())
    specs = g.load_specs()
    lines, passes, stats = [], [], {}
    for desk, qn, q in chosen:
        row = next(r for r in files[qn] if r["id"] == q["id"])
        bar = qs[qn]["bar"]
        try:
            res = ar2.run_single(row, bar)
        except Exception as e:
            res = {"skip": f"error: {e}"[:150]}
        tf = TF[specs[row["template"]]["spec"]["tf"]]
        if "skip" in res:
            row["status"], row["note"] = "skipped", res["skip"]
            lines.append(f"{desk}: {row['id']} skipped ({res['skip'][:60]})")
            continue
        row["status"] = "done"
        verdict = "PASS" if res["passed"] else "FAIL"
        s = stats.setdefault(desk, [])
        s.append((res["t"], row, tf, verdict))
        reg.append({"id": row["id"], "round": qs[qn]["round"], "date": str(date.today()),
                    "name": f"{row['template']} on {row['label']}", "market": row["label"], "family": res["family"],
                    "rules": res["rules"], "pass_bar": f"t > {bar:.2f}; xSharpe beats B&H full and 2022+; DD 30% smaller",
                    "key_result": res["key"], "verdict": verdict,
                    "status": "paper trading (auto)" if res["passed"] else "rejected", "lesson": "",
                    "source": qs[qn]["source"]})
        if res["passed"]:
            passes.append((row, res))
        if not dry_run:
            ar.OUTDIR.mkdir(parents=True, exist_ok=True)
            (ar.OUTDIR / f"{row['id']}.txt").write_text(res["text"] + "\n")
    if not dry_run:
        for qn, rows in files.items():
            ar2.write_queue(rows, ROOT / qs[qn]["path"])
        with open(ar.REGISTRY, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(reg)
        for row, res in passes:
            paper.add_auto(row["id"], row["template"], row["symbol"], row["label"], row["asset_class"], res["bt_dd"],
                           alt=signals.ALT.get(row["template"]))
    n = sum(len(v) for v in stats.values())
    out = [f"{'DRY RUN ' if dry_run else ''}Market desks: {n} tests, {len(passes)} passed (bar per queue)."]
    for desk, s in sorted(stats.items()):
        best = max(s, key=lambda x: x[0] if x[0] == x[0] else -99)
        out.append(f"{desk}: {len(s)} tests; best {best[1]['template']} {best[2]} on {best[1]['label']} (t {best[0]:.2f})")
    tfc = {}
    for s in stats.values():
        for t, _, tf, _ in s:
            tfc.setdefault(tf, []).append(t)
    out.append("Timeframes: " + "; ".join(f"{k} {len(v)} tests, best t {max(v):.2f}" for k, v in sorted(tfc.items())))
    out += [f"PASS {r['id']} {r['template']} on {r['label']}: {res['key']} -> paper trading" for r, res in passes]
    return "\n".join(out + lines)


def status_text() -> str:
    """For Telegram /agents: what each desk has done and has left."""
    import grammar as g
    specs = g.load_specs()
    per, desk_of = {}, {}
    for qn, q in queues():
        for r in ar2.read_queue(ROOT / q["path"]):
            d = DESKS.get(r["asset_class"], "World desk")
            desk_of[r["id"]] = d
            v = per.setdefault(d, {"done": 0, "left": 0, "pass": 0})
            v["left" if r["status"] == "queued" else "done"] += 1
    for r in csv.DictReader(open(ar.REGISTRY)):
        if r["id"] in desk_of and r["verdict"] == "PASS":
            per[desk_of[r["id"]]]["pass"] += 1
    st = idea_agent.state()
    left = left_total()
    lines = ["AGENTS", f"Orchestrator: {left} tests queued in all (about {math.ceil(left / DAILY)} days); "
             f"{st['planned_total']} tests planned since the start.",
             f"Idea agent: {len(st['queues'])} queue(s) written; {len(specs)} rules; last proposer: "
             f"{list(st['queues'].values())[-1]['mode'] if st['queues'] else 'none yet'}."]
    lines += [f"{d}: {v['done']} done, {v['left']} left, {v['pass']} passed" for d, v in sorted(per.items())]
    lines.append("Paper agent: every PASS trades on paper automatically; /paper shows them.")
    return "\n".join(lines)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    if a.status:
        print(status_text())
    else:
        print(run_day(a.budget or DAILY, dry_run=a.dry_run))
