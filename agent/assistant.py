"""Portfolio assistant: SIP and rebalance guidance, drawdown nudges, and a rule checker.

It NEVER places orders. It tells you what your own plan says to do; you act.

CLI:
  python agent/assistant.py find nifty 50 index      # look up AMFI scheme codes
  python agent/assistant.py status                   # allocation, drift, drawdown
  python agent/assistant.py sip [amount]             # how to split this month's SIP
  python agent/assistant.py check "buy bank nifty calls before RBI policy"
  python agent/assistant.py units 1 523.41           # set units held for fund #1
  python agent/assistant.py paper [YYYY-MM-DD]       # update/start paper trading (U1 U4 C1 G2 D2 P1)
  python agent/assistant.py trades | report          # booked trades / health report vs backtest
  python agent/assistant.py dashboard                # rebuild dashboard/index.html
  python agent/assistant.py serve                    # Telegram bot + daily check
Telegram: /trade <sym> buy [capital] [risk%] /bought /sold /review   (Trade Co-pilot)
          /goal <target> <years> [have] /harvest   (investor autopilot)
          /floor [market | report | news | ipo | sectors | pause <market> | resume <market>]   (live practice floor)
          /agents /signals /paper /trades /report /pause <id> /resume <id>   (id: U1 U4 C1 G2 D2 P1)
          /status /sip /rebalance /check <idea> /units <n> <units> /help
"""
import json
import sys
import threading
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
import portfolio as pf  # noqa: E402

ROOT = pf.ROOT
STATE = ROOT / "journal" / "assistant_state.json"
IST = ZoneInfo("Asia/Kolkata")
MODEL = __import__("os").environ.get("AGENT_MODEL", "claude-sonnet-5-5")
CHECK_KNOWLEDGE = ["00_verified_research.md", "02_risk_and_position_sizing.md", "09_india_rules_and_broker.md",
                   "10_warren_buffett.md", "11_lessons_from_our_backtests.md"]


def inr(x: float) -> str:
    return f"₹{x:,.0f}"


# ---------- messages ---------------------------------------------------------------------
def status_text(cfg, navs) -> str:
    s = pf.snapshot(cfg, navs)
    dd = pf.record_and_drawdown(s["total"]) if s["total"] else {"drawdown": 0, "peak": 0}
    lines = [f"Portfolio {inr(s['total'])} (peak {inr(dd['peak'])}, {dd['drawdown']:+.1%} from peak)"]
    for i, r in enumerate(s["rows"], 1):
        flag = "  ⚠" if abs(r["drift"]) > cfg["rebalance_band"] else ""
        lines.append(f"{i}. {r['label']}: {inr(r['value'])}  {r['weight']:.0%} vs target {r['target']:.0%}{flag}")
    lines.append(f"NAV date: {s['rows'][0]['nav_date']}")
    return "\n".join(lines)


def sip_text(cfg, navs, amount=None) -> str:
    amount = amount or cfg["sip"]["amount"]
    s = pf.snapshot(cfg, navs)
    split = pf.sip_split(s, amount)
    body = "\n".join(f"  {lbl}: {inr(a)}" for lbl, a in split if a > 0)
    return f"SIP of {inr(amount)}: split to move toward your targets (no selling needed):\n{body}"


def rebalance_text(cfg, navs) -> str:
    s = pf.snapshot(cfg, navs)
    plan = pf.rebalance_plan(s, cfg["rebalance_band"])
    if not plan:
        return f"No rebalance needed: every fund is within ±{cfg['rebalance_band']:.0%} of target."
    lines = [f"Drift beyond ±{cfg['rebalance_band']:.0%}. Trades to return to target:"]
    lines += [f"  {'BUY ' if a > 0 else 'SELL'} {lbl}: {inr(abs(a))}" for lbl, a in plan if abs(a) >= 100]
    lines.append("Prefer fixing it with the next SIPs first (/sip). Selling can trigger capital-gains tax and "
                 "exit loads; check both before you sell.")
    return "\n".join(lines)


