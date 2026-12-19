"""Weekly "why" report for the automated research: patterns across results, market conditions at each
strategy's worst moments, and major events from research/events.csv that overlap them.

    python backtest/why_report.py          # writes research/WHY_REPORT.md and prints the Telegram summary

This is descriptive only. It never changes a verdict or a rule. Event links are hypotheses ("this was happening
at the time"), not proof of cause. Ideas it suggests must be tested as a NEW pre-registered queue.
"""
import csv
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "agent"))
import auto_research as ar  # noqa: E402
import backtest as bt  # noqa: E402
import signals  # noqa: E402

OUT = ROOT / "research" / "WHY_REPORT.md"
EVENTS = ROOT / "research" / "events.csv"
TAGS = {
    "SPY": "us", "DIA": "us", "IWM": "us", "QQQ": "us us-tech", "EFA": "europe japan", "EEM": "em china korea asia",
    "EWJ": "japan asia", "EWG": "europe", "EWU": "uk europe", "EWZ": "em brazil", "FXI": "china em asia",
    "INDA": "india em", "EWY": "korea em asia", "EWT": "em asia", "EWA": "asia", "EWC": "canada",
    "EWH": "hongkong china asia", "EWW": "em mexico", "GLD": "gold commodity", "SLV": "commodity",
    "USO": "oil commodity", "DBA": "commodity", "DBC": "commodity oil", "TLT": "bond", "IEF": "bond",
    "HYG": "bond credit", "LQD": "bond credit", "VNQ": "reit us", "BTC-USD": "crypto",
}
CHECKS = [("timing", "timing edge (t-stat)"), ("excess Sharpe", "full-period Sharpe"),
          ("hold-out", "2022+ hold-out Sharpe"), ("MaxDD", "drawdown cut")]


def tags_for(sym, cls):
    return set((TAGS.get(sym) or ("india" if cls == "india" else cls)).split()) | {"global"}


def load_events():
    return [{**e, "start": pd.Timestamp(e["start"]), "end": pd.Timestamp(e["end"]), "tags": set(e["tags"].split())}
            for e in csv.DictReader(open(EVENTS))]


def series(q):
    cls = q["asset_class"]
    c = bt.load_full(q["symbol"]).Close.dropna()
    pos = signals.TEMPLATES[q["template"]][0](c).shift(1)
    r = c.pct_change()
    ok = pos.notna() & r.notna()
    alt_sym = signals.ALT.get(q["template"])
    if alt_sym:
        alt = bt.load_full(alt_sym).Close.pct_change().reindex(r.index)
        ok &= alt.notna()
    r, pos = r[ok], pos[ok]
    rf = ar.cash_rate(cls, r.index)
    out_r = alt[ok] if alt_sym else rf
    strat = pos * r + (1 - pos) * out_r - pos.diff().abs().fillna(pos.iloc[0]) * ar.COST[cls] * (2 if alt_sym else 1)
    return strat, r, pos, (365 if cls == "crypto" else 252)


def window_facts(strat, r, pos, per, a, b):
    m = (r.index >= a) & (r.index <= b)
    yrs = max(m.sum() / per, 1 / per)
    sw_all = pos.diff().abs().sum() / (len(pos) / per)
    sw = pos[m].diff().abs().sum() / yrs
    vol, vol_all = r[m].std() * math.sqrt(per), r.std() * math.sqrt(per)
    return {"s": float((1 + strat[m]).prod() - 1), "b": float((1 + r[m]).prod() - 1), "inmkt": float(pos[m].mean()),
            "sw": sw, "sw_all": sw_all, "vol": vol, "vol_all": vol_all}


