#!/usr/bin/env bash
# server/preflight_tm4.sh
# TM4 preflight checks for systemd + bind-mounted state under /var/lib/tm4
set -euo pipefail

TM4_ROOT="${TM4_ROOT:-/opt/tm4}"
TM4_USER="${TM4_USER:-tm4user}"
STATE_ROOT="${STATE_ROOT:-/var/lib/tm4}"
VENV_PATH="${VENV_PATH:-$TM4_ROOT/.venv}"
PYBIN="${PYBIN:-$VENV_PATH/bin/python3}"

RUNS_DIR_CODE="$TM4_ROOT/mvp/runs"
GOV_DIR_CODE="$TM4_ROOT/Governance"
GENOME_DIR_CODE="$TM4_ROOT/mvp/data/genome"

RUNS_DIR_STATE="$STATE_ROOT/runs"
GOV_DIR_STATE="$STATE_ROOT/governance"
GENOME_DIR_STATE="$STATE_ROOT/state/genome"
GENOME_FILE="${GENOME_FILE:-$GENOME_DIR_STATE/prompts.json}"

UNIT_PATH="${UNIT_PATH:-/etc/systemd/system/tm4-governance.service}"

# ---------- helpers ----------
ok()   { echo "✅ $*"; }
warn() { echo "⚠️  $*" >&2; }
fail() { echo "❌ $*" >&2; exit 1; }

need_cmd() {
  command -v "$1" >/dev/null 2>&1 || fail "Missing required command: $1"
}

as_user() {
  # Run a command as TM4_USER (requires sudo if not already that user)
  if [[ "$(id -un)" == "$TM4_USER" ]]; then
    "$@"
  else
    sudo -u "$TM4_USER" -- "$@"
  fi
}

require_dir() {
  local d="$1"
  [[ -d "$d" ]] || fail "Missing directory: $d"
}

require_file() {
  local f="$1"
  [[ -f "$f" ]] || fail "Missing file: $f"
}

require_writable_dir_as_user() {
  local d="$1"
  require_dir "$d"
  as_user test -w "$d" || fail "Not writable by '$TM4_USER': $d"
}

is_mountpoint_note() {
  local d="$1"
  if command -v findmnt >/dev/null 2>&1; then
    if findmnt -n "$d" >/dev/null 2>&1; then
      ok "Looks like a mountpoint (good for bind mounts): $d"
    else
      warn "Not a mountpoint right now: $d (this may be OK if preflight is run outside systemd bind context)"
    fi
  fi
}

# ---------- main ----------
need_cmd bash
need_cmd id
need_cmd test
need_cmd sudo
need_cmd systemctl

echo "TM4 preflight starting..."
echo "  TM4_ROOT     = $TM4_ROOT"
echo "  TM4_USER     = $TM4_USER"
echo "  STATE_ROOT   = $STATE_ROOT"
echo "  VENV_PATH    = $VENV_PATH"
echo

# 1) Basic identity checks
id "$TM4_USER" >/dev/null 2>&1 || fail "User does not exist: $TM4_USER"
ok "Service user exists: $TM4_USER"

# 2) Repo structure checks
require_dir "$TM4_ROOT"
require_dir "$TM4_ROOT/mvp"
require_file "$TM4_ROOT/mvp/requirements.txt"
require_file "$TM4_ROOT/server/run_tm4_governance.sh"
require_file "$TM4_ROOT/server/tm4-governance.service"
ok "Repo structure present under $TM4_ROOT"

# 3) Persistent state folders
require_dir "$STATE_ROOT"
require_dir "$RUNS_DIR_STATE"
require_dir "$GOV_DIR_STATE"
require_dir "$GENOME_DIR_STATE"
ok "Persistent state directories exist under $STATE_ROOT"

# 4) Writability (most common failure)
require_writable_dir_as_user "$RUNS_DIR_STATE"
require_writable_dir_as_user "$GOV_DIR_STATE"
require_writable_dir_as_user "$GENOME_DIR_STATE"
ok "State directories writable by $TM4_USER"

# 5) Genome file existence
require_file "$GENOME_FILE"
as_user test -r "$GENOME_FILE" || fail "Genome file not readable by '$TM4_USER': $GENOME_FILE"
ok "Genome file present & readable: $GENOME_FILE"

# 6) Venv + Python checks
require_dir "$VENV_PATH"
require_file "$PYBIN"
as_user "$PYBIN" -c 'import sys; print(sys.version)' >/dev/null
ok "Python venv OK: $PYBIN"

# 7) Quick import smoke test (lightweight)
# Adjust this list if you know exact internal modules that must import.
as_user "$PYBIN" - <<'PY'
import importlib
mods = [
  "mvp", "mvp.runtime", "mvp.scripts.run_autonomy_loop",
]
for m in mods:
  importlib.import_module(m)
print("imports_ok")
PY
ok "Core imports OK"

# 8) systemd unit sanity (optional but useful)
if [[ -f "$UNIT_PATH" ]]; then
  ok "systemd unit found at: $UNIT_PATH"
  systemctl cat tm4-governance >/dev/null 2>&1 && ok "systemd knows tm4-governance unit" || warn "systemd does not recognize tm4-governance yet (daemon-reload / unit install may be pending)"
else
  warn "systemd unit not found at $UNIT_PATH (you may still be using the repo copy)"
fi

# 9) Bind target dirs inside repo (may not be mounted during manual preflight)
# We don't fail if not mounted; we just warn and show status.
if [[ -d "$RUNS_DIR_CODE" ]]; then is_mountpoint_note "$RUNS_DIR_CODE"; else warn "Missing expected code-path dir: $RUNS_DIR_CODE"; fi
if [[ -d "$GOV_DIR_CODE" ]]; then is_mountpoint_note "$GOV_DIR_CODE"; else warn "Missing expected code-path dir: $GOV_DIR_CODE"; fi
if [[ -d "$GENOME_DIR_CODE" ]]; then is_mountpoint_note "$GENOME_DIR_CODE"; else warn "Missing expected code-path dir: $GENOME_DIR_CODE"; fi

echo
ok "Preflight complete: looks deploy-ready ✅"
echo "Next:"
echo "  sudo systemctl daemon-reload"
echo "  sudo systemctl enable tm4-governance"
echo "  sudo systemctl start tm4-governance"
