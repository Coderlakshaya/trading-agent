"""Idea agent: writes the next pre-registered test queue by itself, so the daily research never runs out.

It reads what every earlier test found (research/registry.csv), proposes new rules built ONLY from the blocks in
agent/grammar.py, and registers them BEFORE any of them is run on real data:

1. propose   Claude (if ANTHROPIC_API_KEY is set) reads the lessons and proposes up to 60 tests with reasons.
             Without a key, a systematic explorer proposes them: untested blocks, timeframes and markets first.
2. review    every spec is validated and must pass the look-ahead check on synthetic prices; duplicates of
             anything tested before are dropped. Real market data is never touched at this stage.
3. register  the specs, the queue and a rules document are written and committed to git (and pushed) first.
             The Bonferroni bar is set from the total number of tests ever planned, this queue included.

    python backtest/idea_agent.py --dry-run    # show what it would register, write nothing
    python backtest/idea_agent.py              # register the next queue and commit it
    python backtest/idea_agent.py --lessons    # what earlier tests found (read this before writing a proposal)
    python backtest/idea_agent.py --proposal ideas.json   # register ideas written by hand or in a Claude session

A proposal is {"mode": "who wrote it", "rationale": "...", "tests": [{"spec": {...}, "markets": [...], "why": "..."}]}.
It goes through the same review and registration, and needs no API key.
"""
import argparse
import csv
import json
import os
import random
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from statistics import NormalDist

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "agent"))
import auto_research as ar  # noqa: E402
import auto_research3 as ar3  # noqa: E402
import grammar as g  # noqa: E402

STATE = ROOT / "research" / "swarm_state.json"
MAX_TESTS = 60
MODEL = os.environ.get("IDEA_MODEL", "claude-opus-5-5")
MARKETS = {s: (lbl, cls) for s, lbl, cls in ar.MARKETS + ar3.MARKETS3}
LEGACY_QUEUES = ["auto_queue.csv", "auto_queue2.csv", "auto_queue3.csv", "auto_queue4.csv"]
# earlier hand-written templates that the grammar can express exactly or nearly: never re-test these
EQUIV = {"TREND200": {"entry": "trend", "n": 200}, "TREND50": {"entry": "trend", "n": 50},
         "TREND100": {"entry": "trend", "n": 100}, "GOLDEN": {"entry": "cross", "f": 50, "s": 200},
         "TSMOM": {"entry": "momentum", "n": 252}, "SAFE200": {"entry": "trend", "n": 200},
         "RSI2": {"entry": "dip", "k": 2, "lo": 10, "x": 5, "filter": "above200"},
         "VOLFILT": {"entry": "trend", "n": 200, "filter": "lowvol"}}


def state() -> dict:
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {"planned_total": 561, "queues": {}}     # 555 in queues 1-4 and manual rounds + 6 India event tests


def tested() -> set:
    """(grammar key, symbol) pairs already tested or queued."""
    specs = g.load_specs()
    seen = set()
    files = LEGACY_QUEUES + [Path(q["path"]).name for q in state()["queues"].values()]
    for f in files:
        p = ROOT / "research" / f
        if not p.exists():
            continue
        for r in csv.DictReader(open(p)):
            t = r["template"]
            sp = specs.get(t, {}).get("spec") or (dict({"filter": "none", "tf": "D"}, **EQUIV[t]) if t in EQUIV else None)
            if sp:
                seen.add((g.key(sp), r["symbol"]))
    return seen


def lessons() -> str:
    """Compact summary of what earlier tests found, by family and market class (for the proposer)."""
    rows = list(csv.DictReader(open(ar.REGISTRY)))
    agg = {}
    for r in rows:
        m = re.search(r"\bt (-?[0-9.]+)", r.get("key_result", ""))
        if not m:
            continue
        cls = next((c for s, (l, c) in MARKETS.items() if l == r["market"]), "other")
        k = (r["family"][:40], cls)
        a = agg.setdefault(k, [])
        a.append(float(m.group(1)))
    lines = ["family | market class | tests | median t | best t"]
    for (fam, cls), ts in sorted(agg.items(), key=lambda x: -max(x[1])):
        ts.sort()
        lines.append(f"{fam} | {cls} | {len(ts)} | {ts[len(ts) // 2]:.2f} | {ts[-1]:.2f}")
    passes = [f"{r['id']} {r['name']} ({r['key_result'][:60]})" for r in rows if r["verdict"] == "PASS"]
    return "\n".join(lines[:60]) + "\n\nPasses so far:\n" + "\n".join(passes) + (
        "\n\nBefore proposing, read section 6 of knowledge/13_legends_with_evidence.md: prefer slow rules with low turnover.")


