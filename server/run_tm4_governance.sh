#!/usr/bin/env bash
set -euo pipefail

# TM4 Governance Service Entrypoint
# This script is called by systemd (tm4-governance.service).

REPO_ROOT="/opt/tm4"
VENV_ACTIVATE="$REPO_ROOT/.venv/bin/activate"

# 1. Activate Virtual Environment
if [ -f "$VENV_ACTIVATE" ]; then
    source "$VENV_ACTIVATE"
else
    echo "Error: Virtual environment not found at $VENV_ACTIVATE"
    exit 1
fi

# 2. Navigate to Repo Root
cd "$REPO_ROOT"

# 3. Start the Governance Loop
# Note: We rely on systemd BindPaths to map /var/lib/tm4/state to the expected
# internal paths (e.g., mvp/data/genome), ensuring no code changes are needed.
exec python3 -m mvp.scripts.run_autonomy_loop
