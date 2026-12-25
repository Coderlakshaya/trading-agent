"""Builds dashboard/index.html: paper-trading performance vs benchmarks, health, trades, and the research scoreboard.

    python agent/dashboard.py          # downloads prices, writes dashboard/index.html
The assistant rebuilds it after every daily update. The page is one self-contained file (no external scripts).
"""
import csv
import html
import json
import sys
from datetime import datetime
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paper  # noqa: E402
import review  # noqa: E402

ROOT = paper.ROOT
OUT = ROOT / "dashboard" / "index.html"
STATUS = {}          # sid -> (status, reasons, paused) from the last build; daily_job uses it to auto-pause RED

# id -> (name, currency, capital, benchmark label, backtest expectation, backtest max drawdown used for the health check)
STRATS = {
    "U1": ("Multi-asset trend", "$", paper.CAPITAL, "SPY buy & hold", "About 5%/yr; MaxDD about −15% vs −47%", -0.15),
    "U4": ("RSI(2) dip-buying on SPY", "$", paper.CAPITAL, "SPY buy & hold", "+0.2–0.5% per trade; in the market ~11%", -0.20),
    "C1": ("Bitcoin 50-day trend", "$", paper.CAPITAL, "BTC buy & hold", "MaxDD about −58% vs −83%", -0.58),
    "G2": ("Nifty 80 / gold 20", "₹", paper.CAPITAL_INR, "Nifty 50 buy & hold", "Nifty-like return; MaxDD about −29% vs −38%", -0.29),
    "D2": ("Permanent Portfolio", "$", paper.CAPITAL, "60/40 SPY/TLT", "About 1 pt/yr below 60/40; MaxDD about −17% vs −31%", -0.17),
    "P1": ("India Permanent Portfolio", "₹", paper.CAPITAL_INR, "India 60/40", "Watch list: tracked to collect new data. Daily MaxDD about −11%", -0.11),
}


def _px(data, sym, t):
    s = data[sym].Close
    s = s[s.index <= t]
    return float(s.iloc[-1]) if len(s) else float("nan")


def bench_value(led, sid, data, t):
    b = led[sid]
    if sid in ("U1", "U4"):
        return led["bench_spy_units"] * _px(data, "SPY", t)
    if sid == "C1":
        return b["bench_btc_units"] * _px(data, "BTC-USD", t)
    if sid == "G2":
        return b["bench_nifty_units"] * _px(data, "^NSEI", t)
    if sid == "D2":
        return sum(u * _px(data, a, t) for a, u in b["bench_6040"].items())
    if sid == "P1":
        px = paper.p1_prices(data)
        px = px[px.index <= t]
        return sum(u * float(px[a].iloc[-1]) for a, u in b["bench_6040"].items())
    return float("nan")


def series(led, sid, data):
    """Strategy and benchmark, both indexed to 100 at the strategy's start."""
    b, cap = led[sid], STRATS[sid][2]
    start = pd.Timestamp(b.get("start", led["start"]))
    pts = [(start, cap)] + [(pd.Timestamp(d), v) for d, v in b.get("equity", []) if pd.Timestamp(d) > start]
    b0 = bench_value(led, sid, data, start) or cap
    out = []
    for t, v in pts:
        bv = bench_value(led, sid, data, t)
        out.append({"d": str(t.date()), "s": round(v / cap * 100, 3), "b": round(bv / b0 * 100, 3)})
    return out


def position(led, sid):
    b = led[sid]
    if sid in ("U1", "U4"):
        held = [a for a, u in b.get("units", {}).items() if u]
        txt = ", ".join(held) if held else "T-bills (cash)"
        if b.get("pending"):
            txt += " · order pending"
        return txt
    if sid == "C1":
        return "Bitcoin" if b.get("in_btc") else "T-bills (cash)"
    if sid == "G2":
        return "80% Nifty / 20% gold"
    return "25% each, rebalanced every January"


def health_of(led, sid, ser, h_all):
    if sid in h_all:
        h = h_all[sid]
        return h["status"], h["why"]
    dd = min(0.0, min((p["s"] / max(q["s"] for q in ser[:i + 1]) - 1) for i, p in enumerate(ser)))
    ref = STRATS[sid][5]
    if dd < 1.25 * ref:
        return "RED", [f"drawdown {dd:.1%} is beyond the backtest's {ref:.0%}"]
    return "GREEN", [f"drawdown {dd:.1%}, backtest worst about {ref:.0%}"]


