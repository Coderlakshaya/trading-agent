"""TradingView webhook -> Claude analyst -> risk engine -> Telegram approve/reject.

Suggestion-only: approving logs your decision; YOU place the order (broker API comes later).
Run:  uvicorn agent.server:app --port 8000   (from the trading-agent folder)
"""
import hmac
import json
import os
import threading
import time
import uuid
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request

from . import agent as brain
from . import telegram_bot as tg

ROOT = Path(__file__).resolve().parent.parent
SUGGESTIONS = ROOT / "journal" / "suggestions.jsonl"
SECRET = os.environ.get("WEBHOOK_SECRET", "")
SIGNAL_TTL = 15 * 60          # drop approvals for suggestions older than 15 min (price moved)
DEDUPE_WINDOW = 5 * 60        # ignore same symbol+direction within 5 min

pending: dict[str, dict] = {}
recent: dict[str, float] = {}
state = {"halted": False}
lock = threading.Lock()
stop_flag = threading.Event()


def log(rec: dict):
    SUGGESTIONS.parent.mkdir(exist_ok=True)
    with SUGGESTIONS.open("a") as f:
        f.write(json.dumps({"ts": time.time(), **rec}) + "\n")


def on_decision(sid: str, action: str):
    if action == "halt":
        state["halted"] = True
        tg.send("Agent HALTED. Restart the server to resume.")
        return
    with lock:
        item = pending.pop(sid, None)
    if not item:
        tg.send(f"ID {sid}: expired or already handled.")
        return
    if action == "approve" and time.time() - item["ts"] > SIGNAL_TTL:
        log({"id": sid, "status": "expired_on_approve", **item["suggestion"]})
        tg.send(f"ID {sid}: too old (>15 min). Re-check the chart before acting.")
        return
    log({"id": sid, "status": action + "d", "symbol": item["symbol"], **item["suggestion"]})
    tg.send(f"ID {sid}: {action}d and logged. "
            + ("Place the order yourself with the stop attached." if action == "approve" else ""))


@asynccontextmanager
async def lifespan(_):
    t = threading.Thread(target=tg.poll, args=(on_decision, stop_flag), daemon=True)
    if tg.TOKEN:
        t.start()
    yield
    stop_flag.set()


app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health():
    return {"ok": True, "halted": state["halted"], "pending": len(pending)}


@app.post("/webhook/tradingview")
async def webhook(request: Request):
    try:
        sig = json.loads((await request.body()).decode() or "{}")
    except json.JSONDecodeError:
        raise HTTPException(400, "body must be JSON")
    if not SECRET or not hmac.compare_digest(str(sig.pop("secret", "")), SECRET):
        raise HTTPException(401, "bad secret")
    if state["halted"]:
        return {"status": "halted"}

    symbol, side = sig.get("symbol", "?"), sig.get("direction", sig.get("side", "?"))
    key = f"{symbol}:{side}"
    now = time.time()
    if now - recent.get(key, 0) < DEDUPE_WINDOW:
        return {"status": "duplicate_ignored"}
    recent[key] = now

    if side == "EXIT":   # exits are never vetoed by the AI: just tell the human
        log({"id": uuid.uuid4().hex[:8], "status": "exit_alert", "symbol": symbol})
        tg.send(f"<b>EXIT {symbol}</b>: exit rule hit ({sig.get('note', '')}). Close the position.")
        return {"status": "exit_notified"}

    result = brain.analyse(sig)
    sid = uuid.uuid4().hex[:8]
    if result["decision"] != "TAKE":
        log({"id": sid, "status": "skipped", "symbol": symbol, **result})
        return {"status": "skipped", "reasons": result.get("blocked_by")}

    with lock:
        pending[sid] = {"ts": now, "symbol": symbol, "suggestion": result}
    tg.send(tg.format_suggestion(sid, result, symbol),
            [{"text": "Approve", "callback_data": f"approve:{sid}"},
             {"text": "Reject", "callback_data": f"reject:{sid}"}])
    return {"status": "sent_for_approval", "id": sid}