def diagnose_dd(f):
    if f["b"] < -0.20:
        cushion = ("it cushioned the fall" if f["s"] > 0.6 * f["b"] else "it protected a little" if f["s"] > f["b"]
                   else "it lost MORE than just holding: it sold late and bought back late")
        return "crash", f"market crash: the asset fell {f['b']:.0%}; the strategy lost {f['s']:.0%}, so {cushion}"
    if f["sw"] >= 1.5 * f["sw_all"] and f["b"] > -0.10:
        return "whipsaw", (f"whipsaw: {f['sw']:.0f} switches/yr vs {f['sw_all']:.0f} normally, in a sideways market "
                           f"(asset {f['b']:+.0%}); false signals and costs piled up")
    if f["vol"] > 1.3 * f["vol_all"]:
        return "volatile", f"high volatility ({f['vol']:.0%} vs {f['vol_all']:.0%} normally); asset {f['b']:+.0%}"
    return "grind", f"slow grind down: asset {f['b']:+.0%}, strategy {f['s']:+.0%}"


def diagnose_lag(f):
    if f["inmkt"] < 0.5:
        return "missed rally", (f"missed the rally: the asset rose {f['b']:+.0%} but the strategy was in cash "
                                f"{1 - f['inmkt']:.0%} of the time (late re-entry after a sell signal)")
    if f["sw"] >= 1.5 * f["sw_all"]:
        return "whipsaw", f"whipsaw: {f['sw']:.0f} switches/yr; asset {f['b']:+.0%}, strategy {f['s']:+.0%}"
    return "partly in cash", f"partly in cash during a rise: asset {f['b']:+.0%}, strategy {f['s']:+.0%}"


def overlapping(events, tags, a, b, strat, r, relative=False):
    """Events overlapping [a, b] for this market, with what the strategy lost during the overlap (vs the asset if
    relative). Only events where it lost more than 5% are kept, worst first."""
    out = []
    for e in events:
        lo, hi = max(a, e["start"]), min(b, e["end"])
        if lo > hi or not (e["tags"] & tags):
            continue
        m = (strat.index >= lo) & (strat.index <= hi)
        if m.sum() == 0:
            continue
        loss = float((1 + strat[m]).prod() - 1) - (float((1 + r[m]).prod() - 1) if relative else 0.0)
        if loss < -0.05:
            out.append((e["event"], loss))
    return [f"{n} ({x:+.0%})" for n, x in sorted(out, key=lambda z: z[1])]


def analyse(q, events):
    strat, r, pos, per = series(q)
    eq = (1 + strat).cumprod()
    dd = eq / eq.cummax() - 1
    trough = dd.idxmin()
    peak = eq[:trough].idxmax()
    f_dd = window_facts(strat, r, pos, per, peak, trough)
    rel = (1 + strat).rolling(per).apply(lambda x: x.prod(), raw=True) - (1 + r).rolling(per).apply(lambda x: x.prod(), raw=True)
    lag_end = rel.idxmin()
    lag_start = r.index[max(r.index.get_loc(lag_end) - per + 1, 0)]
    f_lag = window_facts(strat, r, pos, per, lag_start, lag_end)
    tags = tags_for(q["symbol"], q["asset_class"])
    txt = (ROOT / "backtest" / "results" / "auto" / f"{q['id']}.txt")
    failed = []
    if txt.exists():
        for line in txt.read_text().splitlines():
            for key, label in CHECKS:
                if line.startswith(key) and line.endswith("FAIL"):
                    failed.append(label)
    t = re.search(r"timing t (-?[\d.]+|nan)", txt.read_text()) if txt.exists() else None
    k_dd, why_dd = diagnose_dd(f_dd)
    k_lag, why_lag = diagnose_lag(f_lag)
    return {"q": q, "t": float(t.group(1)) if t and t.group(1) != "nan" else float("nan"),
            "verdict": "PASS" if not failed else "FAIL", "failed": failed,
            "dd": float(dd.min()), "dd_win": (peak.date(), trough.date()), "dd_kind": k_dd, "dd_why": why_dd,
            "dd_years": (trough - peak).days / 365.25, "dd_events": overlapping(events, tags, peak, trough, strat, r),
            "lag": float(rel.min()), "lag_win": (lag_start.date(), lag_end.date()), "lag_kind": k_lag, "lag_why": why_lag,
            "lag_events": overlapping(events, tags, lag_start, lag_end, strat, r, relative=True)}


