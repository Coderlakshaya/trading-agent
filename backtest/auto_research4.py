"""Queue 4 runner: walk-forward learners (rules: docs/rounds/auto-research-4.md).

    python backtest/auto_research4.py --init              # create research/auto_queue4.csv once
    python backtest/auto_research4.py --batch 2 --dry-run # run without saving anything
"""
import argparse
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
import auto_research3 as ar3  # noqa: E402

QUEUE = ROOT / "research" / "auto_queue4.csv"
SEED = 2029
PRIOR = 411                       # tests planned before queue 4 (323 + 88 in queue 3)
SOURCE = "docs/rounds/auto-research-4.md"
LEARNERS = ("WFSEL", "WFLOGIT")
MARKETS = ar.MARKETS + ar3.MARKETS3


def combos():
    return [(t, s, lbl, cls) for t in LEARNERS for s, lbl, cls in MARKETS]


N_TESTS = len(combos())
BAR = round(NormalDist().inv_cdf(1 - 0.05 / (2 * (PRIOR + N_TESTS))), 2)


def init_queue():
    if QUEUE.exists():
        raise SystemExit("research/auto_queue4.csv already exists; it is registered once and never regenerated.")
    c = combos()
    random.Random(SEED).shuffle(c)
    rows = [{"id": f"W{i:03d}", "order": i, "template": t, "symbol": s, "label": lbl, "asset_class": cls,
             "status": "queued", "note": "", "registered": str(date.today())}
            for i, (t, s, lbl, cls) in enumerate(c, 1)]
    ar2.write_queue(rows, QUEUE)
    print(f"registered {len(rows)} queue-4 tests; bar {BAR}")


def read_queue():
    return ar2.read_queue(QUEUE)


def run_batch(n, dry_run=False):
    return ar2.run_batch(n, dry_run, queue=QUEUE, bar=BAR, rnd="auto4", source=SOURCE,
                         title="Queue 4 (walk-forward learners)", runner=lambda q: ar2.run_single(q, BAR))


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
