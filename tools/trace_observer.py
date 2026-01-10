#!/usr/bin/env python3
"""
EXP-0003: L3 Read-Only Trace Observer
Usage: python trace_observer.py --run-dir <path_to_run>

Validates L1 execution artifacts without side effects.
"""
import argparse
import json
import os
import sys
from typing import Dict, List, Any

# Expected Schema Constraints
EXPECTED_SCHEMA_VERSION = 1
REQUIRED_EVENTS = ["run_started", "model_called"]
TERMINAL_EVENTS = ["run_completed", "run_failed"]

def load_jsonl(path: str) -> List[Dict[str, Any]]:
    events = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    events.append(json.loads(line))
    except Exception as e:
        print(f"[ERROR] Failed to read trace file: {e}")
        sys.exit(1)
    return events

def load_json(path: str) -> Dict[str, Any]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"[ERROR] Failed to read result file: {e}")
        sys.exit(1)

def validate_run(run_dir: str) -> bool:
    print(f"[-] Inspecting: {run_dir}")
    
    trace_path = os.path.join(run_dir, "trace.jsonl")
    result_path = os.path.join(run_dir, "result.json")

    if not os.path.exists(trace_path):
        print(f"[FAIL] Missing trace.jsonl in {run_dir}")
        return False
        
    if not os.path.exists(result_path):
        print(f"[FAIL] Missing result.json in {run_dir}")
        return False

    events = load_jsonl(trace_path)
    result = load_json(result_path)
    
    # 1. Schema Version Check
    for event in events:
        version = event.get("trace_schema_version")
        if version is None:
            print(f"[WARN] Missing schema version in event {event['event']}. Assuming v0.")
        elif version != EXPECTED_SCHEMA_VERSION:
            print(f"[FAIL] Invalid schema version: {version}")
            return False

    # 2. Sequence Structure Check
    event_types = [e["event"] for e in events]
    
    if event_types[0] != "run_started":
        print("[FAIL] First event is not run_started")
        return False
        
    if "model_called" not in event_types:
        print("[FAIL] Missing model_called event")
        return False
        
    last_event = event_types[-1]
    if last_event not in TERMINAL_EVENTS:
        print(f"[FAIL] Run did not terminate correctly. Last event: {last_event}")
        return False

    # 3. Data Integrity (Trace vs Result)
    run_id = result.get("run_id")
    if not run_id:
        print("[FAIL] Result missing run_id")
        return False
        
    # Check if run_id matches across all trace events
    for e in events:
        if e["run_id"] != run_id:
            print(f"[FAIL] Trace event run_id mismatch: {e['run_id']} != {run_id}")
            return False

    # 4. Adapter Consistency
    start_event = events[0]
    adapter_in_trace = start_event["data"].get("adapter")
    adapter_in_result = result.get("meta", {}).get("adapter")
    
    if adapter_in_trace != adapter_in_result:
        print(f"[FAIL] Adapter mismatch: Trace={adapter_in_trace}, Result={adapter_in_result}")
        return False

    print("[PASS] Trace verification successful.")
    print(f"      Run ID:  {run_id}")
    print(f"      Adapter: {adapter_in_trace}")
    print(f"      Events:  {len(events)}")
    return True

def main():
    parser = argparse.ArgumentParser(description="L3 Read-Only Trace Observer (EXP-0003)")
    parser.add_argument("--run-dir", required=True, help="Path to run directory")
    args = parser.parse_args()

    if validate_run(args.run_dir):
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
