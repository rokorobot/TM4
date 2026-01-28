#!/usr/bin/env python3
"""
OPS Freeze Gate

Rule:
- If Governance/OPS/OPS_FREEZE.lock exists (OPS frozen),
  then changes under Governance/OPS/** are blocked UNLESS:
  - Governance/OPS/UNFREEZE_LOG.md is changed in the same diff.

This creates an audit trail and prevents accidental edits.

Usage (CI/local):
  python scripts/ci/check_ops_frozen.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from typing import List


OPS_DIR_CANDIDATES = [
    os.path.join("Governance", "OPS"),
    os.path.join("Governance", "Ops"),
    os.path.join("Governance", "ops"),
]

def detect_ops_dir() -> str:
    # On Windows, os.path.isdir is case-insensitive. 
    # We need to find the actual casing on disk to match git's output.
    parent = "Governance"
    if os.path.isdir(parent):
        try:
            actual_names = os.listdir(parent)
            for c in ["OPS", "Ops", "ops"]:
                if c in actual_names:
                    return os.path.join(parent, c)
        except Exception:
            pass
            
    for c in OPS_DIR_CANDIDATES:
        if os.path.isdir(c):
            return c
    return os.path.join("Governance", "OPS")

OPS_DIR_BASE = detect_ops_dir().replace('\\', '/')
LOCK_PATH = os.path.join(OPS_DIR_BASE, "OPS_FREEZE.lock")
OPS_DIR = OPS_DIR_BASE + "/"
UNFREEZE_LOG = (OPS_DIR_BASE + "/UNFREEZE_LOG.md").replace('\\', '/')


def run(cmd: List[str]) -> str:
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(cmd)}\n{p.stderr.strip()}")
    return p.stdout


def git_changed_files() -> List[str]:
    # Prefer staged diff if present; otherwise use working tree.
    staged = run(["git", "diff", "--name-only", "--cached"]).strip().splitlines()
    if staged:
        return [x.strip() for x in staged if x.strip()]
    unstaged = run(["git", "diff", "--name-only"]).strip().splitlines()
    return [x.strip() for x in unstaged if x.strip()]


def main() -> int:
    if not os.path.exists(LOCK_PATH):
        print("[OPS-FREEZE] No lock file found -> OPS is not frozen. Gate not enforced.")
        return 0

    changed = git_changed_files()
    ops_changes = [p for p in changed if p.startswith(OPS_DIR)]
            
    if not ops_changes:
        print("[OPS-FREEZE] OPS frozen, but no OPS files changed -> OK")
        return 0

    log_changed = UNFREEZE_LOG in changed

    if log_changed:
        print("[OPS-FREEZE] OPS frozen, OPS files changed, and UNFREEZE_LOG.md updated -> OK")
        print("  OPS changes:")
        for p in ops_changes:
            print(f"   - {p}")
        return 0

    print("[OPS-FREEZE] ERROR: OPS is frozen, but OPS files were changed without updating UNFREEZE_LOG.md")
    print("  Blocking changes:")
    for p in ops_changes:
        print(f"   - {p}")
    print("\nFix: add an unfreeze entry to Governance/OPS/UNFREEZE_LOG.md in the same commit/PR.")
    return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"[OPS-FREEZE] ERROR: {e}")
        sys.exit(2)
