import os
import json
import glob
import pandas as pd
from datetime import datetime

# Configuration (Same as app.py)
RUNS_DIR = "mvp/runs"
DECISIONS_DIR = "Governance/Decisions"
TOKENS_DIR = "Governance/Autonomy_Tokens"
POLICY_CONFIG_PATH = "policy_config.json"

def load_json(path):
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return None

def test_runs_loading():
    print("--- Testing Runs Loading ---")
    run_dirs = glob.glob(f"{RUNS_DIR}/*")
    print(f"Found {len(run_dirs)} run directories.")
    
    for run_dir in run_dirs:
        run_id = os.path.basename(run_dir)
        has_trace = os.path.exists(f"{run_dir}/trace.jsonl")
        has_commit_log = os.path.exists(f"{run_dir}/governance/commit.log")
        print(f"Run: {run_id} | Trace: {has_trace} | GovLog: {has_commit_log}")
        
        if has_commit_log:
            test_commit_log_loading(run_dir)

def test_commit_log_loading(run_dir):
    print(f"  -> Testing Commit Log for {os.path.basename(run_dir)}")
    log_path = f"{run_dir}/governance/commit.log"
    commits = []
    with open(log_path, "r") as f:
        for line in f:
            try:
                commits.append(json.loads(line))
            except json.JSONDecodeError:
                print("    [ERROR] Failed to decode JSON line")
    
    print(f"    Loaded {len(commits)} commit records.")
    if commits:
        last_commit = commits[-1]
        print(f"    Last Commit ID: {last_commit.get('commit_id')}")
        if "prev_record_hash" in last_commit:
            print("    [PASS] Hash chain field present.")
        else:
            print("    [FAIL] Hash chain field missing!")

def test_decisions_loading():
    print("\n--- Testing Decisions Loading ---")
    files = glob.glob(f"{DECISIONS_DIR}/*.json")
    print(f"Found {len(files)} decision files.")
    for f in files:
        d = load_json(f)
        if d:
            print(f"  Decision: {d.get('decision_id')} | Status: {d.get('status')}")
        else:
            print(f"  [ERROR] Failed to load {f}")

def test_tokens_loading():
    print("\n--- Testing Tokens Loading ---")
    files = glob.glob(f"{TOKENS_DIR}/*.json")
    print(f"Found {len(files)} token files.")
    for f in files:
        t = load_json(f)
        if t:
            print(f"  Token: {t.get('token_id')} | Grantee: {t.get('grantee', {}).get('experiment_id')}")
        else:
            print(f"  [ERROR] Failed to load {f}")

def test_policy_loading():
    print("\n--- Testing Policy Config Loading ---")
    config = load_json(POLICY_CONFIG_PATH)
    if config:
        print("  [PASS] policy_config.json loaded successfully.")
    else:
        print("  [FAIL] policy_config.json not found or invalid.")

if __name__ == "__main__":
    test_runs_loading()
    test_decisions_loading()
    test_tokens_loading()
    test_policy_loading()
