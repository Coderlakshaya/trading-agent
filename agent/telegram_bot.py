"""Minimal Telegram helper (stdlib only): send a message with Approve/Reject buttons
and long-poll for button presses. Only the configured chat id is obeyed."""
import json
import os
import urllib.parse
import urllib.request

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
CHAT_ID = str(os.environ.get("TELEGRAM_CHAT_ID", ""))


def _call(method: str, payload: dict, timeout: int = 35) -> dict:
    url = f"https://api.telegram.org/bot{TOKEN}/{method}"
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def send(text: str, buttons: list | None = None) -> dict:
    payload = {"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML"}
    if buttons:
        payload["reply_markup"] = {"inline_keyboard": [buttons]}
    return _call("sendMessage", payload)


def format_suggestion(sid: str, s: dict, symbol: str) -> str:
    return (
        f"<b>{symbol} — {s['direction']} ({s.get('setup_type')})</b>\n"
        f"Entry {s['entry']}  Stop {s['stop']}  Target {s['target']}\n"
        f"R:R {s['rr']}  Size {s['size']}  Max loss {s['max_loss']}\n"
        f"Confidence {s.get('confidence')}%  Regime {s.get('regime')}  News {s.get('news_risk')}\n\n"
        f"<b>For:</b> " + "; ".join(s.get("reasons_for", [])[:3]) + "\n"
        f"<b>Against:</b> " + "; ".join(s.get("reasons_against", [])[:3]) + "\n"
        f"<b>Invalid if:</b> {s.get('what_invalidates')}\n\n"
        f"<i>ID {sid}. Suggestion only, not advice. You place the order.</i>"
    )


def poll(on_decision, stop_flag):
    """Long-poll updates; call on_decision(sid, 'approve'|'reject') for taps from CHAT_ID."""
    offset = 0
    while not stop_flag.is_set():
        try:
            res = _call("getUpdates", {"offset": offset, "timeout": 25,
                                       "allowed_updates": ["callback_query", "message"]})
        except Exception:
            stop_flag.wait(3)
            continue
        for u in res.get("result", []):
            offset = u["update_id"] + 1
            cq = u.get("callback_query")
            if cq and str(cq["message"]["chat"]["id"]) == CHAT_ID:
                action, _, sid = cq["data"].partition(":")
                if action in ("approve", "reject"):
                    on_decision(sid, action)
                    try:
                        _call("answerCallbackQuery", {"callback_query_id": cq["id"], "text": action})
                    except Exception:
                        pass
            msg = u.get("message")
            if msg and str(msg["chat"]["id"]) == CHAT_ID and msg.get("text", "").strip() == "/halt":
                on_decision("*", "halt")
