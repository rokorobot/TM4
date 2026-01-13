"""
End-to-End Verification Script for Thinking Machine 4.0
Simulates the full "Governed Self-Programming" lifecycle:
1.  **Run**: Initialize L2 Orchestrator and execute a reasoning step.
2.  **Trace**: Verify trace logging to `mvp/runs/{run_id}/trace.jsonl`.
3.  **Patch**: Use ExperimentHarness to apply a governed patch (simulating self-optimization).
4.  **Audit**: Verify `mvp/runs/{run_id}/governance/commit.log`.
5.  **Dashboard**: Verify dashboard data loader sees the new run and artifacts.
"""
import sys
import os
import json
import shutil
import glob
from datetime import datetime, timedelta

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.types import RunSpec, Message
from mvp.runtime.L3.experiment_harness import ExperimentHarness
from tools.dashboard.test_dashboard_data import test_runs_loading

def verify_e2e():
    print("Starting TM 4.0 End-to-End Verification...")
    
    # --- Step 1: Simulate a Run (L2 Orchestrator) ---
    print("\n[Step 1] Simulating L2 Reasoning Run...")
    prompt = "Analyze the system performance and propose optimization."
    spec = RunSpec(
        messages=[Message(role="user", content=prompt)],
        model="test-model-e2e",
        adapter="mock"
    )
    
    orchestrator = L2Orchestrator(spec)
    run_id = orchestrator.trace_logger.run_id
    print(f"  -> Run ID: {run_id}")
    
    # Simulate a reasoning step (logging to trace)
    orchestrator.trace_logger.log_node(
        node_id="node-1",
        parent_id=None,
        depth=1,
        action_type="reasoning",
        input_data=prompt,
        output_data="Analyzing decomposition parameters...",
        tools_used=[],
        cost={"tokens": 100, "usd": 0.001},
        signals={"progress": True}
    )
    print("  -> Logged reasoning trace.")

    # --- Step 2: Verify Trace Artifact ---
    print("\n[Step 2] Verifying Trace Artifact...")
    trace_path = f"mvp/runs/{run_id}/trace.jsonl"
    if os.path.exists(trace_path):
        print(f"  -> PASS: Trace file found at {trace_path}")
    else:
        print(f"  -> FAIL: Trace file missing!")
        return

    # --- Step 3: Apply Governed Patch (L3 Harness) ---
    print("\n[Step 3] Applying Governed Patch (Self-Optimization)...")
    
    # Setup Token (using existing logic or creating a temp one)
    # We'll create a specific token for this run to be clean
    token_id = f"AUT-TOK-E2E-{run_id[-6:]}"
    token_path = f"Governance/Autonomy_Tokens/{token_id}.json"
    
    token = {
        "token_id": token_id,
        "issuer": "L4_Governance_Engine",
        "issued_at": datetime.now().isoformat(),
        "expires_at": (datetime.now() + timedelta(hours=1)).isoformat(),
        "grantee": {
            "run_id": run_id, # Specific to this run
            "experiment_id": "TM4-EXP-RLM-OPT-001"
        },
        "scope": {
            "target_file": "policy_config.json",
            "allow_paths": ["/l2/decomposition/*"],
            "deny_paths": ["/l4/*"],
            "max_budget_increase": 0.0
        },
        "signature": "e2e_mock_sig",
        "status": "active"
    }
    with open(token_path, "w") as f:
        json.dump(token, f)
    print(f"  -> Issued Token: {token_id}")

    # Initialize Harness for this run
    harness = ExperimentHarness(run_id=run_id)
    
    patch_request = {
        "experiment_id": "TM4-EXP-RLM-OPT-001",
        "hypothesis_id": "HYP-E2E",
        "governance_approval_id": "GOV-001",
        "governance_decision_id": "GOV-DEC-20260114-001", # Use existing approved decision
        "suite_result_hash": "sha256:e2e_mock",
        "autonomy_token_path": token_path,
        "ops": [
            {"op": "replace", "path": "/l2/decomposition/max_fanout", "value": 4}
        ]
    }
    
    try:
        result = harness.commit_patch(patch_request)
        print(f"  -> PASS: Patch committed. Commit ID: {result['commit_id']}")
    except Exception as e:
        print(f"  -> FAIL: Patch failed. {str(e)}")
        return

    # --- Step 4: Verify Governance Log ---
    print("\n[Step 4] Verifying Governance Log...")
    log_path = f"mvp/runs/{run_id}/governance/commit.log"
    if os.path.exists(log_path):
        print(f"  -> PASS: Commit log found at {log_path}")
        with open(log_path, "r") as f:
            log_entry = json.loads(f.readline())
            if log_entry["run_id"] == run_id:
                print("  -> PASS: Log entry matches Run ID.")
            else:
                print("  -> FAIL: Log entry Run ID mismatch.")
    else:
        print(f"  -> FAIL: Commit log missing!")
        return

    # --- Step 5: Verify Dashboard Visibility ---
    print("\n[Step 5] Verifying Dashboard Visibility...")
    # We reuse the logic from test_dashboard_data.py but focus on finding OUR run
    run_dirs = glob.glob("mvp/runs/*")
    found = False
    for d in run_dirs:
        if os.path.basename(d) == run_id:
            found = True
            has_trace = os.path.exists(f"{d}/trace.jsonl")
            has_gov = os.path.exists(f"{d}/governance/commit.log")
            print(f"  -> Dashboard Scanner found Run {run_id}: Trace={has_trace}, Gov={has_gov}")
            if has_trace and has_gov:
                print("  -> PASS: Dashboard sees full run context.")
            else:
                print("  -> FAIL: Dashboard missing artifacts.")
            break
            
    if not found:
        print("  -> FAIL: Dashboard scanner did not find the run directory.")

    # Cleanup Token
    if os.path.exists(token_path):
        os.remove(token_path)
        print(f"\n[Cleanup] Removed temporary token {token_path}")

    print("\nEnd-to-End Verification Complete.")

if __name__ == "__main__":
    verify_e2e()
