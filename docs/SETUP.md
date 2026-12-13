# Setup guide

This takes about 10 minutes. You only need a computer with Python. Both keys are optional:
- **Without any key:** paper trading and every backtest work.
- **Telegram token:** adds daily messages and commands.
- **Anthropic key:** adds the AI rule checker.

## 1. Install

You need **Python 3.11 or newer** (`python3 --version`). On Windows, use WSL.

```bash
git clone https://github.com/<your-account>/trading-agent.git
cd trading-agent
./setup.sh
```

`setup.sh` does three things:
- creates a private Python environment in `.venv/`;
- installs the packages from `requirements.txt`;
- copies `.env.example` to `.env`.

Check that it works:

```bash
.venv/bin/python agent/assistant.py paper
```

You should see the status of each paper-trading strategy.

## 2. Add your keys to `.env`

Open `.env` in a text editor. The file is ignored by git, so it never gets uploaded. **Never paste keys into chats, issues or commits.**

| Variable | Where to get it | Needed for |
|---|---|---|
| `TELEGRAM_BOT_TOKEN` | In Telegram, message **@BotFather**, send `/newbot` and follow the steps. It gives you a token. | Daily messages and commands |
| `TELEGRAM_CHAT_ID` | Send any message to your new bot, then run `./check_setup.sh`; it prints your chat id. | Daily messages and commands |
| `ANTHROPIC_API_KEY` | [console.anthropic.com](https://console.anthropic.com) → API keys | `/check <idea>` and the AI analyst |

## 3. Check everything

```bash
./check_setup.sh
```

Each line says `OK` or `FIX`, followed by what to do. The script never prints your secrets. Run it again until everything says `OK`.

## 4. Start the assistant

```bash
./run.sh
```

Leave this terminal open. The assistant:
- answers Telegram commands at any time (send `/help` to your bot);
- runs the **daily check at 18:30 IST**, which updates paper trading and sends new trades, signals and alerts;
- sends a **weekly health report** on Sundays.

The computer must be awake for messages to arrive. If it was off, missed days are caught up automatically the next time the assistant runs.

## 5. (Optional) Your own mutual-fund portfolio

The assistant can also track a long-term index-fund portfolio: SIP split, rebalancing, and calm-down alerts during falls.

```bash
cp portfolio.example.json portfolio.json                    # example funds only, not advice
.venv/bin/python agent/assistant.py find nifty 50 index     # look up AMFI scheme codes
.venv/bin/python agent/assistant.py units 1 523.41          # units you hold in fund #1
.venv/bin/python agent/assistant.py status
```

`portfolio.json` is personal. Keep it out of public repositories.

## 6. (Optional) Start your own paper-trading record

The repository includes the author's paper ledger, which started on 2026-12-11. To start fresh from today:

```bash
mv journal/paper_ledger.json journal/paper_ledger.old.json
.venv/bin/python agent/assistant.py paper
```

## Troubleshooting

| Problem | Fix |
|---|---|
| `Run ./setup.sh first.` | The virtual environment is missing. Run `./setup.sh`. |
| `Permission denied` on a `.sh` file | `chmod +x setup.sh run.sh check_setup.sh` |
| No Telegram messages | Run `./check_setup.sh`. The chat id must be from a chat where you messaged the bot first. |
| Yahoo data errors | Usually temporary rate limits. Wait a few minutes and run again. |
| Indian ETF prices look wrong | Yahoo sometimes has bad prints. The engine filters isolated spikes (see `clean_prints` in `agent/paper.py`). |
