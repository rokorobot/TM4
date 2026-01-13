"""
EXP-0001 Analysis Script.
Runs failure_analyzer on all runs in mvp/runs and aggregates results.
"""
import os
import json
import sys

# Ensure we can import tools
sys.path.append(os.getcwd())
# We will invoke the failure_analyzer script as a subprocess or import if modular
# For simplicity, let's just use subprocess to call the tool we built
import subprocess

def analyze_all_runs(runs_dir="mvp/runs"):
    runs = [os.path.join(runs_dir, d) for d in os.listdir(runs_dir) if os.path.isdir(os.path.join(runs_dir, d))]
    
    report = {
        "total_runs": len(runs),
        "failures_detected": 0,
        "failure_types": {},
        "details": []
    }
    
    print(f"[-] Analyzing {len(runs)} runs...")
    
    for run_path in runs:
        # Run failure analyzer
        try:
            # We assume tools/failure_analyzer.py exists
            result = subprocess.run(
                ["python", "tools/failure_analyzer.py", "--run-dir", run_path],
                capture_output=True, text=True
            )
            data = json.loads(result.stdout)
            
            if data["detected_failures"]:
                report["failures_detected"] += 1
                report["details"].append(data)
                
                for f in data["detected_failures"]:
                    report["failure_types"][f] = report["failure_types"].get(f, 0) + 1
                    
        except Exception as e:
            print(f"[!] Error analyzing {run_path}: {e}")
            
    return report

if __name__ == "__main__":
    final_report = analyze_all_runs()
    print(json.dumps(final_report, indent=2))
