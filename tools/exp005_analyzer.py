"""
EXP-0005 Analysis Script.
Runs failure_analyzer on all runs in mvp/runs and aggregates results.
"""
import os
import json
import sys
import subprocess

# Ensure we can import tools
sys.path.append(os.getcwd())

def analyze_all_runs(artifacts_dir="Experiments/Results/TM3-EXP-0005/artifacts"):
    if not os.path.exists(artifacts_dir):
        print(f"[!] Artifacts directory not found: {artifacts_dir}")
        return {}
        
    trace_files = [os.path.join(artifacts_dir, f) for f in os.listdir(artifacts_dir) if f.endswith(".jsonl")]
    
    report = {
        "experiment_id": "TM3-EXP-0005",
        "total_traces_scanned": len(trace_files),
        "failures_detected": 0,
        "failure_types": {},
        "details": []
    }
    
    print(f"[-] Analyzing {len(trace_files)} traces from {artifacts_dir}...")
    
    for trace_path in trace_files:
        try:
            with open(trace_path, "r", encoding="utf-8") as f:
                cognitive_failures = []
                for line in f:
                    try:
                        event = json.loads(line)
                        if event.get("event") == "l2_critique_fail":
                            cognitive_failures.append(event.get("critique", "Unknown Critique"))
                    except json.JSONDecodeError:
                        continue
                
                if cognitive_failures:
                    report["failures_detected"] += 1
                    data = {
                        "run_id": os.path.basename(trace_path),
                        "detected_failures": cognitive_failures
                    }
                    report["details"].append(data)
                    
                    for f in cognitive_failures:
                        report["failure_types"][f] = report["failure_types"].get(f, 0) + 1
                        
        except Exception as e:
            print(f"[!] Error reading trace {trace_path}: {e}")

    return report

if __name__ == "__main__":
    final_report = analyze_all_runs()
    print(json.dumps(final_report, indent=2))