def build(data=None) -> Path:
    led = paper.load()
    if not led:
        raise SystemExit("Paper trading not started yet: run `python agent/assistant.py paper` first.")
    if data is None:
        data = paper.download()
    h_all = review.health(led)
    cards = []
    for sid, (name, cur, cap, blabel, expect, _) in STRATS.items():
        if sid not in led:
            continue
        ser = series(led, sid, data)
        status, why = health_of(led, sid, ser, h_all)
        closed = led[sid].get("closed", [])
        value = ser[-1]["s"] / 100 * cap
        cards.append({"id": sid, "name": name, "cur": cur, "value": value, "ret": ser[-1]["s"] / 100 - 1,
                      "bret": ser[-1]["b"] / 100 - 1, "blabel": blabel, "expect": expect, "status": status,
                      "why": why, "position": position(led, sid), "trades": len(closed),
                      "wins": sum(1 for c in closed if c.get("ret", 0) > 0),
                      "since": led[sid].get("start", led["start"]), "paused": bool(led[sid].get("paused")),
                      "watch": sid == "P1", "series": ser})
    for sid, b in led.get("AUTO", {}).items():
        if not b.get("equity"):
            continue
        cap = paper.CAPITAL_INR if b["cls"] == "india" else paper.CAPITAL
        c = data[b["symbol"]].Close if b["symbol"] in data else None
        ser = []
        for row in b["equity"]:
            d, v = row[0], row[1]
            if b.get("kind") == "portfolio":
                bv = row[2] if len(row) > 2 else cap
            else:
                bv = b["bench_units"] * float(c[c.index <= pd.Timestamp(d)].iloc[-1]) if c is not None else cap
            ser.append({"d": d, "s": round(v / cap * 100, 3), "b": round(bv / cap * 100, 3)})
        peak, dd = 0.0, 0.0
        for p_ in ser:
            peak = max(peak, p_["s"])
            dd = min(dd, p_["s"] / peak - 1)
        ref = b["bt_dd"]
        status = "RED" if dd < 1.25 * ref else "GREEN"
        why = [f"drawdown {dd:.1%}, backtest worst {ref:.0%}" + ("; beyond 1.25x the backtest" if status == "RED" else "")]
        closed = b.get("closed", [])
        cards.append({"id": sid, "name": f"{b['template']} · {b['label']}", "cur": "₹" if b["cls"] == "india" else "$",
                      "value": b["value"], "ret": ser[-1]["s"] / 100 - 1, "bret": ser[-1]["b"] / 100 - 1,
                      "blabel": "Equal-weight universe" if b.get("kind") == "portfolio" else "Buy & hold", "expect": f"Automated research pass ({b['template']}); backtest MaxDD {ref:.0%}",
                      "status": status, "why": why,
                      "position": (", ".join(sorted(b.get("weights", {}))) if b.get("kind") == "portfolio"
                                   else b["label"] if b["pos"] else (b.get("alt") or "Cash")),
                      "trades": len(closed), "wins": sum(1 for x in closed if x["ret"] > 0), "since": b["start"],
                      "paused": bool(b.get("paused")), "watch": False, "auto": True, "series": ser})
    STATUS.clear()
    for cd in cards:
        STATUS[cd["id"]] = (cd["status"], cd["why"], cd["paused"])
    trades = []
    for sid in list(STRATS) + list(led.get("AUTO", {})):
        book = led.get(sid) or led.get("AUTO", {}).get(sid) or {}
        for c in book.get("closed", []):
            trades.append({"id": sid, "asset": c.get("asset", sid), "entry": c.get("entry_date", c.get("entry", "")),
                           "exit": c.get("exit_date", c.get("exit", "")), "ret": c.get("ret", 0.0), "pnl": c.get("pnl", 0.0),
                           "review": c.get("review", "")})
    trades.sort(key=lambda r: str(r["exit"]), reverse=True)
    reg = list(csv.DictReader(open(ROOT / "research" / "registry.csv")))
    mistakes = list(csv.DictReader(open(ROOT / "research" / "mistakes.csv")))
    payload = {"updated": datetime.now().strftime("%Y-%m-%d %H:%M"), "cards": cards, "trades": trades[:30],
               "tests": [{k: r[k] for k in ("id", "round", "name", "market", "family", "verdict", "status", "key_result")} for r in reg],
               "mistakes": len(mistakes)}
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(TEMPLATE.replace("/*DATA*/null", json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")))
    return OUT


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Trading Research Agent: Dashboard</title>
<style>
.viz-root{color-scheme:light;--bg:#f6f6f4;--surface-1:#ffffff;--border:#e4e4e0;--grid:#ececea;--text-primary:#191919;--text-secondary:#666666;
 --series-1:#257de0;--bench:#8a8a8a;--good:#0aac23;--good-text:#006c10;--warning:#fbb315;--warning-text:#8a5a00;--critical:#dc3c3d;--critical-text:#b02a2b;--neutral:#efefef}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])) .viz-root{color-scheme:dark;--bg:#111111;--surface-1:#191919;--border:#2c2c2c;--grid:#262626;
 --text-primary:#efefef;--text-secondary:#9c9c9c;--series-1:#338ced;--bench:#8f8f8f;--good-text:#0aac23;--warning-text:#fbb315;--critical-text:#eb6263;--neutral:#383838}}
:root[data-theme="dark"] .viz-root{color-scheme:dark;--bg:#111111;--surface-1:#191919;--border:#2c2c2c;--grid:#262626;--text-primary:#efefef;--text-secondary:#9c9c9c;
 --series-1:#338ced;--bench:#8f8f8f;--good-text:#0aac23;--warning-text:#fbb315;--critical-text:#eb6263;--neutral:#383838}
*{box-sizing:border-box}body{margin:0}
.viz-root{background:var(--bg);color:var(--text-primary);font:14px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;min-height:100vh;padding:28px 20px 48px}
.wrap{max-width:1180px;margin:0 auto}
header{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:12px;margin-bottom:20px}
h1{font-size:24px;margin:0 0 4px;letter-spacing:-.01em}h2{font-size:17px;margin:34px 0 12px}
.sub{color:var(--text-secondary);font-size:13px}
.note{background:var(--surface-1);border:1px solid var(--border);border-radius:10px;padding:10px 14px;color:var(--text-secondary);font-size:13px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px}
.kpi{background:var(--surface-1);border:1px solid var(--border);border-radius:12px;padding:14px 16px}
.kpi .v{font-size:28px;font-weight:650;letter-spacing:-.02em;font-variant-numeric:tabular-nums}.kpi .l{color:var(--text-secondary);font-size:12.5px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(350px,100%),1fr));gap:14px}
.card{background:var(--surface-1);border:1px solid var(--border);border-radius:12px;padding:16px;display:flex;flex-direction:column;gap:10px}
.card .top{display:flex;justify-content:space-between;align-items:flex-start;gap:8px}
.card .id{font-size:12px;color:var(--text-secondary);font-weight:600;letter-spacing:.04em}.card .nm{font-weight:620;font-size:15px}
.big{font-size:22px;font-weight:650;font-variant-numeric:tabular-nums}
.cmp{display:flex;gap:16px;font-size:13px;color:var(--text-secondary);font-variant-numeric:tabular-nums}.cmp b{color:var(--text-primary);font-weight:600}
.badge{display:inline-flex;align-items:center;gap:5px;font-size:12px;font-weight:600;padding:3px 9px;border-radius:999px;border:1px solid var(--border);white-space:nowrap}
.badge i{width:8px;height:8px;border-radius:50%;display:inline-block}
.b-GREEN{color:var(--good-text)}.b-GREEN i{background:var(--good)}.b-AMBER{color:var(--warning-text)}.b-AMBER i{background:var(--warning)}
.b-RED{color:var(--critical-text)}.b-RED i{background:var(--critical)}
.b-PASS{color:var(--good-text)}.b-PASS i{background:var(--good)}.b-WATCH{color:var(--warning-text)}.b-WATCH i{background:var(--warning)}
.b-FAIL{color:var(--text-secondary)}.b-FAIL i{background:var(--bench)}
.chart{position:relative;height:150px}.chart svg{width:100%;height:100%;display:block;overflow:visible}
.empty{height:150px;display:flex;align-items:center;justify-content:center;text-align:center;color:var(--text-secondary);font-size:13px;border:1px dashed var(--border);border-radius:8px;padding:0 20px}
.meta{font-size:12.5px;color:var(--text-secondary);display:grid;gap:3px}.meta span b{color:var(--text-primary);font-weight:560}
.tip{position:absolute;pointer-events:none;background:var(--surface-1);border:1px solid var(--border);border-radius:8px;padding:6px 9px;font-size:12px;
 box-shadow:0 4px 14px rgba(0,0,0,.12);white-space:nowrap;opacity:0;transition:opacity .08s;font-variant-numeric:tabular-nums;z-index:2}
.key{display:flex;gap:14px;font-size:12px;color:var(--text-secondary)}.key span{display:inline-flex;align-items:center;gap:6px}
.sw{width:16px;height:0;border-top:2px solid var(--series-1)}.sw.b{border-top:2px dashed var(--bench)}
table{width:100%;border-collapse:collapse;background:var(--surface-1);border:1px solid var(--border);border-radius:12px;overflow:hidden;font-size:13px}
th,td{text-align:left;padding:8px 12px;border-bottom:1px solid var(--grid);vertical-align:top}th{font-size:12px;color:var(--text-secondary);font-weight:600;background:var(--surface-1)}
tr:last-child td{border-bottom:0}td.num{font-variant-numeric:tabular-nums;white-space:nowrap}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px}
.filters button{font:inherit;font-size:12.5px;padding:5px 12px;border-radius:999px;border:1px solid var(--border);background:var(--surface-1);color:var(--text-primary);cursor:pointer}
.filters button[aria-pressed="true"]{background:var(--text-primary);color:var(--surface-1);border-color:var(--text-primary)}
.fam{display:grid;gap:8px;background:var(--surface-1);border:1px solid var(--border);border-radius:12px;padding:16px}
.famrow{display:grid;grid-template-columns:140px 1fr 60px;gap:10px;align-items:center;font-size:13px}
.bar{display:flex;gap:2px;height:16px}.bar div{height:100%}.bar .p{background:var(--series-1);border-radius:4px 0 0 4px}.bar .f{background:var(--neutral);border-radius:0 4px 4px 0}
.bar .p:last-child{border-radius:4px}.bar .f:first-child{border-radius:4px}
.scroll{overflow-x:auto;border-radius:12px}.scroll table{min-width:640px}
@media (max-width:600px){.viz-root{padding:18px 12px 36px}.kpi .v{font-size:24px}.famrow{grid-template-columns:110px 1fr 44px}}
footer{margin-top:36px;color:var(--text-secondary);font-size:12.5px}
a{color:var(--series-1)}
</style>
</head>
<body>
<div class="viz-root"><div class="wrap">
<header>
  <div><h1>Trading Research Agent</h1><div class="sub">Paper trading with virtual money · research scoreboard · <a href="live.html">live practice floor</a> · <span id="upd"></span></div></div>
  <div class="note">Research and learning project. No real orders. Not financial advice.</div>
</header>
<section class="kpis" id="kpis"></section>
<h2>Paper trading</h2>
<div class="key"><span><i class="sw"></i>Strategy</span><span><i class="sw b"></i>Benchmark</span><span>Both start at 100</span></div>
<div style="height:10px"></div>
<section class="grid" id="cards"></section>
<h2>Booked trades</h2>
<div id="trades" class="scroll"></div>
<h2>Research scoreboard</h2>
<div class="fam" id="fam"></div>
<div style="height:14px"></div>
<div class="filters" id="filters"></div>
<div id="tests" class="scroll"></div>
<footer>Rules for every test are written before the run, each test runs once, and 2022+ is a hold-out. Source: <a href="https://github.com/Coderlakshaya/trading-agent">github.com/Coderlakshaya/trading-agent</a>. Why strategies pass or fail: <a href="https://github.com/Coderlakshaya/trading-agent/blob/main/research/WHY_REPORT.md">daily why report</a>.</footer>
</div></div>
<script>
const D = /*DATA*/null;
const $ = s => document.querySelector(s), esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const pct = (x, d=1) => (x >= 0 ? "+" : "−") + Math.abs(x * 100).toFixed(d) + "%";
const money = (cur, v) => cur + Math.round(v).toLocaleString(cur === "₹" ? "en-IN" : "en-US");
const badge = (k, label) => `<span class="badge b-${k}"><i></i>${esc(label || k)}</span>`;
$("#upd").textContent = "updated " + D.updated;

const pass = D.tests.filter(t => t.verdict === "PASS").length, watch = D.tests.filter(t => t.status.startsWith("watch")).length;
const kpi = (v, l) => `<div class="kpi"><div class="v">${v}</div><div class="l">${l}</div></div>`;
$("#kpis").innerHTML = kpi(D.cards.length, "strategies in paper trading") + kpi(D.trades.length, "trades booked so far")
  + kpi(D.tests.length, "pre-registered tests") + kpi(`${pass}<span style="font-size:15px;color:var(--text-secondary)"> / ${D.tests.length}</span>`, "tests passed")
  + kpi(watch, "on the watch list") + kpi(D.mistakes, "process mistakes logged");

function chart(el, ser) {
  if (ser.length < 2) { el.outerHTML = `<div class="empty">The chart starts after the first trading days.<br>Started ${esc(ser[0].d)}.</div>`; return; }
  const W = el.clientWidth || 320, H = 150, L = 34, R = 8, T = 8, B = 20;
  const vals = ser.flatMap(p => [p.s, p.b]); let lo = Math.min(...vals), hi = Math.max(...vals);
  const pad = Math.max((hi - lo) * 0.12, 0.3); lo -= pad; hi += pad;
  const x = i => L + i / (ser.length - 1) * (W - L - R), y = v => T + (hi - v) / (hi - lo) * (H - T - B);
  const ticks = [lo + (hi - lo) * 0.15, (lo + hi) / 2, hi - (hi - lo) * 0.15];
  const path = k => ser.map((p, i) => (i ? "L" : "M") + x(i).toFixed(1) + " " + y(p[k]).toFixed(1)).join(" ");
  let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Strategy vs benchmark, indexed to 100">`;
  ticks.forEach(t => s += `<line x1="${L}" x2="${W - R}" y1="${y(t)}" y2="${y(t)}" stroke="var(--grid)"/><text x="${L - 6}" y="${y(t) + 4}" text-anchor="end" font-size="10.5" fill="var(--text-secondary)">${t.toFixed(1)}</text>`);
  s += `<text x="${L}" y="${H - 4}" font-size="10.5" fill="var(--text-secondary)">${esc(ser[0].d)}</text><text x="${W - R}" y="${H - 4}" text-anchor="end" font-size="10.5" fill="var(--text-secondary)">${esc(ser[ser.length - 1].d)}</text>`;
  s += `<path d="${path("b")}" fill="none" stroke="var(--bench)" stroke-width="2" stroke-dasharray="5 4" stroke-linejoin="round"/>`;
  s += `<path d="${path("s")}" fill="none" stroke="var(--series-1)" stroke-width="2" stroke-linejoin="round"/>`;
  s += `<line id="xh" y1="${T}" y2="${H - B}" stroke="var(--text-secondary)" stroke-width="1" opacity="0"/><circle id="ds" r="4" fill="var(--series-1)" stroke="var(--surface-1)" stroke-width="2" opacity="0"/><circle id="db" r="4" fill="var(--bench)" stroke="var(--surface-1)" stroke-width="2" opacity="0"/>`;
  s += `<rect x="${L}" y="0" width="${W - L - R}" height="${H}" fill="transparent"/></svg><div class="tip"></div>`;
  el.innerHTML = s;
  const svg = el.querySelector("svg"), tip = el.querySelector(".tip"), xh = svg.querySelector("#xh"), ds = svg.querySelector("#ds"), db = svg.querySelector("#db");
  const show = on => [xh, ds, db, tip].forEach(n => n.style.opacity = on ? 1 : 0);
  svg.addEventListener("pointermove", e => {
    const r = svg.getBoundingClientRect(), px = (e.clientX - r.left) * W / r.width;
    const i = Math.max(0, Math.min(ser.length - 1, Math.round((px - L) / (W - L - R) * (ser.length - 1)))), p = ser[i];
    xh.setAttribute("x1", x(i)); xh.setAttribute("x2", x(i)); ds.setAttribute("cx", x(i)); ds.setAttribute("cy", y(p.s)); db.setAttribute("cx", x(i)); db.setAttribute("cy", y(p.b));
    tip.innerHTML = `<b>${esc(p.d)}</b><br>Strategy ${p.s.toFixed(2)}<br>Benchmark ${p.b.toFixed(2)}`;
    const tx = x(i) / W * r.width; tip.style.left = Math.min(Math.max(tx + 10, 0), r.width - 130) + "px"; tip.style.top = "4px"; show(true);
  });
  svg.addEventListener("pointerleave", () => show(false));
}

$("#cards").innerHTML = D.cards.map((c, n) => `
 <article class="card">
  <div class="top"><div><div class="id">${esc(c.id)}${c.watch ? " · WATCH LIST" : ""}${c.auto ? " · AUTOMATED" : ""}${c.paused ? " · PAUSED" : ""}</div><div class="nm">${esc(c.name)}</div></div>${badge(c.status)}</div>
  <div><div class="big">${money(c.cur, c.value)}</div>
   <div class="cmp"><span>Strategy <b>${pct(c.ret, 2)}</b></span><span>${esc(c.blabel)} <b>${pct(c.bret, 2)}</b></span></div></div>
  <div class="chart" id="ch${n}"></div>
  <div class="meta"><span>Now: <b>${esc(c.position)}</b></span><span>Booked trades: <b>${c.trades}</b>${c.trades ? ` (${c.wins} wins)` : ""} · since ${esc(c.since)}</span>
   <span>Backtest: ${esc(c.expect)}</span>${c.why.length ? `<span>${esc(c.why[0])}</span>` : ""}</div>
 </article>`).join("");
D.cards.forEach((c, n) => chart($("#ch" + n), c.series));

$("#trades").innerHTML = D.trades.length ? `<table><thead><tr><th>Strategy</th><th>Asset</th><th>Entry</th><th>Exit</th><th>Return</th><th>P&amp;L</th><th>Review</th></tr></thead><tbody>${
  D.trades.map(t => `<tr><td>${esc(t.id)}</td><td>${esc(t.asset)}</td><td class="num">${esc(t.entry)}</td><td class="num">${esc(t.exit)}</td><td class="num">${pct(t.ret, 2)}</td><td class="num">${t.pnl >= 0 ? "+" : "−"}$${Math.abs(Math.round(t.pnl)).toLocaleString()}</td><td>${esc(t.review)}</td></tr>`).join("")}</tbody></table>`
  : `<div class="note">No trades booked yet. These strategies trade slowly (a few times a month), so the first bookings usually appear within a few weeks.</div>`;

const fams = {}; D.tests.forEach(t => { const f = fams[t.family] ||= {p: 0, n: 0}; f.n++; if (t.verdict === "PASS") f.p++; });
const maxN = Math.max(...Object.values(fams).map(f => f.n));
$("#fam").innerHTML = `<div class="key"><span><i class="sw" style="border-top-width:8px"></i>Passed</span><span><i class="sw" style="border-top:8px solid var(--neutral)"></i>Failed</span><span>Tests by strategy family</span></div>` +
  Object.entries(fams).sort((a, b) => b[1].n - a[1].n).map(([k, f]) => `<div class="famrow" title="${esc(k)}: ${f.p} of ${f.n} passed"><span>${esc(k)}</span>
   <div class="bar" style="width:${f.n / maxN * 100}%">${f.p ? `<div class="p" style="flex:${f.p}"></div>` : ""}${f.n - f.p ? `<div class="f" style="flex:${f.n - f.p}"></div>` : ""}</div><span class="num">${f.p} / ${f.n}</span></div>`).join("");

const kind = t => t.verdict === "PASS" ? "PASS" : (t.status.startsWith("watch") ? "WATCH" : "FAIL");
let filt = "All";
function renderTests() {
  const rows = D.tests.filter(t => filt === "All" || kind(t) === filt.toUpperCase());
  $("#filters").innerHTML = ["All", "Pass", "Watch", "Fail"].map(f => `<button aria-pressed="${f === filt}" data-f="${f}">${f}</button>`).join("");
  $("#tests").innerHTML = `<table><thead><tr><th>ID</th><th>Round</th><th>Strategy</th><th>Market</th><th>Result</th><th>Key numbers</th></tr></thead><tbody>${
    rows.map(t => `<tr><td><b>${esc(t.id)}</b></td><td class="num">${esc(t.round)}</td><td>${esc(t.name)}</td><td>${esc(t.market)}</td><td>${badge(kind(t), kind(t) === "WATCH" ? "Watch" : t.verdict === "PASS" ? (t.status.includes("fragile") ? "Pass (fragile)" : "Pass") : "Fail")}</td><td>${esc(t.key_result)}</td></tr>`).join("")}</tbody></table>`;
  document.querySelectorAll("#filters button").forEach(b => b.onclick = () => { filt = b.dataset.f; renderTests(); });
}
renderTests();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    print("written", build())
