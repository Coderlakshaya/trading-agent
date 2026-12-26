"""The research agents of Market Monitor: one per market, and the orders the orchestrator gives from what they find.

Once a day each agent writes down, for its market: what the registered tests said, which bots win or lose live, how much
of it is fees, and whether trading with or against the daily trend went better. The orders follow fixed rules, written
on 26 December 2026, when there were 48 trades, all in crypto:
  - 10 live trades and losing after fees: half size
  - 30 live trades and losing after fees: rests; it keeps practising but no longer counts (futures and options: opens nothing new)
  - a kind of bot that loses clearly over all markets (30 trades, t below -2): half size, except where it is winning
Size is never raised after a good run, because luck looks the same. An idea for a new test needs 30 trades on each side.
"""
import csv
from pathlib import Path

import live_bots as lb

REGISTRY = Path(__file__).resolve().parent.parent / "research" / "registry.csv"
TESTED = {"^NSEI": ("Nifty 50",), "^NSEBANK": ("Nifty Bank",), "^N225": ("Japan (EWJ)",), "^HSI": ("Hong Kong (EWH)",), "^FTSE": ("UK (EWU)",),
          "^GDAXI": ("Germany (EWG)",), "SPY": ("S&P 500 (SPY)", "US index"), "QQQ": ("Nasdaq-100 (QQQ)", "US index"), "GC=F": ("Gold (GLD)", "Gold"),
          "CL=F": ("Oil (USO)",), "BTC-USD": ("Bitcoin", "Crypto")}
FEW, ENOUGH = 10, 30


def registry():
    try:
        with REGISTRY.open() as f:
            return list(csv.DictReader(f))
    except OSError:
        return []


def orders(trades):
    """{"bot|market": {"size": 0, 0.5 or 1, "why": words}} for every pair that is not simply at full size."""
    by, kind = {}, {}
    for e in trades:
        by.setdefault((e["bot"], e["sym"]), []).append(e["net"])
        kind.setdefault(e["bot"], []).append(e["net"])
    bad = {r for r, x in kind.items() if len(x) >= ENOUGH and lb.stats(x)["t"] < -2}
    out = {}
    for r, s in sorted({(r, s) for r, s in by} | {(r, s) for r in bad for s in lb.MARKETS}):
        x = lb.stats(by.get((r, s), []))
        if x["n"] >= ENOUGH and x["avg"] < 0:
            out[f"{r}|{s}"] = {"size": 0, "why": f"loses after {x['n']} trades here"}
        elif x["n"] >= FEW and x["avg"] < 0:
            out[f"{r}|{s}"] = {"size": 0.5, "why": f"losing so far, {x['n']} trades here"}
        elif r in bad and not (x["n"] >= FEW and x["avg"] > 0):
            out[f"{r}|{s}"] = {"size": 0.5, "why": "this kind of bot loses over all markets"}
    return out


def split(trades):
    """Average result with and against the daily trend at the time of entry."""
    side = {1: [], -1: []}
    for e in trades:
        d = {"bull": 1, "bear": -1}.get(e.get("day"))
        if d:
            side[d * e["dir"]].append(e["net"])
    return lb.stats(side[1]), lb.stats(side[-1])


def note(sym, trades, reg):
    """What one market's research agent has to say. `trades`: closed live trades here, futures and options included."""
    mine = [r for r in reg if r["market"] in TESTED.get(sym, ())]
    passed = [r["id"] for r in mine if r["verdict"] == "PASS"]
    by = {}
    for e in trades:
        by.setdefault(e["bot"], []).append(e)
    bots = sorted(({"bot": r, "n": len(x), "won": sum(e["net"] > 0 for e in x), "avg": sum(e["net"] for e in x) / len(x),
                    "gross": sum(e["gross"] for e in x) / len(x)} for r, x in by.items()), key=lambda x: -x["avg"])
    n, say = len(trades), []
    if n:
        avg, gross = (sum(e[k] for e in trades) / n for k in ("net", "gross"))
        if gross > 0 >= avg:
            say.append("The trades earn a little, but fees take more than that.")
        elif gross <= 0:
            say.append("The trades lose even before fees, so lower fees alone would not help.")
        else:
            say.append("The trades are ahead after fees so far.")
        stops = sum(e["exit_why"].startswith(("stop", "loss")) for e in trades)
        say.append(f"{stops} of {n} trades ended at their loss limit.")
        a, b = split(trades)
        if a["n"] >= 5 and b["n"] >= 5:
            say.append(f"With the daily trend: {a['avg']:+.2%} a trade ({a['n']}). Against it: {b['avg']:+.2%} ({b['n']}).")
        if n < ENOUGH:
            say.append(f"Only {n} trades, so this may still be luck.")
    else:
        say.append("No closed trades here yet.")
    return {"tests": len(mine), "passed": passed, "bots": bots, "say": say}


def ideas(trades):
    """Differences big enough to deserve a pre-registered test. Nothing here changes a bot by itself."""
    out = []
    for r in sorted({e["bot"] for e in trades}):
        a, b = split([e for e in trades if e["bot"] == r])
        if min(a["n"], b["n"]) >= ENOUGH and a["avg"] > 0 and a["t"] > 2 and b["avg"] < 0:
            out.append({"bot": r, "say": f"only trade with the daily trend ({a['avg']:+.2%} a trade against {b['avg']:+.2%})"})
    return out


def build(trades, now):
    reg = registry()
    return {"at": now.isoformat(), "orders": orders(trades), "ideas": ideas(trades),
            "markets": {s: note(s, [e for e in trades if e["sym"] == s], reg) for s in lb.MARKETS}}
