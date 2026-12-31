"""Queue L runner: ideas taken from the great investors (rules: docs/rounds/legends.md).

    python backtest/auto_research_legends.py --init    # create research/auto_queue_legends.csv once
"""
import argparse
import sys
from datetime import date
from pathlib import Path
from statistics import NormalDist

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "agent"))
import auto_research2 as ar2  # noqa: E402
import auto_research3 as ar3  # noqa: E402
import portfolios as pf  # noqa: E402

QUEUE = ROOT / "research" / "auto_queue_legends.csv"
PRIOR = 665                       # every test planned before this queue (research/swarm_state.json)
SOURCE = "docs/rounds/legends.md"
TESTS = ["QUALITY_US", "BUFFETT_MIX", "LOWVOL_COUNTRY", "LET_WINNERS_RUN_N100", "DIP_BREADTH_N100"]
BAR = round(NormalDist().inv_cdf(1 - 0.05 / (2 * (PRIOR + len(TESTS)))), 2)


def init_queue():
    if QUEUE.exists():
        raise SystemExit(f"{QUEUE.name} already exists; it is registered once and never regenerated.")
    ar2.write_queue([{"id": f"L{i:03d}", "order": i, "template": t, "symbol": "-", "label": pf.PORTFOLIOS[t]["label"],
                      "asset_class": pf.PORTFOLIOS[t]["cls"], "status": "queued", "note": "",
                      "registered": str(date.today())} for i, t in enumerate(TESTS, 1)], QUEUE)
    print(f"registered {len(TESTS)} tests; bar {BAR}")


def runner(q):
    if pf.PORTFOLIOS[q["template"]].get("test") == "lowrisk":
        return ar3.run_lowrisk(q, BAR)
    return ar2.run_portfolio(q, BAR)


def read_queue():
    return ar2.read_queue(QUEUE)


def run_batch(n, dry_run=False):
    return ar2.run_batch(n, dry_run, queue=QUEUE, bar=BAR, rnd="autoL", source=SOURCE,
                         title="Queue L (ideas from the great investors)", runner=runner)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", action="store_true")
    if ap.parse_args().init:
        init_queue()