def drawdown_nudge(dd: float) -> str:
    return (f"Your portfolio is {dd:.0%} below its peak. This is normal: the Nifty fell 38% in 2020 and "
            "recovered. Your plan says: keep the SIP running, don't sell in fear, and rebalance into the "
            "fallen fund if it's below target. Buffett's 2013 letter: never sell when the news is bad and "
            "stocks are well off their highs; a climate of fear is your friend.")


def check_idea(cfg, idea: str, navs=None) -> str:
    import anthropic
    kdir = ROOT / "knowledge"
    knowledge = "\n\n".join(f"=== {n} ===\n{(kdir / n).read_text()}" for n in CHECK_KNOWLEDGE if (kdir / n).exists())
    port = status_text(cfg, navs) if navs else "(portfolio not loaded)"
    rules = "\n".join(f"- {r}" for r in cfg["my_rules"])
    prompt = (f"MY RULES (written by me when calm):\n{rules}\n\nMY PORTFOLIO:\n{port}\n\nKNOWLEDGE:\n{knowledge}\n\n"
              f"IDEA I'M CONSIDERING:\n{idea}\n\n"
              "Act as my rules guard, not a cheerleader and not a financial advisor. Reply in under 150 words:\n"
              "VERDICT: ALIGNED | BREAKS MY RULES | UNTESTED, NEEDS A BACKTEST\n"
              "WHICH RULES: (quote the specific rules it touches)\n"
              "EVIDENCE: (1-2 points from the knowledge, e.g. base rates, our failed backtests)\n"
              "IF I STILL WANT TO: (the smallest, rule-compliant way, e.g. max size, paper-trade first)")
    msg = anthropic.Anthropic().messages.create(model=MODEL, max_tokens=600,
                                                messages=[{"role": "user", "content": prompt}])
    return msg.content[0].text.strip()


def set_units(n: int, units: float, path: Path = pf.CONFIG) -> str:
    cfg = json.loads(path.read_text())
    cfg["funds"][n - 1]["units"] = units
    path.write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
    return f"Updated {cfg['funds'][n - 1]['label']}: {units} units."


CLOUD = __import__("os").environ.get("DAILY_IN_CLOUD", "0") == "1"


def sync_from_cloud():
    """In cloud mode GitHub Actions owns the ledger: take its latest copy before answering a command."""
    if not CLOUD:
        return
    import subprocess
    try:
        subprocess.run(["git", "fetch", "-q", "origin", "main"], cwd=ROOT, timeout=60, check=True)
        subprocess.run(["git", "checkout", "origin/main", "--", "journal/paper_ledger.json",
                        "journal/backtest_reference.json", "dashboard/index.html", "journal/SIGNALS.md"], cwd=ROOT, timeout=60, check=True)
    except Exception as e:
        print("could not sync from GitHub:", e)


def paper_run(start=None):
    """Download data, make sure the backtest reference exists, process new bars. Returns (data, events)."""
    import paper
    import review
    data = paper.download()
    if review.load_ref() is None:
        review.build_reference(data)
    events = paper.update(data, start)
    return data, events


def paper_text(start=None) -> str:
    import paper
    data, events = paper_run(start)
    return "\n".join(events + [paper.status(data)])


def report_text() -> str:
    import review
    data, events = paper_run()
    review.write_lessons()
    return "\n".join(events + [review.report_text(data)])


# ---------- daily job --------------------------------------------------------------------
def load_state() -> dict:
    return json.loads(STATE.read_text()) if STATE.exists() else {}


def save_state(st: dict):
    STATE.parent.mkdir(exist_ok=True)
    STATE.write_text(json.dumps(st))


def daily_messages(cfg, navs, today, state) -> list:
    """Decide which nudges to send today. Pure function of inputs + state (mutates state)."""
    msgs = []
    s = pf.snapshot(cfg, navs)
    if not s["total"]:
        return ["Set your holdings first: /units <n> <units> (see /status for fund numbers)."]
    dd = pf.record_and_drawdown(s["total"])["drawdown"]
    if today.day == cfg["sip"]["day_of_month"] and state.get("sip_sent") != today.isoformat():
        msgs.append("SIP day. " + sip_text(cfg, navs))
        state["sip_sent"] = today.isoformat()
    if pf.rebalance_plan(s, cfg["rebalance_band"]):
        last = state.get("rebalance_sent")
        if not last or (today - datetime.fromisoformat(last).date()).days >= 30:
            msgs.append(rebalance_text(cfg, navs))
            state["rebalance_sent"] = today.isoformat()
    hit = [t for t in cfg["drawdown_alerts"] if -dd >= t]
    level, prev = (max(hit) if hit else 0), state.get("dd_level", 0)
    if level > prev:                      # alert once per new, deeper threshold
        msgs.append(drawdown_nudge(-dd))
    state["dd_level"] = 0 if dd > -0.02 else max(prev, level)   # re-arm only near a new peak
    return msgs


