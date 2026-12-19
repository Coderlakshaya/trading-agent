"""Daily Signal Sheet: what each tested rule says today, why, and how much the evidence is worth.

This is the output of rules that passed testing, read from the same data and code as paper trading. It is not
personal advice and never places an order: the user decides. Sent on Telegram with the 18:30 IST update and
written to journal/SIGNALS.md.

    python agent/signal_sheet.py        # print today's sheet (downloads data)
"""
import csv
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd

import paper
import signals

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "journal" / "SIGNALS.md"
REGISTRY = ROOT / "research" / "registry.csv"
IST = ZoneInfo("Asia/Kolkata")

BUY, SELL, HOLD, OUT_, WAIT, REB = "BUY", "SELL", "HOLD", "STAY OUT", "WAIT", "REBALANCE"
LESSONS = {
    "learn": "A walk-forward learner updates itself every month-end from past prices only, then is judged on prices "
             "it has never seen. That is how a model adapts to a changing market without fooling itself.",
    "trend": "Trend rules don't predict; they step aside when a fall is already under way and come back once it "
             "recovers. They lose a little in choppy markets to avoid big losses in long falls.",
    "dip": "Dip-buying in an uptrend: short, sharp drops inside a rising market have tended to bounce within days. "
           "The 200-day filter keeps it out of falling markets, where dips keep falling.",
    "mix": "A fixed mix of assets that don't fall together, rebalanced once a year: it sells what rose and buys what "
           "fell, without any forecast.",
}


def registry():
    return {r["id"]: r for r in csv.DictReader(open(REGISTRY))}


def pct(a, b):
    return a / b - 1


def last_close(data, sym):
    return data[sym].Close.dropna()


def evidence(reg, sid, led_paper):
    r = reg.get(sid, {})
    return f"Backtest: {r.get('key_result', 'n/a')}. Paper so far: {led_paper}."


def paper_ret(eq, cap):
    return f"{eq / cap - 1:+.1%}"


def change(state):
    """Action from the rule's state at the last two closes (1 = in the market)."""
    s0, s1 = state.iloc[-2], state.iloc[-1]
    return (BUY if s1 and not s0 else SELL if s0 and not s1 else HOLD if s1 else OUT_), bool(s1)


def rsi2_line(c):
    act, _ = change(signals.rsi2_dip(c))
    s200, s5, r = c.rolling(200).mean().iloc[-1], c.rolling(5).mean().iloc[-1], paper.rsi2(c).iloc[-1]
    px = c.iloc[-1]
    if act == SELL:
        return act, f"closed {px:,.2f} above its 5-day average {s5:,.2f}: the bounce came, the rule exits"
    if act == BUY:
        return act, f"uptrend ({pct(px, s200):+.1%} above the 200-day) and RSI(2) {r:.0f} < 10: a sharp dip"
    if act == HOLD:
        return act, f"in a dip trade; exits on a close above the 5-day average {s5:,.2f} (now {px:,.2f})"
    if px <= s200:
        return OUT_, f"{pct(px, s200):+.1%} vs its 200-day average {s200:,.2f}: no uptrend, so no dip-buying"
    return WAIT, f"uptrend ({pct(px, s200):+.1%} above the 200-day), RSI(2) {r:.0f}: buys only below 10"


def sma_line(c, n, fn):
    act, _ = change(fn(c).dropna())
    s, px = c.rolling(n).mean().iloc[-1], c.iloc[-1]
    if act == BUY:
        return act, f"closed {px:,.2f} above its {n}-day average {s:,.2f}: the trend turned up"
    if act == SELL:
        return act, f"closed {px:,.2f} below its {n}-day average {s:,.2f}: the trend turned down"
    if act == HOLD:
        return act, f"{pct(px, s):+.1%} above its {n}-day average {s:,.2f}; sells on a close below it"
    return act, f"{abs(pct(px, s)):.1%} below its {n}-day average {s:,.2f}; buys back on a close above it"


SMA = {"TREND200": 200, "TREND50": 50, "TREND100": 100, "SAFE200": 200}


def next_month_end(idx):
    t = idx[-1]
    return (t + pd.offsets.BMonthEnd(0)).date()


