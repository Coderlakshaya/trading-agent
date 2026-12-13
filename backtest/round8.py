"""Round 8 (ROUND8.md): P1 India Permanent Portfolio vs India 60/40, monthly. Run once."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import round6 as r6  # noqa: E402

DATA = Path(__file__).parent / "data"
COST, DIV = 0.0010, 0.013
HOLDOUT = pd.Period("2022-01", "M")


def monthly(sym):
    c = pd.read_csv(DATA / f"{sym}.csv", index_col=0, parse_dates=True).Close
    m = c.groupby(c.index.to_period("M")).last()
    return m.pct_change()


def returns(duration=7.0, haircut=0.008, cash=0.055):
    y = pd.read_csv(DATA / "FRED_INDIA_10Y.csv", index_col=0, parse_dates=True).iloc[:, 0] / 100
    y.index = y.index.to_period("M")
    bond = y.shift(1) / 12 - duration * y.diff() - haircut / 12
    df = pd.DataFrame({"NIFTY": monthly("IDX_NSEI") + DIV / 12, "GSEC": bond, "GOLD": monthly("GOLDBEES.NS")})
    df["CASH"] = (1 + cash) ** (1 / 12) - 1
    return df[df.index >= pd.Period("2012-01", "M")].dropna()


def sim(rets, target, rebalance_month=None):
    """rebalance_month=None -> every month; else only at the end of that calendar month."""
    target = pd.Series(target).reindex(rets.columns).fillna(0.0)
    w, out = target.copy(), {}
    for p, r in rets.iterrows():
        grown = w * (1 + r)
        ret = grown.sum() - 1
        w = grown / grown.sum()
        if rebalance_month is None or p.month == rebalance_month:
            ret -= (target - w).drop("CASH").abs().sum() * COST * (1 + ret)
            w = target.copy()
        out[p] = ret
    return pd.Series(out)


PP = {"NIFTY": .25, "GSEC": .25, "GOLD": .25, "CASH": .25}
SF = {"NIFTY": .60, "GSEC": .40}
G2 = {"NIFTY": .80, "GOLD": .20}


def run(rets, pp_month=12):
    rf = rets.CASH
    s, b = sim(rets, PP, pp_month), sim(rets, SF)
    H = s.index >= HOLDOUT
    return (r6.stats(s, rf, 12), r6.stats(b, rf, 12), r6.stats(s[H], rf[H], 12), r6.stats(b[H], rf[H], 12)), s, b


def main():
    rets = returns()
    rf = rets.CASH
    (s_f, b_f, s_h, b_h), s, b = run(rets)
    g2 = sim(rets, G2, 12)
    n = rets.NIFTY
    print(f"Data: {rets.index[0]} -> {rets.index[-1]} ({len(rets)} months)")
    print("asset CAGRs: " + ", ".join(f"{c} {((1 + rets[c]).prod() ** (12 / len(rets)) - 1):.1%}" for c in rets.columns))
    r6.show("P1: India Permanent Portfolio (monthly data)", [
        ("Permanent Portfolio", "full", s_f), ("India 60/40", "full", b_f),
        ("  ref: Nifty alone", "full", r6.stats(n, rf, 12)), ("  ref: G2 80/20", "full", r6.stats(g2, rf, 12)),
        ("Permanent Portfolio", "HOLD-OUT", s_h), ("India 60/40", "HOLD-OUT", b_h)])
    V = r6.r5.r4.r3.verdict
    ok = V("P1", [(f"xSharpe {s_f['sh']:.2f} > 60/40 {b_f['sh']:.2f}", s_f["sh"] > b_f["sh"]),
                  (f"MAR {s_f['mar']:.2f} > {b_f['mar']:.2f}", s_f["mar"] > b_f["mar"]),
                  (f"hold-out DD {s_h['dd']:.1%} >=5pt better than {b_h['dd']:.1%}", s_h["dd"] >= b_h["dd"] + 0.05)])

    print("\n--- regime table (reported, NOT tests) ---")
    print(f"{'period':14s}{'PP CAGR':>9s}{'PP DD':>8s}{'60/40 CAGR':>12s}{'60/40 DD':>10s}{'Nifty CAGR':>12s}{'Nifty DD':>10s}")
    for a, z in [("2012", "2016"), ("2017", "2021"), ("2022", "2026"), ("2013", "2013"), ("2020-01", "2020-12")]:
        sl = lambda x: x[(x.index >= pd.Period(a[:7] if "-" in a else a + "-01", "M")) & (x.index <= pd.Period(z[:7] if "-" in z else z + "-12", "M"))]
        st = [r6.stats(sl(x), sl(rf), 12) for x in (s, b, n)]
        print(f"{a}-{z:9s}" + "".join(f"{q['cagr']:9.1%}{q['dd']:8.1%}  " for q in st))

    print("\n--- robustness (reported, NOT tests) ---")
    for lbl, r, m in [("monthly rebalance", rets, None), ("duration 6", returns(duration=6), 12), ("duration 8", returns(duration=8), 12),
                      ("no bond haircut", returns(haircut=0), 12), ("cash 6.5%", returns(cash=0.065), 12)]:
        (a, bb, c, d), _, _ = run(r, m)
        flag = "pass" if (a["sh"] > bb["sh"] and a["mar"] > bb["mar"] and c["dd"] >= d["dd"] + 0.05) else "fail"
        print(f"{lbl:18s}: xSharpe {a['sh']:.2f} vs {bb['sh']:.2f}; MAR {a['mar']:.2f} vs {bb['mar']:.2f}; "
              f"hold-out DD {c['dd']:.1%} vs {d['dd']:.1%}; CAGR {a['cagr']:.1%} vs {bb['cagr']:.1%} -> would {flag}")
    print("\nSUMMARY:", {"P1": "PASS" if ok else "FAIL"})


if __name__ == "__main__":
    main()
