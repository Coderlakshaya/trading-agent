"""How the paper-trading agent learns from its trades, honestly.

1. Reference: the SAME paper engine is replayed over history before paper trading began, so every live trade can be
   compared with what the strategy normally does (returns, losing rate, worst moves, holding time, drawdown).
2. Per-trade review: each booked trade is labelled normal win / normal loss / UNUSUAL loss, plus execution notes
   (price gaps at entry, unusually deep moves against us, unusually long holds).
3. Health check: each strategy is GREEN / AMBER / RED versus its own backtest. RED or AMBER suggests /pause.
4. Lessons file: knowledge/12_paper_trading_lessons.md is rewritten weekly, so the AI analyst reads it.

What it deliberately does NOT do: change a strategy's rules after a few losses. Tweaking rules to fit recent
trades is how Rounds 1-2 fooled us (overfitting). Rule changes need a new pre-registered backtest; the agent only
flags, explains and suggests pausing. You decide.
"""
import json
import math
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / "journal" / "backtest_reference.json"
LESSONS = ROOT / "knowledge" / "12_paper_trading_lessons.md"
MIN_TRADES = 20
_ref_cache = None


# ---------- 1. reference -----------------------------------------------------------------
def build_reference(data=None, history_start="2007-01-31") -> dict:
    import paper
    data = data or paper.download()
    live = paper.load()
    cutoff = pd.Timestamp(live["start"]) if live else None
    cut = {k: (v[v.index < cutoff] if cutoff is not None else v) for k, v in data.items()}
    tmp = paper.LEDGER.parent / "_reference_ledger.json"
    old = paper.LEDGER
    tmp.unlink(missing_ok=True)
    paper.LEDGER, paper.REVIEW = tmp, False
    try:
        paper.update(cut, history_start)
        hist = json.loads(tmp.read_text())
    finally:
        paper.LEDGER, paper.REVIEW = old, True
        tmp.unlink(missing_ok=True)
    ref = {}
    for name in ("U1", "U4", "C1"):
        cl = hist[name]["closed"]
        eq = pd.Series({pd.Timestamp(d): v for d, v in hist[name]["equity"]})
        rets = np.array([c["ret"] for c in cl])
        yrs = (eq.index[-1] - eq.index[0]).days / 365.25
        ref[name] = {"from": str(eq.index[0].date()), "to": str(eq.index[-1].date()), "n": len(cl),
                     "trades_per_year": round(len(cl) / yrs, 1),
                     "win_rate": float((rets > 0).mean()), "mean": float(rets.mean()), "std": float(rets.std()),
                     "median": float(np.median(rets)), "p5": float(np.percentile(rets, 5)),
                     "p95": float(np.percentile(rets, 95)),
                     "mae_p5": float(np.percentile([c["mae"] for c in cl], 5)),
                     "median_days": float(np.median([c["days"] for c in cl])),
                     "max_dd": float((eq / eq.cummax() - 1).min()),
                     "cagr": float((eq.iloc[-1] / eq.iloc[0]) ** (1 / yrs) - 1),
                     "rets": [round(x, 5) for x in rets]}
    REF.write_text(json.dumps(ref))
    global _ref_cache
    _ref_cache = ref
    return ref


def load_ref():
    global _ref_cache
    if _ref_cache is None and REF.exists():
        _ref_cache = json.loads(REF.read_text())
    return _ref_cache


# ---------- 2. per-trade review ----------------------------------------------------------
def review_trade(rec: dict) -> str:
    ref = (load_ref() or {}).get(rec["strategy"])
    if not ref:
        return "no backtest reference yet"
    rets = np.array(ref["rets"])
    beat = (rets < rec["ret"]).mean()
    notes = []
    if rec["ret"] > 0:
        notes.append(f"normal WIN (better than {beat:.0%} of {ref['n']} backtest trades)")
    elif rec["ret"] <= ref["p5"]:
        notes.append(f"UNUSUAL LOSS: worse than {1 - beat:.0%} of backtest trades; check the data and "
                     f"the news, but one trade does not prove the strategy broke")
    else:
        notes.append(f"normal LOSS: {1 - ref['win_rate']:.0%} of backtest trades also lost; "
                     f"this is part of the strategy's cost")
    if abs(rec.get("slippage") or 0) > 0.02:
        notes.append(f"entry price gapped {rec['slippage']:+.1%} from the signal close")
    if rec["mae"] < ref["mae_p5"]:
        notes.append(f"went {rec['mae']:.1%} against us, deeper than 95% of backtest trades")
    if rec["mfe"] > 0.02 and rec["ret"] < 0:
        notes.append(f"was up {rec['mfe']:.1%} before turning into a loss (rules exit only on their signal)")
    if rec["days"] > 3 * max(ref["median_days"], 1):
        notes.append(f"held {rec['days']}d vs usual {ref['median_days']:.0f}d")
    return "; ".join(notes)


def format_booking(rec: dict) -> str:
    word = "PROFIT" if rec["pnl"] > 0 else "LOSS"
    return (f"[BOOKED {rec['strategy']}] {rec['asset']} {word} {rec['ret']:+.2%} (${rec['pnl']:+,.0f}), "
            f"held {rec['days']}d, {rec['entry_px']:,.2f} -> {rec['exit_px']:,.2f}.\n"
            f"  Entry: {rec['entry_reason']}\n  Exit: {rec['exit_reason']}\n  Review: {rec['review']}")


