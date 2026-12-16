"""The daily job, runnable on its own (GitHub Actions runs it at 18:30 IST; see .github/workflows/daily.yml).

1. Update paper trading with the latest prices.
2. Rebuild the dashboard.
3. Send new fills and signals to Telegram (plus the health report and lessons on Sundays).
4. Commit and push the ledger and dashboard (agent/publish.py).

    python agent/daily_job.py            # full run
    python agent/daily_job.py --dry-run  # no Telegram, no push
Telegram is skipped when TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID are not set.
"""
import os
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
import assistant  # noqa: E402
import dashboard  # noqa: E402
import paper  # noqa: E402
import publish  # noqa: E402
import review  # noqa: E402

IST = ZoneInfo("Asia/Kolkata")


def send_all(msgs):
    token, chat = os.environ.get("TELEGRAM_BOT_TOKEN", ""), os.environ.get("TELEGRAM_CHAT_ID", "")
    if not (token and chat):
        print(f"Telegram not configured: {len(msgs)} message(s) not sent")
        return
    import telegram_bot as tg
    tg.TOKEN, tg.CHAT_ID = token, chat
    for m in msgs:
        tg._call("sendMessage", {"chat_id": chat, "text": m})
    print(f"Telegram: sent {len(msgs)} message(s)")


def run(dry_run=False) -> int:
    if not paper.load():
        print("Paper trading not started; nothing to do.")
        return 0
    now = datetime.now(IST)
    today = f"{now:%Y-%m-%d}"
    if os.environ.get("GITHUB_EVENT_NAME") == "schedule" and paper.load().get("last_job") == today:
        print(f"Already ran today ({today} IST); this was a backup schedule. Nothing to do.")
        return 0
    data, events = assistant.paper_run()
    print("\n".join(events) or "no new fills or signals")
    msgs = list(assistant._chunks(events))
    if now.weekday() == 6:                                    # Sunday: health report + lessons file
        review.write_lessons()
        msgs.append(review.report_text(data))
    print("dashboard:", dashboard.build(data).relative_to(paper.ROOT))
    for sid, (status, why, paused) in dashboard.STATUS.items():        # automatic protection, no permission needed
        if status == "RED" and not paused:
            print(paper.set_paused(sid, True))
            msgs.append(f"AUTO-PAUSE {sid}: {why[0] if why else 'RED health'}. It will exit positions but take no new "
                        f"entries. Review it, then /resume {sid} if you want it back.")
    if any(m.startswith("AUTO-PAUSE") for m in msgs):
        dashboard.build(data)                                  # show the pause on the dashboard today
    try:                                                      # what each tested rule says today (not advice)
        import signal_sheet
        msgs.append(signal_sheet.build(data))
    except Exception as e:                                    # descriptive; never block the paper update
        print("signal sheet failed:", e)
    if not msgs and os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch":   # manual run: confirm it works
        msgs.append(f"Cloud check OK ({now:%Y-%m-%d %H:%M} IST): paper trading updated, no new fills or signals. "
                    "Dashboard: https://coderlakshaya.github.io/trading-agent/")
    if dry_run:
        print(f"dry run: {len(msgs)} message(s) and the push skipped")
        return 0
    try:
        send_all(msgs)
    except Exception as e:                                    # never lose the ledger update over Telegram
        print("Telegram failed:", e)
    led = paper.load()
    led["last_job"] = today                                   # so the backup schedules skip
    paper.save(led)
    result = publish.publish()
    print(result)
    return 1 if "BLOCKED" in result else 0


if __name__ == "__main__":
    sys.exit(run(dry_run="--dry-run" in sys.argv))
