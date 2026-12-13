#!/bin/bash
# One-time setup: creates a virtual environment, installs dependencies and prepares .env.
set -e
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
"$PY" -c 'import sys; assert sys.version_info >= (3, 11), "Python 3.11+ is required"'
[ -d .venv ] || "$PY" -m venv .venv
.venv/bin/pip install --quiet --upgrade pip
.venv/bin/pip install --quiet -r requirements.txt
[ -f .env ] || { cp .env.example .env; echo "Created .env from .env.example. Open it and add your keys."; }
echo "Setup complete. Next: edit .env, then run ./check_setup.sh"
