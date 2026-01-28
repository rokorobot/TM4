#!/usr/bin/env python3
"""
OPS Freeze Gate - CI Enforcement

Ensures OPS baseline cannot change without explicit unfreeze action.

Usage:
    python scripts/ci/check_ops_frozen.py

Exit codes:
    0 - OPS is frozen and no violations detected
    1 - OPS freeze violated (changed files without unfreeze log entry)
    2 - OPS not frozen (lock file missing)
"""

import os
import sys
import subprocess
from datetime import datetime
from pathlib import Path

# Protected paths (relative to repo root)
PROTECTED_PATHS = [
    "Governance/OPS/",
    "tests/ops_smoke.py",
    "tests/ops_test_50.py",
    "STATUS_CONTRACT.md",
]

# Control plane endpoints (partial protection)
PROTECTED_PATTERNS = [
    "server/dashboard.py",  # Only control endpoints, but we'll check the whole file
]

FREEZE_LOCK = "Governance/OPS/OPS_FREEZE.lock"
UNFREEZE_LOG = "Governance/OPS/UNFREEZE_LOG.md"

def get_repo_root():
    """Get git repository root."""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            check=True
        )
        return Path(result.stdout.strip())
    except subprocess.CalledProcessError:
        print("ERROR: Not in a git repository")
        sys.exit(2)

def is_frozen(repo_root):
    """Check if OPS is frozen."""
    lock_file = repo_root / FREEZE_LOCK
    return lock_file.exists()

def get_changed_files(repo_root):
    """Get list of changed files in current commit/PR."""
    try:
        # Check staged files (for pre-commit hook)
        result = subprocess.run(
            ["git", "diff", "--cached", "--name-only"],
            capture_output=True,
            text=True,
            check=True,
            cwd=repo_root
        )
        staged = result.stdout.strip().split('\n') if result.stdout.strip() else []
        
        # Check uncommitted changes (for CI)
        result = subprocess.run(
            ["git", "diff", "--name-only"],
            capture_output=True,
            text=True,
            check=True,
            cwd=repo_root
        )
        unstaged = result.stdout.strip().split('\n') if result.stdout.strip() else []
        
        # Combine and deduplicate
        all_files = list(set(staged + unstaged))
        return [f for f in all_files if f]  # Remove empty strings
        
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Failed to get changed files: {e}")
        sys.exit(2)

def is_protected_file(filepath):
    """Check if file is in protected OPS paths."""
    # Normalize path separators
    filepath = filepath.replace('\\', '/')
    
    # Check exact paths
    for protected in PROTECTED_PATHS:
        protected = protected.replace('\\', '/')
        if filepath.startswith(protected) or filepath == protected.rstrip('/'):
            return True
    
    # Check patterns
    for pattern in PROTECTED_PATTERNS:
        pattern = pattern.replace('\\', '/')
        if filepath == pattern or filepath.startswith(pattern + '/'):
            return True
    
    return False

def has_unfreeze_entry_today(repo_root):
    """Check if UNFREEZE_LOG.md has an entry for today."""
    log_file = repo_root / UNFREEZE_LOG
    
    if not log_file.exists():
        return False
    
    today = datetime.now().strftime("%Y-%m-%d")
    
    try:
        with open(log_file, 'r', encoding='utf-8') as f:
            content = f.read()
            # Look for date pattern in log entries
            return f"### {today}" in content or f"**Date**: {today}" in content
    except Exception as e:
        print(f"WARNING: Could not read unfreeze log: {e}")
        return False

def main():
    repo_root = get_repo_root()
    
    # Check if OPS is frozen
    if not is_frozen(repo_root):
        print("[!] OPS is not frozen (lock file missing)")
        print(f"    Expected: {FREEZE_LOCK}")
        sys.exit(2)
    
    print("[OK] OPS freeze lock detected")
    
    # Get changed files
    changed_files = get_changed_files(repo_root)
    
    if not changed_files:
        print("[OK] No files changed")
        sys.exit(0)
    
    # Check for protected file changes
    protected_changes = [f for f in changed_files if is_protected_file(f)]
    
    if not protected_changes:
        print(f"[OK] No OPS files changed ({len(changed_files)} other files)")
        sys.exit(0)
    
    # OPS files changed - check for unfreeze log entry
    print(f"[!] OPS files changed:")
    for f in protected_changes:
        print(f"    - {f}")
    
    if has_unfreeze_entry_today(repo_root):
        print("[OK] Unfreeze log entry found for today")
        print("    OPS change authorized")
        sys.exit(0)
    else:
        print("[FAIL] OPS FREEZE VIOLATION")
        print()
        print("OPS files changed without unfreeze log entry!")
        print()
        print("To unfreeze OPS:")
        print(f"1. Add entry to {UNFREEZE_LOG}")
        print("2. Include incident/CR ID and reason")
        print("3. Commit log entry with OPS changes")
        print()
        print("Protected files changed:")
        for f in protected_changes:
            print(f"  - {f}")
        sys.exit(1)

if __name__ == "__main__":
    main()
