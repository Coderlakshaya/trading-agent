"""Rebuild research/RESEARCH_LOG.md from registry.csv (every test ever run) and mistakes.csv.

    python3 research/log.py

The CSV files are the single source of truth. After every research round:
  1. add one row per pre-registered test to registry.csv (failures too, never delete rows),
  2. add any process mistake to mistakes.csv,
  3. run this script.
"""
import csv
import math
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent


def read(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def t_bar(n_tests, alpha=0.05):
    """Two-sided Bonferroni t (normal approx) for n tests: the bar a NEW test should clear given all tests so far."""
    from statistics import NormalDist
    return NormalDist().inv_cdf(1 - alpha / (2 * max(n_tests, 1)))


def main():
    tests, mistakes = read("registry.csv"), read("mistakes.csv")
    n = len(tests)
    passed = [t for t in tests if t["verdict"] == "PASS"]
    watch = [t for t in tests if t["status"] == "watch"]
    fam = defaultdict(Counter)
    for t in tests:
        fam[t["family"]][t["verdict"]] += 1
    rounds = Counter(t["round"].rstrip("abc") for t in tests)

    md = [f"# Research log (auto-generated {date.today()} from registry.csv and mistakes.csv; edit those, not this file)", ""]
    md += ["## Scoreboard", "",
           f"- **Tests run:** {n} pre-registered tests in {len(rounds)} rounds",
           f"- **Passed:** {len(passed)} ({len(passed) / n:.0%}): " + ", ".join(f"{t['id']} {t['name']}" for t in passed),
           f"- **Watch list (post-hoc or near miss, NOT passes):** " + (", ".join(f"{t['id']} {t['name']}" for t in watch) or "none"),
           f"- **Bar for the next test:** with {n} tests done, a new single test should clear t > {t_bar(n + 1):.2f} "
           f"(Bonferroni, 5%). At 100 tests that's t > {t_bar(100):.2f}; at 1,000, t > {t_bar(1000):.2f}; "
           f"at 100,000, t > {t_bar(100_000):.2f}.",
           "  Testing more ideas is fine, but the bar must rise. Otherwise luck starts producing \"winners\".", ""]

    md += ["## What worked and what didn't, by idea family", "", "| Family | Pass | Fail |", "|---|---|---|"]
    for k, c in sorted(fam.items(), key=lambda kv: (-kv[1]["PASS"], kv[0])):
        md.append(f"| {k} | {c['PASS']} | {c['FAIL']} |")
    md.append("")

    md += ["## Every test", "", "| ID | Round | Date | Name | Market | Result | Verdict | Status | Lesson |", "|---|---|---|---|---|---|---|---|---|"]
    for t in tests:
        v = f"**{t['verdict']}**" if t["verdict"] == "PASS" else t["verdict"]
        md.append(f"| {t['id']} | {t['round']} | {t['date']} | {t['name']} | {t['market']} | {t['key_result']} | {v} | {t['status']} | {t['lesson']} |")
    md.append("")

    md += ["## Rules of each test", ""]
    for t in tests:
        md.append(f"- **{t['id']} {t['name']}:** {t['rules']}. *Pass bar:* {t['pass_bar']}. *Details:* {t['source']}")
    md.append("")

    md += ["## Mistakes we made and the rule each one created", "", "| # | When | Mistake | Impact | Fix | Rule now |", "|---|---|---|---|---|---|"]
    for m in mistakes:
        md.append(f"| {m['id']} | {m['date']} (round {m['round']}) | {m['mistake']} | {m['impact']} | {m['fix']} | {m['rule_now']} |")
    md.append("")

    md += ["## How every test is built (the method)", "",
           "1. **Idea with evidence.** A published study or a well-known effect, never a pattern spotted on a chart.",
           "2. **Rules written before the run** in a ROUNDn.md file: entries, exits, costs, benchmark and pass bar.",
           "3. **Honest data:** point-in-time universes, realistic costs, fills at the next open or signal close, and tax noted.",
           "4. **Walk-forward or hold-out:** 2022+ data is the final exam and is never used for design.",
           "5. **Run once.** Bugs may be fixed and re-run, but only with disclosure, and never to change the result.",
           "6. **Record everything here,** failures included. A post-hoc idea goes to the watch list, not the pass list.",
           "7. **Passes go to paper trading** for 6+ months before any real-money discussion.", ""]
    (HERE / "RESEARCH_LOG.md").write_text("\n".join(md))
    print(f"RESEARCH_LOG.md rebuilt: {n} tests, {len(passed)} passed, {len(mistakes)} mistakes logged; next t-bar {t_bar(n + 1):.2f}")


if __name__ == "__main__":
    main()
