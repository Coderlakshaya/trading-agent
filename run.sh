#!/bin/bash
# Starts the assistant (Telegram commands + daily check + paper trading). Stop with Ctrl+C.
cd "$(dirname "$0")" || exit 1
set -a; source .env; set +a
exec .venv/bin/python agent/assistant.py "${@:-serve}"
