"""Trading analyst agent.

Takes a signal (e.g. from a TradingView webhook), loads the knowledge base,
latest news and learned lessons, asks Claude for a structured decision, then
passes it through a deterministic risk engine. It NEVER places orders.
"""
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = ROOT / "knowledge"
NEWS_CACHE = ROOT / "journal" / "news_cache.json"
JOURNAL = ROOT / "journal" / "trades.jsonl"
MODEL = os.environ.get("AGENT_MODEL", "claude-sonnet-5-5")

# ---- Risk limits (code-enforced, the LLM cannot override these) -------------
RISK = {
    "equity": float(os.environ.get("ACCOUNT_EQUITY", "100000")),
    "risk_per_trade_pct": 0.5,
    "max_risk_per_trade_pct": 1.0,
    "daily_loss_limit_pct": 2.0,
    "min_rr": 1.5,
    "max_open_positions": 3,
}

SYSTEM_PROMPT = """You are a disciplined trading analyst. You do not predict; you evaluate
whether a proposed setup has a favorable, well-defined risk/reward given the
trader's rules, the market regime and the news. You are rewarded for SKIPPING
bad trades as much as for taking good ones. Cash is a position.

You have a KNOWLEDGE BASE distilled from leading trading books and practitioners.
Apply it. Where it conflicts with the signal, the knowledge base wins.
Be honest about uncertainty. Never claim a trade is guaranteed or "sure".

Respond with ONLY a JSON object with these keys:
{
  "decision": "TAKE" | "SKIP",
  "direction": "LONG" | "SHORT" | null,
  "setup_type": "trend_pullback|breakout|range_fade|failed_breakout|other",
  "style": "trend_following|mean_reversion",
  "entry": number, "stop": number, "target": number,
  "confidence": 0-100,
  "regime": "trending|ranging|volatile|unclear",
  "news_risk": "LOW|MEDIUM|HIGH",
  "reasons_for": [str], "reasons_against": [str],
  "what_invalidates": str,
  "knowledge_used": [str]
}"""


def load_knowledge() -> str:
    parts = []
    for p in sorted(KNOWLEDGE_DIR.glob("*.md")):
        parts.append(f"=== {p.name} ===\n{p.read_text()}")
    return "\n\n".join(parts)


def load_news(symbol: str, limit: int = 15) -> str:
    if not NEWS_CACHE.exists():
        return "(no news cache; run agent/ingest_news.py)"
    items = json.loads(NEWS_CACHE.read_text())
    sym = symbol.lower()
    rel = [i for i in items if sym in (i["title"] + i.get("summary", "")).lower()]
    broad = [i for i in items if i not in rel][: limit // 2]
    chosen = (rel[:limit] + broad)[:limit]
    return "\n".join(f"- [{i['source']}] {i['title']}" for i in chosen) or "(none)"


def todays_loss_pct() -> float:
    """Sum of realised R-loss today as % of equity, from the journal."""
    if not JOURNAL.exists():
        return 0.0
    today = time.strftime("%Y-%m-%d")
    loss = 0.0
    for line in JOURNAL.read_text().splitlines():
        t = json.loads(line)
        if t.get("date") == today and t.get("pnl") is not None:
            loss += min(t["pnl"], 0)
    return abs(loss) / RISK["equity"] * 100


def risk_engine(d: dict) -> dict:
    """Deterministic gate + position sizing. Returns the decision with 'blocked_by'."""
    blocked = []
    if d.get("decision") != "TAKE":
        return {**d, "blocked_by": ["agent chose SKIP"], "size": 0}
    try:
        entry, stop, target = float(d["entry"]), float(d["stop"]), float(d["target"])
    except (KeyError, TypeError, ValueError):
        return {**d, "decision": "SKIP", "blocked_by": ["missing entry/stop/target"], "size": 0}

    long = d.get("direction") == "LONG"
    if (long and not stop < entry < target) or (not long and not target < entry < stop):
        blocked.append("stop/entry/target geometry invalid")
    risk_per_unit = abs(entry - stop)
    reward_per_unit = abs(target - entry)
    rr = reward_per_unit / risk_per_unit if risk_per_unit else 0
    if rr < RISK["min_rr"]:
        blocked.append(f"R:R {rr:.2f} < {RISK['min_rr']}")
    if todays_loss_pct() >= RISK["daily_loss_limit_pct"]:
        blocked.append("daily loss limit reached")
    if d.get("news_risk") == "HIGH":
        blocked.append("high news risk")
    if d.get("confidence", 0) < 60:
        blocked.append("confidence < 60")

    risk_budget = RISK["equity"] * RISK["risk_per_trade_pct"] / 100
    size = int(risk_budget // risk_per_unit) if risk_per_unit else 0
    if size < 1:
        blocked.append("position size < 1 unit for risk budget")
    out = {**d, "rr": round(rr, 2), "size": size,
           "max_loss": round(size * risk_per_unit, 2), "blocked_by": blocked}
    if blocked:
        out["decision"] = "SKIP"
    return out


def analyse(signal: dict, client=None) -> dict:
    """signal: {symbol, timeframe, price, indicators:{...}, note}"""
    if client is None:
        import anthropic
        client = anthropic.Anthropic()
    knowledge = load_knowledge()
    news = load_news(signal.get("symbol", ""))
    user = (
        f"KNOWLEDGE BASE:\n{knowledge}\n\n"
        f"LATEST NEWS:\n{news}\n\n"
        f"ACCOUNT RULES: {json.dumps(RISK)}\n\n"
        f"SIGNAL:\n{json.dumps(signal, indent=2)}\n\n"
        "Evaluate this setup and return the JSON object."
    )
    msg = client.messages.create(
        model=MODEL, max_tokens=1500, system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user}],
    )
    text = msg.content[0].text.strip()
    text = text[text.find("{"): text.rfind("}") + 1]
    decision = json.loads(text)
    return risk_engine(decision)


if __name__ == "__main__":
    demo = {
        "symbol": "RELIANCE", "timeframe": "15m", "price": 2950.0,
        "indicators": {"ema20": 2945, "ema50": 2920, "ema200": 2800, "rsi14": 52,
                       "atr14": 18, "volume_vs_avg": 1.6, "daily_trend": "up"},
        "note": "Pullback to 20 EMA, bullish engulfing close",
    }
    sig = json.loads(sys.argv[1]) if len(sys.argv) > 1 else demo
    print(json.dumps(analyse(sig), indent=2))
