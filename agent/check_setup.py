"""Setup checker: verifies keys, Telegram, Claude and market data WITHOUT printing any secret.
Run via ./check_setup.sh (which loads .env)."""
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ok_all = True


def line(ok, msg):
    global ok_all
    ok_all &= bool(ok)
    print(("  OK   " if ok else "  FIX  ") + msg)


def tg(method, token, payload=None):
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/{method}",
                                 data=json.dumps(payload or {}).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())


print("Checking setup...")
key, token, chat = (os.environ.get(k, "").strip() for k in ("ANTHROPIC_API_KEY", "TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID"))

# 1 Telegram
if not token:
    line(False, "TELEGRAM_BOT_TOKEN is empty: create a bot with @BotFather (/newbot) and paste the token into .env")
else:
    try:
        me = tg("getMe", token)["result"]
        line(True, f"Telegram bot found: @{me['username']}")
        if not chat:
            ups = tg("getUpdates", token).get("result", [])
            chats = {str(u["message"]["chat"]["id"]): u["message"]["chat"].get("first_name", "")
                     for u in ups if "message" in u}
            if chats:
                for cid, name in chats.items():
                    print(f"       -> chat id {cid} ({name}). Put it in .env as TELEGRAM_CHAT_ID={cid}")
            line(False, "TELEGRAM_CHAT_ID is empty" + ("" if chats else
                 f": open Telegram, send any message to @{me['username']}, then run this again"))
        else:
            tg("sendMessage", token, {"chat_id": chat, "text": "Setup check: your trading assistant can reach you."})
            line(True, "test message sent to your Telegram chat")
    except Exception as e:
        line(False, f"Telegram rejected the token or is unreachable ({type(e).__name__}); re-copy it from @BotFather")

# 2 Claude
if not key:
    line(False, "ANTHROPIC_API_KEY is empty (only needed for /check and TradingView analysis; paper trading works without it)")
else:
    try:
        import anthropic
        model = os.environ.get("AGENT_MODEL", "claude-sonnet-5-5")
        anthropic.Anthropic(api_key=key).messages.create(model=model, max_tokens=5,
                                                         messages=[{"role": "user", "content": "ping"}])
        line(True, f"Claude API key works (model {model})")
    except Exception as e:
        line(False, f"Claude API call failed ({type(e).__name__}); check the key and billing in the Anthropic console")

# 3 Market data
try:
    import yfinance as yf
    d = yf.download("SPY", period="5d", progress=False, auto_adjust=True)
    line(len(d) > 0, f"market data reachable (SPY last bar {d.index[-1].date()})" if len(d) else "no market data returned")
except Exception as e:
    line(False, f"market data download failed ({type(e).__name__})")

# 4 Files
line((ROOT / "journal" / "paper_ledger.json").exists(), "paper ledger present")
pj = ROOT / "portfolio.json"
print(("  OK   " if pj.exists() else "  NOTE ") + ("portfolio.json present" if pj.exists() else
      "no portfolio.json yet: portfolio alerts are off until you copy portfolio.example.json and add your own funds"))

print("\nAll set. Start with ./run.sh" if ok_all else "\nFix the items marked FIX, then run ./check_setup.sh again.")
sys.exit(0 if ok_all else 1)