# ---------- proposers ---------------------------------------------------------------------------------------------
GRID = (
    [{"entry": "trend", "n": n, "tf": "W"} for n in (10, 20, 30)] + [{"entry": "trend", "n": n, "tf": "M"} for n in (6, 12)]
    + [{"entry": "trend", "n": n, "tf": "D"} for n in (20, 150)]
    + [{"entry": "cross", "f": f, "s": s, "tf": t} for f, s, t in ((20, 100, "D"), (5, 20, "W"), (10, 40, "W"), (3, 10, "M"))]
    + [{"entry": "momentum", "n": n, "tf": t} for n, t in ((63, "D"), (126, "D"), (13, "W"), (26, "W"), (52, "W"),
                                                           (3, "M"), (6, "M"), (12, "M"))]
    + [{"entry": "breakout", "n": n, "m": m, "tf": t} for n, m, t in ((55, 20, "D"), (20, 10, "D"), (26, 13, "W"),
                                                                     (52, 26, "W"), (12, 6, "M"))]
    + [{"entry": "dip", "k": k, "lo": lo, "x": x, "tf": t, "filter": "above200"}
       for k, lo, x, t in ((2, 5, 5, "D"), (3, 15, 5, "D"), (2, 10, 3, "W"))]
    + [{"entry": "zscore", "n": n, "z": z, "tf": t, "filter": "above200"} for n, z, t in ((20, 2.0, "D"), (10, 1.5, "W"))]
    + [{"entry": "trend", "n": 20, "tf": "W", "filter": "lowvol"}, {"entry": "momentum", "n": 12, "tf": "M", "filter": "above200"}]
)


def systematic(qn: int, seen: set):
    """Explore what was never tried: new timeframes first, then blocks, spread over every market class."""
    rng = random.Random(9000 + qn)
    pool = [dict({"filter": "none"}, **s) for s in GRID]
    done_keys = {k for k, _ in seen}
    fresh = [s for s in pool if g.key(s) not in done_keys]
    if len(fresh) < 6:                                   # every rule tried somewhere: take them to untested markets
        fresh += [s for s in pool if g.key(s) in done_keys and any((g.key(s), m) not in seen for m in MARKETS)]
    rng.shuffle(fresh)
    by_tf = {tf: [s for s in fresh if s["tf"] == tf] for tf in ("W", "M", "D")}
    picks = []
    while len(picks) < 6 and any(by_tf.values()):
        for tf in ("W", "M", "D"):
            if by_tf[tf] and len(picks) < 6:
                picks.append(by_tf[tf].pop())
    classes = sorted({c for _, c in MARKETS.values()})
    tests = []
    for s in picks:
        k = g.key(s)
        cand = [m for m in MARKETS if (k, m) not in seen]
        rng.shuffle(cand)
        chosen = []
        for cls in classes:                              # at least one market from every class (every desk)
            chosen += [m for m in cand if MARKETS[m][1] == cls][:1]
        chosen += [m for m in cand if m not in chosen][:10 - len(chosen)]
        tests.append({"spec": s, "markets": chosen[:10], "why": "never tested: systematic exploration"})
    return {"mode": "systematic explorer (no ANTHROPIC_API_KEY)", "rationale":
            "Earlier queues tested only daily rules. This queue explores weekly and monthly versions and new blocks "
            "(breakouts, z-score dips, momentum lookbacks) across every market class.", "tests": tests}


