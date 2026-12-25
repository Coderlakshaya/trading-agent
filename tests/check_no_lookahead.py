"""Check that the walk-forward learners never use future prices.

For random synthetic prices, the signal computed on the full history must equal, day by day, the signal computed
on the history truncated at that point. Any use of a future price breaks this. Uses no market data.

    python tests/check_no_lookahead.py
"""
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "agent"))
import signals  # noqa: E402


def synthetic(n, seed):
    rng = np.random.default_rng(seed)
    r = rng.normal(0.0003, 0.012, n) + 0.002 * np.sin(np.arange(n) / 90)   # some trend cycles to learn
    idx = pd.bdate_range("2000-01-03", periods=n)
    return pd.Series(100 * np.exp(np.cumsum(r)), index=idx)


def main():
    ok = True
    for name in ("WFSEL", "WFLOGIT"):
        fn = signals.TEMPLATES[name][0]
        for seed in (1, 2):
            c = synthetic(2600, seed)
            t0 = time.time()
            full = fn(c)
            secs = time.time() - t0
            for cut in (900, 1333, 1801, 2222, 2599):
                part = fn(c.iloc[:cut])
                a, b = full.iloc[:cut], part
                same = ((a == b) | (a.isna() & b.isna())).all()
                ok &= bool(same)
                if not same:
                    bad = a.index[~((a == b) | (a.isna() & b.isna()))][0]
                    print(f"{name} seed {seed} cut {cut}: MISMATCH from {bad.date()}")
            print(f"{name} seed {seed}: {'no look-ahead' if ok else 'LOOK-AHEAD FOUND'}; "
                  f"{full.notna().mean():.0%} of days decided; {secs:.1f}s")
    import grammar
    specs = grammar.load_specs()
    bad = [sid for sid, v in specs.items() if not grammar.causal_check(v["spec"])]
    ok &= not bad
    print(f"grammar rules registered by the idea agent: {len(specs)} checked, "
          f"{'no look-ahead' if not bad else 'LOOK-AHEAD in ' + ', '.join(bad)}")
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