def med(xs):
    xs = [x for x in xs if x == x]
    return statistics.median(xs) if xs else float("nan")


def build():
    import auto_research2
    import auto_research3
    import auto_research4
    queue = ar.read_queue() + [q for m in (auto_research2, auto_research3, auto_research4)
                               for q in m.read_queue() if q["symbol"] != "-"]   # portfolios: see their result files
    done = [q for q in queue if q["status"] == "done"]
    if not done:
        return "Why report: no automated tests yet."
    reg = {r["id"]: r for r in csv.DictReader(open(ar.REGISTRY))}
    latest = max(reg[q["id"]]["date"] for q in done if q["id"] in reg)
    events = load_events()
    rows = []  # noqa
    for q in sorted(done, key=lambda q: (q["id"][0], int(q["order"]))):
        try:
            rows.append(analyse(q, events))
        except Exception as e:
            print(f"why_report: {q['id']} skipped ({e})")
    this_week = [x for x in rows if reg.get(x["q"]["id"], {}).get("date") == latest]

    # ---- patterns ----
    by_tc = defaultdict(list)
    for x in rows:
        by_tc[(x["q"]["template"], x["q"]["asset_class"])].append(x)
    by_t, by_c = defaultdict(list), defaultdict(list)
    for x in rows:
        by_t[x["q"]["template"]].append(x["t"])
        by_c[x["q"]["asset_class"]].append(x["t"])
    fails = Counter(f for x in rows for f in x["failed"])
    dd_kinds = Counter(x["dd_kind"] for x in rows)
    lag_kinds = Counter(x["lag_kind"] for x in rows)
    ev = Counter(e.rsplit(" (", 1)[0] for x in rows for e in x["dd_events"])
    protect = sum(1 for x in rows if "drawdown cut" not in x["failed"] and "timing edge (t-stat)" in x["failed"])
    passes = [x for x in rows if x["verdict"] == "PASS"]
    bar = ar.t_bar()

    obs = []
    if by_t:
        best_t = max(by_t, key=lambda k: med(by_t[k]) if med(by_t[k]) == med(by_t[k]) else -99)
        obs.append(f"Strongest template so far: {best_t} (median t {med(by_t[best_t]):.2f}; the bars are {bar:.2f} for queue 1, 3.78 for queue 2, 3.84 for queue 3 and 3.92 for queue 4).")
    if len(by_c) > 1:
        ranked = sorted(by_c, key=lambda k: med(by_c[k]) if med(by_c[k]) == med(by_c[k]) else -99)
        obs.append(f"Asset class where timing works best: {ranked[-1]} (median t {med(by_c[ranked[-1]]):.2f}); "
                   f"worst: {ranked[0]} (median t {med(by_c[ranked[0]]):.2f}).")
    if fails:
        f, n = fails.most_common(1)[0]
        obs.append(f"Most common reason to fail: {f} ({n} of {len(rows)} tests).")
    if protect:
        obs.append(f"{protect} of {len(rows)} strategies cut the drawdown enough but had no real timing edge: "
                   "they protect in crashes and give the gain back by missing rallies.")
    if lag_kinds:
        k, n = lag_kinds.most_common(1)[0]
        obs.append(f"Typical way strategies fall behind buy-and-hold: {k} ({n} of {len(rows)}).")
    if ev:
        e, n = ev.most_common(1)[0]
        obs.append(f"Event that hurt the most strategies: {e} ({n} tests lost over 5% during it).")
    worse = sum(1 for x in rows if "lost MORE" in x["dd_why"])
    if worse:
        obs.append(f"In {worse} of {len(rows)} tests the strategy's worst crash was deeper than just holding the asset.")

    md = [f"# Why report (auto-generated {date.today()}; {len(rows)} automated tests, {len(passes)} passed)", "",
          "Descriptive only: this never changes a verdict or a rule. An event listed next to a drawdown was *happening "
          "at the time*; that is a hypothesis about the cause, not proof. Any idea from here must be tested as a new, "
          "pre-registered queue (`docs/rounds/auto-research.md`). Events come from the fixed list in `research/events.csv`.",
          "", "## Patterns so far", "", *[f"- {o}" for o in obs], "",
          "### Pass rate and median timing t by template and asset class", "",
          "| Template | " + " | ".join(sorted({c for _, c in by_tc})) + " |",
          "|---|" + "---|" * len({c for _, c in by_tc})]
    for t in sorted({t for t, _ in by_tc}):
        cells = []
        for c in sorted({c for _, c in by_tc}):
            xs = by_tc.get((t, c), [])
            cells.append(f"{sum(x['verdict'] == 'PASS' for x in xs)}/{len(xs)} · t {med([x['t'] for x in xs]):.1f}" if xs else "–")
        md.append(f"| {t} | " + " | ".join(cells) + " |")
    md += ["", "### Why tests failed (a test can fail several criteria)", "", "| Criterion | Failed |", "|---|---|",
           *[f"| {k} | {v} |" for k, v in fails.most_common()], "",
           "### What the worst drawdowns looked like", "", "| Kind | Tests |", "|---|---|",
           *[f"| {k} | {v} |" for k, v in dd_kinds.most_common()], "",
           "### Events during which strategies lost the most (over 5%, inside their worst drawdown)", "", "| Event | Tests |", "|---|---|",
           *[f"| {k} | {v} |" for k, v in ev.most_common(8)], ""]

    md += [f"## This week's tests ({latest})", ""]
    for x in this_week:
        q = x["q"]
        md += [f"### {q['id']} · {q['template']} on {q['label']} → {x['verdict']} (t {x['t']:.2f})", "",
               f"- **Failed on:** {', '.join(x['failed']) if x['failed'] else 'nothing (passed)'}",
               f"- **Worst drawdown {x['dd']:.0%}** ({x['dd_win'][0]} → {x['dd_win'][1]}, {x['dd_years']:.1f} years): {x['dd_why']}."
               + (f" Biggest losses during: {', '.join(x['dd_events'])}." if x["dd_events"] else ""),
               f"- **Worst 12 months vs buy-and-hold ({x['lag']:+.0%})** ({x['lag_win'][0]} → {x['lag_win'][1]}): {x['lag_why']}."
               + (f" Fell furthest behind during: {', '.join(x['lag_events'])}." if x["lag_events"] else ""), ""]

    md += ["## All automated tests", "", "| Id | Test | Verdict | t | Worst drawdown | Kind | Fell behind B&H by | How |",
           "|---|---|---|---|---|---|---|---|"]
    for x in rows:
        q = x["q"]
        md.append(f"| {q['id']} | {q['template']} on {q['label']} | {x['verdict']} | {x['t']:.2f} | {x['dd']:.0%} "
                  f"({x['dd_win'][0].year}) | {x['dd_kind']} | {x['lag']:+.0%} ({x['lag_win'][1].year}) | {x['lag_kind']} |")
    OUT.write_text("\n".join(md) + "\n")

    lesson = obs[date.today().toordinal() % len(obs)] if obs else ""
    tg = [f"What we learned so far ({len(rows)} automated tests):", *[f"- {o}" for o in obs[:5]]]
    if lesson:
        tg.insert(0, f"Lesson of the day: {lesson}")
    for x in this_week[:15]:
        q = x["q"]
        ev_ = f" [{x['dd_events'][0]}]" if x["dd_events"] else ""
        tg.append(f"{q['id']} {q['template']} {q['symbol']} {x['verdict']}: worst fall {x['dd']:.0%} ({x['dd_kind']}{ev_}); "
                  f"fell behind B&H mainly by {x['lag_kind']}")
    tg.append("Full report: https://github.com/Coderlakshaya/trading-agent/blob/main/research/WHY_REPORT.md")
    return "\n".join(tg)


if __name__ == "__main__":
    print(build())