def build(data=None) -> str:
    data = data or paper.download()
    led = paper.load() or {}
    reg = registry()
    now = datetime.now(IST)
    rows = []   # (id, name, asset, action, why, evidence, lesson)

    # U1: monthly multi-asset trend
    if "U1" in led:
        b = led["U1"]
        parts = []
        for a in paper.ASSETS5:
            m = data[a].Close.groupby(data[a].Close.index.to_period("M")).last()
            sma = m.iloc[-10:].mean()
            held = a in b.get("units", {})
            parts.append(f"{a} {'held' if held else 'out'} ({pct(m.iloc[-1], sma):+.1%} vs 10-month avg)")
        rows.append(("U1", paper.NAMES["U1"], "5 ETFs", HOLD if b.get("units") else OUT_,
                     "decides only at month-end (next: " + str(next_month_end(data['SPY'].index)) + "). Now: " + "; ".join(parts),
                     evidence(reg, "U1", paper_ret(paper.equity(led, "U1"), paper.CAPITAL)), "trend"))

    # U4: RSI2 on SPY
    if "U4" in led:
        act, why = rsi2_line(last_close(data, "SPY"))
        rows.append(("U4", paper.NAMES["U4"], "SPY", act, why,
                     evidence(reg, "U4", paper_ret(paper.equity(led, "U4"), paper.CAPITAL)), "dip"))

    # C1: Bitcoin 50-day trend
    if "C1" in led:
        act, why = sma_line(last_close(data, "BTC-USD"), 50, signals.trend50)
        rows.append(("C1", paper.NAMES["C1"], "BTC", act, why,
                     evidence(reg, "C1", paper_ret(led["C1"]["value"], paper.CAPITAL)), "trend"))

    # Fixed mixes: G2, D2, P1
    for sid, cap, what in (("G2", paper.CAPITAL_INR, "80% Nifty 50 / 20% gold"),
                           ("D2", paper.CAPITAL, "25% each SPY / TLT / GLD / cash"),
                           ("P1", paper.CAPITAL_INR, "25% each Nifty / gilt ETF / gold ETF / cash")):
        if sid in led and led[sid].get("equity"):
            eq = led[sid]["equity"][-1][1]
            act = REB if now.month == 1 and now.day <= 3 else HOLD
            rows.append((sid, paper.NAMES[sid], what, act,
                         "no timing: hold the mix, rebalance back to target on the first trading day of the year "
                         f"(next: January {now.year + 1 if now.month > 1 or now.day > 3 else now.year})",
                         evidence(reg, sid, paper_ret(eq, cap)), "mix"))

    # Automated passes
    for sid, b in led.get("AUTO", {}).items():
        if b.get("kind") == "portfolio":
            rows.append((sid, b["label"], "portfolio", REB if b.get("start") is None else HOLD,
                         f"holds {', '.join(sorted(b.get('weights', {}))) or 'nothing yet'}; picks again at month-end",
                         evidence(reg, sid, "not started" if b.get("value") is None else paper_ret(b["value"], paper.CAPITAL)),
                         "mix"))
            continue
        c = last_close(data, b["symbol"])
        fn = signals.TEMPLATES[b["template"]][0]
        if b["template"] == "RSI2":
            act, why = rsi2_line(c)
            lesson = "dip"
        elif b["template"] in SMA:
            act, why = sma_line(c, SMA[b["template"]], fn)
            lesson = "trend"
        else:
            act, _ = change(fn(c).dropna())
            why = f"rule: {signals.TEMPLATES[b['template']][2]}"
            lesson = "trend"
            if b["template"] == "WFSEL":
                path, _ = signals.wfsel_path(c)
                why = f"this month it follows {path[-1][1]} (best 3-year record of its menu); that rule says " + \
                      ("in" if act in (BUY, HOLD) else "out")
                lesson = "learn"
            elif b["template"] == "WFLOGIT":
                why = ("the model retrained at month-end rates the next 21 days "
                       + ("above" if act in (BUY, HOLD) else "below") + " the usual odds")
                lesson = "learn"
        if b.get("alt") and act in (OUT_, SELL):
            why += f" (out of the market it holds {b['alt']}, not cash)"
        cap = paper.CAPITAL_INR if b["cls"] == "india" else paper.CAPITAL
        rows.append((sid, f"{b['template']} on {b['label']}", b["symbol"], act, why,
                     evidence(reg, sid, "not started yet" if b.get("value") is None else paper_ret(b["value"], cap)), lesson))

    acts = [r for r in rows if r[3] in (BUY, SELL, REB)]
    head = [f"SIGNAL SHEET {now:%Y-%m-%d} (closes up to {data['SPY'].index[-1].date()} US, "
            f"{data['^NSEI'].index[-1].date()} India)",
            "What each tested rule says. Rule output, not personal advice; no order is placed. You decide.",
            ""]
    head.append("Action today: " + ("; ".join(f"{r[0]} {r[3]} {r[2]}" for r in acts) if acts else
                                    "none. Every rule says hold or stay out."))
    tg, md = list(head), ["# " + head[0], "", head[1], "", head[3], ""]
    for sid, name, asset, act, why, ev, lesson in rows:
        tg += ["", f"{act}: {sid} {name}", f"  Why: {why}"]
        md += [f"## {act}: {sid} {name}", "", f"- **Why:** {why}", f"- **Evidence:** {ev}",
               f"- **How it works:** {LESSONS[lesson]}", ""]
    tg += ["", f"Idea of the day: {list(LESSONS.values())[now.toordinal() % len(LESSONS)]}",
           "Paper trading started in December 2026; the evidence on new data is still thin. Full sheet with "
           "backtest evidence: https://github.com/Coderlakshaya/trading-agent/blob/main/journal/SIGNALS.md"]
    md += ["---", "", "BUY / SELL: the rule changed its mind at this close; paper trading acts at the next open "
           "(Bitcoin: at the close). HOLD: in the market, rule unchanged. STAY OUT / WAIT: out of the market, rule "
           "unchanged. REBALANCE: a scheduled reset of a fixed mix."]
    OUT.write_text("\n".join(md) + "\n")
    return "\n".join(tg)


def latest_text() -> str:
    """Short version of the last published sheet (for the /signals command; no download)."""
    if not OUT.exists():
        return "No signal sheet yet: it is written with the 18:30 IST update."
    out = []
    for line in OUT.read_text().splitlines():
        if line.startswith("# ") or line.startswith("Action today"):
            out.append(line.lstrip("# "))
        elif line.startswith("## "):
            out.append("\n" + line[3:])
        elif line.startswith("- **Why:**"):
            out.append("  " + line.replace("- **Why:** ", "Why: "))
    return "\n".join(out) + "\nRule output, not personal advice. Full sheet: journal/SIGNALS.md"


if __name__ == "__main__":
    print(build())