# ---------- telegram ---------------------------------------------------------------------
def handle(text: str, cfg_loader) -> str:
    cmd, _, arg = text.strip().partition(" ")
    if cmd in ("/paper", "/trades", "/report", "/pause", "/resume", "/signals"):
        sync_from_cloud()
    if cmd == "/signals":
        import signal_sheet
        return signal_sheet.latest_text()
    if cmd == "/paper":
        return paper_text()
    if cmd == "/trades":
        import paper
        return paper.trades_text(int(arg) if arg.strip().isdigit() else 10)
    if cmd == "/report":
        return report_text()
    if cmd in ("/pause", "/resume"):
        import paper
        if not arg.strip():
            return f"Usage: {cmd} U1 (or U4, C1, G2, D2, P1)"
        msg = paper.set_paused(arg.strip(), cmd == "/pause")
        if CLOUD:                                    # the cloud job must see it too
            import publish
            msg += "\n" + publish.publish()
        return msg
    if cmd in ("/trade", "/bought", "/sold", "/review"):      # Trade Co-pilot (journal stays on this computer)
        import copilot
        if cmd == "/trade":
            p = arg.split()
            if not p:
                return "Usage: /trade SYMBOL buy|sell [capital] [risk%]   e.g. /trade TATAMOTORS buy 100000 1"
            try:
                return copilot.check(p[0], p[1] if len(p) > 1 else "buy", float(p[2]) if len(p) > 2 else 100_000,
                                     float(p[3]) / 100 if len(p) > 3 else 0.01)
            except Exception as e:
                return f"Trade check failed: {e}"
        return {"/bought": copilot.bought, "/sold": copilot.sold}.get(cmd, lambda _: copilot.review())(arg)
    if cmd == "/agents":                                      # orchestrator, idea agent and market desks
        if CLOUD:                                             # the research files live on GitHub
            import subprocess
            subprocess.run(["git", "fetch", "-q", "origin", "main"], cwd=ROOT, timeout=60, check=False)
            subprocess.run(["git", "checkout", "origin/main", "--", "research"], cwd=ROOT, timeout=60, check=False)
        sys.path.insert(0, str(ROOT / "backtest"))
        import swarm
        return swarm.status_text()
    if cmd == "/floor":                                       # orchestrator of the live practice floor
        import live_floor
        if CLOUD:
            live_floor.use_cloud_copy()
        return live_floor.Floor().text(arg)
    if cmd == "/goal":                                        # investor autopilot (no portfolio.json needed)
        import autopilot
        return autopilot.goal_text(arg)
    if cmd in ("/help", "/start"):
        return __doc__.split("Telegram:")[1].strip()
    if not pf.CONFIG.exists():
        return ("No portfolio.json yet: copy portfolio.example.json to portfolio.json and put in your own funds. "
                "/paper works already.")
    cfg = cfg_loader()
    if cmd == "/check":
        return check_idea(cfg, arg, pf.fetch_navs()) if arg else "Usage: /check <the trade or idea>"
    if cmd == "/units":
        try:
            n, u = arg.split()
            return set_units(int(n), float(u))
        except ValueError:
            return "Usage: /units <fund number> <units>"
    if cmd == "/paper":
        return paper_text()
    navs = pf.fetch_navs()
    if cmd == "/status":
        return status_text(cfg, navs)
    if cmd == "/sip":
        return sip_text(cfg, navs, float(arg) if arg else None)
    if cmd == "/rebalance":
        return rebalance_text(cfg, navs)
    if cmd == "/harvest":
        import autopilot
        return autopilot.harvest_text(cfg, navs)
    return __doc__.split("Telegram:")[1].strip()