PROMPT = """You are the idea agent of an open research project that tests simple trading rules honestly.
Every test is pre-registered and run once; the pass bar is a Bonferroni-corrected t-statistic, so every extra test
makes passing harder. Propose the NEXT queue of tests: at most {max} (spec, market) tests in total, ideally fewer,
better-reasoned ones. Use what the earlier results say. Do not chase the best near-misses with tiny parameter tweaks
(that is overfitting); prefer ideas with an economic reason to work on that market and timeframe.

Grammar (the only rules you may use; JSON spec fields):
{grammar}
Filters: none | above200 (only while above the ~200-day average) | lowvol (only in calm markets).
Timeframes: D (daily), W (weekly bars), M (monthly bars); parameters count bars of that timeframe.

Markets (symbol: label, class):
{markets}

Earlier results:
{lessons}

Reply with ONLY a JSON object:
{{"rationale": "<3-5 sentences on the plan>", "tests": [{{"spec": {{...}}, "markets": ["SYM", ...], "why": "<one sentence>"}}]}}"""


def claude(qn: int, seen: set):
    import anthropic
    grammar = "\n".join(f"- {e}: params {', '.join(f'{p} {lo}-{hi}' for p, (lo, hi) in ps.items())}: "
                        f"{g.DESC[e].format(**{p: '<' + p + '>' for p in ps})}" for e, ps in g.BLOCKS.items())
    markets = "\n".join(f"{s}: {l} ({c})" for s, (l, c) in MARKETS.items())
    text = PROMPT.format(max=MAX_TESTS, grammar=grammar, markets=markets, lessons=lessons())
    resp = anthropic.Anthropic().beta.messages.create(
        model=MODEL, max_tokens=16000, output_config={"effort": "high"},
        betas=["server-side-fallback-2026-07-01"], fallbacks="default",
        messages=[{"role": "user", "content": text}])
    if resp.stop_reason == "refusal":
        raise RuntimeError("the model declined")
    out = "".join(b.text for b in resp.content if b.type == "text")
    data = json.loads(out[out.index("{"): out.rindex("}") + 1])
    data["mode"] = f"Claude ({resp.model})"
    return data


# ---------- review and register -------------------------------------------------------------------------------
def review(prop: dict, seen: set):
    """Keep only valid, causal, new (spec, market) tests; report what was dropped and why."""
    keep, dropped, seen = [], [], set(seen)
    for t in prop.get("tests", []):
        try:
            s = g.validate(t["spec"])
        except (ValueError, TypeError, KeyError) as e:
            dropped.append(f"{t.get('spec')}: invalid ({e})")
            continue
        if not g.causal_check(s):
            dropped.append(f"{g.describe(s)}: failed the look-ahead check")
            continue
        for m in t.get("markets", []):
            if m not in MARKETS:
                dropped.append(f"{m}: unknown market")
            elif (g.key(s), m) in seen:
                dropped.append(f"{g.describe(s)} on {m}: already tested or queued")
            elif len(keep) < MAX_TESTS:
                keep.append((s, m, t.get("why", "")))
                seen.add((g.key(s), m))
    return keep, dropped


