#!/bin/bash
cd "$(dirname "$0")" || exit 1
set -a; source .env; set +a
exec .venv/bin/python agent/check_setup.py