# ---------- 3. health check --------------------------------------------------------------
def health(led: dict) -> dict:
    ref_all = load_ref() or {}
    out = {}
    for name in ("U1", "U4", "C1"):
        if name not in led:
            continue
        b, ref = led[name], ref_all.get(name)
        cl = b.get("closed", [])
        rets = np.array([c["ret"] for c in cl])
        eq = pd.Series([v for _, v in b["equity"]] or [100_000.0])
        live_dd = float((eq / eq.cummax() - 1).min())
        h = {"n": len(cl), "win_rate": float((rets > 0).mean()) if len(cl) else None,
             "mean": float(rets.mean()) if len(cl) else None, "pnl": float(sum(c["pnl"] for c in cl)),
             "live_dd": live_dd, "status": "GREEN", "why": []}
        if ref:
            if live_dd < 1.25 * ref["max_dd"]:
                h["status"] = "RED"
                h["why"].append(f"drawdown {live_dd:.1%} is beyond anything in the backtest "
                                f"({ref['max_dd']:.1%}); suggest /pause {name} and a review")
            if len(cl) >= MIN_TRADES and rets.std() > 0:
                t = (rets.mean() - ref["mean"]) / (rets.std() / math.sqrt(len(cl)))
                if t < -2:
                    h["status"] = "RED" if h["status"] == "RED" else "AMBER"
                    h["why"].append(f"average trade {rets.mean():+.2%} vs backtest {ref['mean']:+.2%} "
                                    f"(t={t:.1f}): worse than bad luck usually explains")
            if len(cl) < MIN_TRADES:
                h["why"].append(f"only {len(cl)} of {MIN_TRADES} trades needed to judge; "
                                f"backtest does ~{ref['trades_per_year']}/yr")
        if b.get("paused"):
            h["why"].append("PAUSED by you")
        out[name] = h
    return out


def report_text(data=None) -> str:
    import paper
    led = paper.load()
    if not led:
        return "Paper trading not started."
    ref_all = load_ref() or {}
    usdinr = float(data["INR=X"].Close.iloc[-1]) if data else None
    lines = [f"PAPER TRADING REPORT ({date.today()}), started {led['start']}"]
    for name, h in health(led).items():
        ref = ref_all.get(name, {})
        eq = paper.equity(led, name)
        inr = f", ₹{(eq - paper.CAPITAL) * usdinr:+,.0f}" if usdinr else ""
        live = (f"win {h['win_rate']:.0%}, avg {h['mean']:+.2%}" if h["n"] else "no closed trades yet")
        lines.append(f"\n{name} {paper.NAMES[name]}: {h['status']}\n"
                     f"  equity ${eq:,.0f} ({eq / paper.CAPITAL - 1:+.1%}{inr}); booked P&L ${h['pnl']:+,.0f} "
                     f"over {h['n']} trades ({live}); max drawdown {h['live_dd']:.1%}")
        if ref:
            lines.append(f"  backtest {ref['from'][:4]}-{ref['to'][:4]}: win {ref['win_rate']:.0%}, "
                         f"avg {ref['mean']:+.2%}/trade, max DD {ref['max_dd']:.1%}, {ref['cagr']:.1%}/yr")
        for w in h["why"]:
            lines.append(f"  - {w}")
    lines.append("\nRule: no rule changes from a handful of trades. RED/AMBER means review and maybe /pause; "
                 "a new rule needs a new pre-registered backtest.")
    return "\n".join(lines)


# ---------- 4. lessons file for the AI analyst -------------------------------------------
def write_lessons() -> None:
    import paper
    led = paper.load()
    if not led:
        return
    hs = health(led)
    allc = [c for k in ("U1", "U4", "C1") if k in led for c in led[k].get("closed", [])]
    unusual = [c for c in allc if "UNUSUAL" in c.get("review", "") or "gapped" in c.get("review", "")
               or "deeper than 95%" in c.get("review", "")]
    md = [f"# Paper-trading lessons (auto-written {date.today()}; live since {led['start']})", "",
          "Live results of the validated strategies, compared with their own backtests. Use these facts when "
          "judging ideas. Do not suggest rule changes from small samples.", "",
          "| Strategy | Status | Booked trades | Win rate | Avg trade | Booked P&L | Max DD |", "|---|---|---|---|---|---|---|"]
    for name, h in hs.items():
        win = "-" if h["win_rate"] is None else f"{h['win_rate']:.0%}"
        avg = "-" if h["mean"] is None else f"{h['mean']:+.2%}"
        md.append(f"| {name} {paper.NAMES[name]} | {h['status']} | {h['n']} | {win} | {avg} | "
                  f"${h['pnl']:+,.0f} | {h['live_dd']:.1%} |")
    flags = [f"- {n}: {w}" for n, h in hs.items() for w in h["why"]]
    md += ["", "## Flags"] + (flags or ["- none"])
    odd = [f"- {c['exit_date']} {c['strategy']} {c['asset']} {c['ret']:+.2%}: {c['review']}" for c in unusual[-15:]]
    md += ["", "## Unusual trades (learn from these)"] + (odd or ["- none so far"])
    LESSONS.write_text("\n".join(md) + "\n")