def _chunks(lines, limit=3800):
    """Telegram messages are capped at 4096 characters."""
    out, cur = [], ""
    for ln in lines:
        if cur and len(cur) + len(ln) + 1 > limit:
            out.append(cur)
            cur = ""
        cur = f"{cur}\n{ln}" if cur else ln
    return out + ([cur] if cur else [])


def serve():
    import telegram_bot as tg
    stop = threading.Event()

    def poll():
        offset = 0
        while not stop.is_set():
            try:
                res = tg._call("getUpdates", {"offset": offset, "timeout": 25, "allowed_updates": ["message"]})
            except Exception:
                stop.wait(5)
                continue
            for u in res.get("result", []):
                offset = u["update_id"] + 1
                m = u.get("message") or {}
                if str(m.get("chat", {}).get("id")) == tg.CHAT_ID and m.get("text", "").startswith("/"):
                    try:
                        tg._call("sendMessage", {"chat_id": tg.CHAT_ID, "text": handle(m["text"], pf.load_config)})
                    except Exception as e:  # keep the bot alive
                        tg._call("sendMessage", {"chat_id": tg.CHAT_ID, "text": f"Error: {e}"})

    threading.Thread(target=poll, daemon=True).start()
    print("assistant running; Ctrl+C to stop" + (" (cloud mode: the daily update runs on GitHub Actions)" if CLOUD else ""))
    while True:
        cfg = pf.load_config() if pf.CONFIG.exists() else None
        now = datetime.now(IST)
        st = load_state()
        check_time = cfg["daily_check_time_ist"] if cfg else "18:30"
        if now.strftime("%H:%M") >= check_time and st.get("last_daily") != now.date().isoformat():
            try:
                if cfg:                                   # portfolio nudges only once portfolio.json exists
                    for msg in daily_messages(cfg, pf.fetch_navs(max_age_hours=1), now.date(), st):
                        tg._call("sendMessage", {"chat_id": tg.CHAT_ID, "text": msg})
                try:
                    import paper
                    if paper.load() and not CLOUD:       # in cloud mode GitHub Actions does this
                        data, evs = paper_run()
                        try:
                            import dashboard
                            dashboard.build(data)          # refresh dashboard/index.html
                        except Exception as e:
                            print("dashboard build failed:", e)
                        try:
                            import publish
                            print(publish.publish())         # push ledger + dashboard to GitHub
                        except Exception as e:
                            print("auto-publish failed:", e)
                        for chunk in _chunks(evs):
                            tg._call("sendMessage", {"chat_id": tg.CHAT_ID, "text": chunk})
                        if now.weekday() == 6:           # Sunday: weekly report + lessons for the analyst
                            tg._call("sendMessage", {"chat_id": tg.CHAT_ID, "text": report_text()})
                except Exception as e:
                    print("paper update failed:", e)
                st["last_daily"] = now.date().isoformat()
                save_state(st)
            except Exception as e:
                print("daily check failed:", e)
        stop.wait(60)


def main(argv):
    if not argv:
        print(__doc__)
        return
    cmd, rest = argv[0], argv[1:]
    if cmd == "find":
        for row in pf.find_funds(" ".join(rest), pf.fetch_navs())[:25]:
            print(" | ".join(map(str, row)))
    elif cmd == "status":
        print(status_text(pf.load_config(), pf.fetch_navs()))
    elif cmd == "sip":
        print(sip_text(pf.load_config(), pf.fetch_navs(), float(rest[0]) if rest else None))
    elif cmd == "rebalance":
        print(rebalance_text(pf.load_config(), pf.fetch_navs()))
    elif cmd == "check":
        print(check_idea(pf.load_config(), " ".join(rest), pf.fetch_navs()))
    elif cmd == "units":
        print(set_units(int(rest[0]), float(rest[1])))
    elif cmd == "paper":
        print(paper_text(rest[0] if rest else None))
    elif cmd == "trades":
        import paper
        print(paper.trades_text(int(rest[0]) if rest else 10))
    elif cmd == "report":
        print(report_text())
    elif cmd == "dashboard":
        import dashboard
        data, _ = paper_run()
        print("written", dashboard.build(data))
    elif cmd == "serve":
        serve()
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
