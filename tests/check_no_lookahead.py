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


def portfolios_ok():
    """Queue L rules: the choice at date t must not change when later prices are changed. Synthetic prices only."""
    import portfolios as pf
    good = True
    for name in ("QUALITY_US", "BUFFETT_MIX", "LOWVOL_COUNTRY", "LET_WINNERS_RUN_N100", "DIP_BREADTH_N100"):
        pit = pf.PORTFOLIOS[name]["universe"] == "PIT_NIFTY100"
        syms = [f"S{i}" for i in range(40)] if pit else pf.PORTFOLIOS[name]["universe"]
        closes = pd.DataFrame({s: synthetic(1200, i) for i, s in enumerate(syms)})
        first = closes.index[0]
        members = {s: [(first if i % 3 else closes.index[500], pd.Timestamp("2099-01-01"))] for i, s in enumerate(syms)}
        for cut in (400, 700, 1000):
            t = closes.index[cut]
            later = closes.copy()
            later.iloc[cut + 1:] *= 3
            a, b = pf.pick(name, closes, t, members), pf.pick(name, later, t, members)
            good &= a == b and all(abs(sum(w.values()) - 1) < 1e-9 for w in a)
        s, bench, _ = pf.simulate(name, closes, 0.001, members)
        good &= bool(len(s) > 800 and s.notna().all() and bench.notna().all())
    print(f"queue L portfolios: {'no look-ahead, weights sum to 1' if good else 'PROBLEM FOUND'}")
    return good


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
    ok &= portfolios_ok()
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