def register(dry_run=False, force=False, proposal=None) -> str:
    st = state()
    qn = max([4] + [int(k) for k in st["queues"]]) + 1
    seen = tested()
    try:
        if proposal:
            prop = json.loads(Path(proposal).read_text())
            prop.setdefault("mode", "written proposal")
        else:
            prop = claude(qn, seen) if (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")) \
                else systematic(qn, seen)
    except Exception as e:                        # no key, API error or bad reply: never stop the research
        if proposal:
            raise
        prop = systematic(qn, seen)
        prop["mode"] += f"; Claude unavailable: {str(e)[:120]}"
    keep, dropped = review(prop, seen)
    if not keep:
        return f"Idea agent: no new valid tests proposed ({len(dropped)} dropped)."
    n = len(keep)
    bar = round(NormalDist().inv_cdf(1 - 0.05 / (2 * (st["planned_total"] + n))), 2)
    specs = g.load_specs()
    sid_of = {g.key(v["spec"]): k for k, v in specs.items()}
    rows = []
    for i, (s, m, why) in enumerate(keep, 1):
        k = g.key(s)
        if k not in sid_of:
            sid = f"S{len(specs) + 1:04d}"
            specs[sid] = {"spec": s, "text": g.describe(s), "queue": qn, "registered": str(date.today())}
            sid_of[k] = sid
        lbl, cls = MARKETS[m]
        rows.append({"id": f"G{qn}-{i:03d}", "order": i, "template": sid_of[k], "symbol": m, "label": lbl,
                     "asset_class": cls, "status": "queued", "note": why[:200], "registered": str(date.today())})
    qpath = ROOT / "research" / f"auto_queue{qn}.csv"
    doc = ROOT / "docs" / "rounds" / f"auto-research-{qn}.md"
    used = sorted({r["template"] for r in rows})
    text = [f"# Automated research queue {qn} (written by the idea agent, pre-registered {date.today()})", "",
            f"**Proposer:** {prop['mode']}. **Tests:** {n}. **Bar:** timing t > **{bar:.2f}** "
            f"(Bonferroni over {st['planned_total'] + n} planned tests).", "",
            "**No test below was run on real data before this file was committed.** The rules come only from the "
            "building blocks in `agent/grammar.py`, and each passed the look-ahead check on synthetic prices.", "",
            "## Plan", "", prop.get("rationale", ""), "",
            "## Rules", "", *[f"- **{sid}:** {specs[sid]['text']}" for sid in used], "",
            "## PASS criteria (same as queue 2, single asset)", "",
            f"1. Timing t > {bar:.2f} (daily returns while holding vs while out).",
            "2. Excess Sharpe beats buy-and-hold over the full period.",
            "3. Excess Sharpe beats buy-and-hold in the 2022+ hold-out.",
            "4. Maximum drawdown at least 30% smaller than buy-and-hold.", "",
            "Costs, cash rates, data checks and the 2,000-days-before-2022 rule are those of queue 1. A PASS goes to "
            "paper trading automatically; a paper strategy that falls more than 1.5x its backtest drawdown is paused.",
            "", "## Tests", "", "| Id | Rule | Market | Why |", "|---|---|---|---|",
            *[f"| {r['id']} | {r['template']} | {r['label']} | {r['note']} |" for r in rows]]
    if dropped:
        text += ["", "## Dropped at review (before registration)", "", *[f"- {d}" for d in dropped[:40]]]
    summary = (f"Idea agent ({prop['mode']}): registered queue {qn} with {n} new tests, {len(used)} rules, "
               f"bar t > {bar:.2f}; {len(dropped)} proposals dropped at review.")
    if dry_run:
        print("\n".join(text))
        return "DRY RUN " + summary
    g.SPECS.write_text(json.dumps(specs, indent=1) + "\n")
    with open(qpath, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ar.QCOLS)
        w.writeheader()
        w.writerows(rows)
    doc.write_text("\n".join(text) + "\n")
    st["queues"][str(qn)] = {"path": f"research/auto_queue{qn}.csv", "bar": bar, "round": f"auto{qn}",
                             "source": f"docs/rounds/auto-research-{qn}.md", "registered": str(date.today()),
                             "mode": prop["mode"], "tests": n}
    st["planned_total"] += n
    STATE.write_text(json.dumps(st, indent=1) + "\n")
    print(commit([g.SPECS, qpath, doc, STATE], f"Pre-register automated research queue {qn} (idea agent)",
                 summary))
    return summary


def commit(paths, title, body) -> str:
    """Commit the registration (and push it) before any of its tests can run."""
    import publish
    rel = [str(p.relative_to(ROOT)) for p in paths]
    publish._git("add", "--", *rel)
    diff = publish._git("diff", "--cached", "--", *rel).stdout
    if publish.SECRET.search(diff):
        publish._git("reset", "-q", "--", *rel)
        return "registration NOT committed: the diff looks like it contains a secret"
    publish._git("commit", "-q", "-m", f"{title}\n\n{body}", "--", *rel)
    publish._git("pull", "-q", "--rebase", "--autostash", "origin", "main", check=False)
    push = publish._git("push", "-q", "origin", "HEAD:main", check=False)
    return "registration committed and pushed" if not push.returncode else "registration committed (push later)"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--proposal", help="JSON file with ideas to review and register")
    ap.add_argument("--lessons", action="store_true")
    a = ap.parse_args()
    print(lessons() if a.lessons else register(dry_run=a.dry_run, proposal=a.proposal))
