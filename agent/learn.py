"""Learning loop: review the trade journal and write lessons the agent reads next time.

Journal line format (journal/trades.jsonl), one JSON per line:
{"date":"2026-12-12","symbol":"RELIANCE","setup_type":"trend_pullback","direction":"LONG",
 "entry":2950,"stop":2925,"target":3000,"confidence":72,"taken":true,
 "exit":2990,"pnl":1600,"r_multiple":1.6,"followed_rules":true,"notes":"..."}
"""
import json
import os
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JOURNAL = ROOT / "journal" / "trades.jsonl"
OUT = ROOT / "knowledge" / "90_learned_lessons.md"
MODEL = os.environ.get("AGENT_MODEL", "claude-sonnet-5-5")


def stats(trades):
    by = defaultdict(list)
    for t in trades:
        by[t.get("setup_type", "other")].append(t["r_multiple"])
    rows = []
    for k, rs in by.items():
        wins = [r for r in rs if r > 0]
        rows.append({"setup": k, "n": len(rs), "win_rate": round(len(wins) / len(rs), 2),
                     "expectancy_R": round(sum(rs) / len(rs), 2)})
    return rows


def main():
    if not JOURNAL.exists():
        print("No journal yet.")
        return
    trades = [json.loads(l) for l in JOURNAL.read_text().splitlines() if l.strip()]
    closed = [t for t in trades if t.get("r_multiple") is not None]
    if len(closed) < 20:
        print(f"Only {len(closed)} closed trades; need >= 20 before drawing lessons (avoid noise).")
        return
    summary = stats(closed)
    import anthropic
    msg = anthropic.Anthropic().messages.create(
        model=MODEL, max_tokens=1500,
        messages=[{"role": "user", "content":
            "Review this trader's journal stats and trades. Identify patterns: which setups have "
            "positive expectancy, rule violations that cost money, time-of-day or regime effects. "
            "Be statistically humble: flag anything with fewer than 30 samples as tentative. "
            "Output concise Markdown lessons (max 15 bullets) the analyst agent should apply.\n\n"
            f"STATS:\n{json.dumps(summary)}\n\nTRADES:\n{json.dumps(closed[-200:])}"}],
    )
    OUT.write_text("# 90 — Learned Lessons (auto-generated from journal; review before trusting)\n\n"
                   + msg.content[0].text)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
