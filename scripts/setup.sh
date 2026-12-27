#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

if command -v python3.12 >/dev/null 2>&1; then
    PYTHON_CMD="python3.12"
elif command -v python3 >/dev/null 2>&1; then
    PYTHON_CMD="python3"
else
    echo "Error: Python 3 is not installed." >&2
    exit 1
fi

echo "Using $($PYTHON_CMD --version)"

if [ ! -d ".venv" ]; then
    "$PYTHON_CMD" -m venv .venv
    echo "Created virtual environment in .venv"
else
    echo "Virtual environment .venv already exists"
fi

.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt

echo "Setup complete. Run ./scripts/run.sh to start MarketPulse."
