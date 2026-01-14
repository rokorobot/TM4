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

# 3. Preflight Checks
echo "[-] Running Preflight Checks..."

# Check Bind Mounts (Writability)
for dir in "mvp/data/genome" "mvp/runs" "Governance"; do
    if [ ! -w "$dir" ]; then
        echo "CRITICAL ERROR: Directory '$dir' is not writable. Check BindPaths/Permissions."
        exit 1
    fi
done

# Check Genome Integrity
if [ ! -f "mvp/data/genome/prompts.json" ]; then
    echo "CRITICAL ERROR: prompts.json not found in mvp/data/genome. Is the state directory populated?"
    exit 1
fi

echo "    Preflight Passed."

# 4. Start the Governance Loop (Daemon Mode)
SLEEP_SECS="${TM4_SLEEP_SECS:-10}"
FAIL_SLEEP_SECS="${TM4_FAIL_SLEEP_SECS:-30}"

echo "TM4 governance runner starting (sleep=${SLEEP_SECS}s fail_sleep=${FAIL_SLEEP_SECS}s)"

# Exit cleanly when systemd sends SIGTERM/SIGINT
stop_requested=0
trap 'stop_requested=1' SIGTERM SIGINT

while [[ "$stop_requested" -eq 0 ]]; do
  # Note: We rely on systemd BindPaths to map /var/lib/tm4/state to the expected
  # internal paths (e.g., mvp/data/genome), ensuring no code changes are needed.
  if python3 -m mvp.scripts.run_autonomy_loop; then
    sleep "$SLEEP_SECS"
  else
    echo "TM4 cycle failed; backing off ${FAIL_SLEEP_SECS}s" >&2
    sleep "$FAIL_SLEEP_SECS"
  fi
done

echo "TM4 governance runner stopping (signal received)"
