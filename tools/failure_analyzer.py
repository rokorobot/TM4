#!/usr/bin/env python3
"""
EXP-0003: Simple Failure Analyzer (Regex-Based)
Prototype L3 component for failure clustering.
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from typing import Dict, List, Any

# Simple regex patterns for failure detection
FAILURE_PATTERNS = {
    "timeout": r"timeout|deadline exceeded",
    "connection_error": r"connection refused|network error",
    "model_error": r"model overload|rate limit",
    "internal_error": r"internal server error|exception",
    "empty_response": r"^$"
}

def analyze_trace(run_dir: str) -> Dict[str, Any]:
    trace_path = f"{run_dir}/trace.jsonl"
    result_path = f"{run_dir}/result.json"
    
    analysis = {
        "run_id": "unknown",
        "status": "unknown",
        "detected_failures": []
    }

    try:
        with open(result_path, "r", encoding="utf-8") as f:
            result = json.load(f)
            analysis["run_id"] = result.get("run_id")
            analysis["status"] = result.get("status")
            
            # Check result error field
            if result.get("error"):
                for name, pattern in FAILURE_PATTERNS.items():
                    if re.search(pattern, result["error"], re.IGNORECASE):
                        analysis["detected_failures"].append(name)
                        
    except Exception:
        pass # Fail gracefully if artifacts missing

    return analysis

def main():
    parser = argparse.ArgumentParser(description="L3 Simple Failure Analyzer")
    parser.add_argument("--run-dir", required=True)
    args = parser.parse_args()

    report = analyze_trace(args.run_dir)
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
