"""Portfolio engine: live mutual-fund NAVs (AMFI), allocation drift, SIP split, rebalance plan,
drawdown tracking. Pure logic; no orders are ever placed.

Config: portfolio.json (copy portfolio.example.json). Holdings are units you own per fund.
"""
import csv
import json
import time
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "portfolio.json"
NAV_CACHE = ROOT / "journal" / "nav_cache.json"
HISTORY = ROOT / "journal" / "portfolio_history.csv"
AMFI_URL = "https://portal.amfiindia.com/spages/NAVAll.txt"


# ---------- prices ----------------------------------------------------------------------
def _parse_amfi(text: str) -> dict:
    navs = {}
    for line in text.splitlines():
        p = line.split(";")
        if len(p) >= 8 and p[0].strip().isdigit():
            try:
                navs[p[0].strip()] = {"name": p[3].strip(), "plan": p[4].strip(), "option": p[5].strip(),
                                      "nav": float(p[6]), "date": p[7].strip()}
            except ValueError:
                continue
    return navs


def fetch_navs(max_age_hours: float = 6) -> dict:
    if NAV_CACHE.exists() and time.time() - NAV_CACHE.stat().st_mtime < max_age_hours * 3600:
        return json.loads(NAV_CACHE.read_text())
    req = urllib.request.Request(AMFI_URL, headers={"User-Agent": "portfolio-assistant/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        navs = _parse_amfi(r.read().decode("utf-8", "replace"))
    NAV_CACHE.parent.mkdir(exist_ok=True)
    NAV_CACHE.write_text(json.dumps(navs))
    return navs


def find_funds(query: str, navs: dict, direct_growth_only: bool = True) -> list:
    words = query.lower().split()
    out = []
    for code, f in navs.items():
        text = f"{f['name']} {f['plan']} {f['option']}".lower()
        if all(w in text for w in words):
            if direct_growth_only and not ("direct" in text and "growth" in text):
                continue
            out.append((code, f["name"], f["plan"], f["option"], f["nav"], f["date"]))
    return sorted(out, key=lambda x: x[1])


# ---------- portfolio math ---------------------------------------------------------------
def load_config(path: Path = CONFIG) -> dict:
    cfg = json.loads(path.read_text())
    total = sum(f["target"] for f in cfg["funds"])
    if abs(total - 1) > 1e-6:
        raise ValueError(f"target weights must sum to 1.0, got {total}")
    return cfg


def snapshot(cfg: dict, navs: dict) -> dict:
    rows, total = [], 0.0
    for f in cfg["funds"]:
        nav = navs[f["code"]]["nav"]
        value = f.get("units", 0) * nav
        rows.append({**f, "nav": nav, "nav_date": navs[f["code"]]["date"], "value": value})
        total += value
    for r in rows:
        r["weight"] = r["value"] / total if total else 0.0
        r["drift"] = r["weight"] - r["target"]
    return {"total": total, "rows": rows}


def sip_split(snap: dict, amount: float) -> list:
    """Split new money to move toward target without selling (cash-flow rebalancing)."""
    after = snap["total"] + amount
    gaps = [max(0.0, r["target"] * after - r["value"]) for r in snap["rows"]]
    g = sum(gaps)
    if g >= amount and g > 0:
        alloc = [amount * x / g for x in gaps]
    else:
        rest = amount - g
        alloc = [gap + rest * r["target"] for gap, r in zip(gaps, snap["rows"])]
    return [(r["label"], round(a, -1)) for r, a in zip(snap["rows"], alloc)]


def rebalance_plan(snap: dict, band: float) -> list:
    """Only if some fund drifted beyond the band: trades to return exactly to target."""
    if not any(abs(r["drift"]) > band for r in snap["rows"]):
        return []
    return [(r["label"], round(r["target"] * snap["total"] - r["value"], -2)) for r in snap["rows"]]


def record_and_drawdown(total: float) -> dict:
    HISTORY.parent.mkdir(exist_ok=True)
    rows = []
    if HISTORY.exists():
        rows = list(csv.reader(HISTORY.open()))
    today = date.today().isoformat()
    rows = [r for r in rows if r and r[0] != today] + [[today, f"{total:.2f}"]]
    with HISTORY.open("w", newline="") as fh:
        csv.writer(fh).writerows(rows)
    vals = [float(r[1]) for r in rows]
    peak = max(vals)
    return {"peak": peak, "drawdown": total / peak - 1 if peak else 0.0}
