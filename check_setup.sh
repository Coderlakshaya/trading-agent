#!/bin/bash
cd "$(dirname "$0")" || exit 1
[ -f .venv/bin/python ] || { echo "Run ./setup.sh first."; exit 1; }
[ -f .env ] && { set -a; source .env; set +a; }
exec .venv/bin/python agent/check_setup.py
