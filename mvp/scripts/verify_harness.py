"""
Verification script for ExperimentHarness (L3).
Tests:
1. Valid Patch with Token & Decision (Success)
2. Replay Prevention (Fail)
3. Budget Increase Attempt (Fail)
4. Decision Mismatch (Fail)
"""
import sys
import os
import json
import shutil
import hashlib
from datetime import datetime, timedelta

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from mvp.runtime.L3.experiment_harness import ExperimentHarness

def verify_harness():
    print("Starting ExperimentHarness Verification (Hardened)...")
    
    # Setup: Ensure clean config and dirs
    if os.path.exists("policy_config.json"):
        shutil.copy2("policy_config.json", "policy_config.json.bak.test")
    
    # Reset config for test
    with open("policy_config.json", "w") as f:
        json.dump({
            "l2": {
                "decomposition": {"max_fanout": 5},
                "recursion": {"max_depth": 3, "max_nodes": 10}
            },
            "l4": {
                "governance": {"max_cost_per_run": 1.0, "max_tokens_per_run": 10000}
            }
        }, f)

    # Clean governance logs for test run
    run_id = "test_run_hardened"
    gov_dir = f"mvp/runs/{run_id}/governance"
    if os.path.exists(gov_dir):
        shutil.rmtree(gov_dir)

    harness = ExperimentHarness(run_id=run_id)

    # Helper to generate a valid token file
    def create_token_file(filename, experiment_id="TM4-EXP-RLM-OPT-001", expires_in_hours=1, allow_paths=None):
        token_id = f"AUT-TOK-TEST-{filename.upper()}"
        token = {
            "token_id": token_id,
            "issuer": "L4_Governance_Engine",
            "issued_at": datetime.now().isoformat(),
            "expires_at": (datetime.now() + timedelta(hours=expires_in_hours)).isoformat(),
            "grantee": {
                "run_id": run_id,
                "experiment_id": experiment_id
            },
            "scope": {
                "target_file": "policy_config.json",
                "allow_paths": allow_paths or ["/l2/decomposition/*", "/l2/recursion/*"],
                "deny_paths": ["/l4/*"],
                "max_budget_increase": 0.0
            },
            "signature": "mock_sig",
            "status": "active"
        }
        path = f"Governance/Autonomy_Tokens/{token_id}.json"
        with open(path, "w") as f:
            json.dump(token, f)
        return path

    # Helper to create a decision file (if needed, but we use the existing one)
    # We rely on Governance/Decisions/GOV-DEC-20260114-001.json existing

    # 1. Test Valid Patch with Token & Decision
    print("\n[Test 1] Valid Patch with Token & Decision")
    token_path = create_token_file("valid_hardened")
    patch_valid = {
        "experiment_id": "TM4-EXP-RLM-OPT-001",
        "hypothesis_id": "HYP-001",
        "governance_approval_id": "GOV-001",
        "governance_decision_id": "GOV-DEC-20260114-001",
        "suite_result_hash": "sha256:mock",
        "autonomy_token_path": token_path,
        "ops": [
            {"op": "replace", "path": "/l2/decomposition/max_fanout", "value": 3}
        ]
    }
    try:
        result = harness.commit_patch(patch_valid)
        print(f"PASS: Commit success. ID: {result['commit_id']}")
    except Exception as e:
        print(f"FAIL: {str(e)}")

    # 2. Test Replay Prevention
    print("\n[Test 2] Replay Prevention")
    try:
        harness.commit_patch(patch_valid) # Same patch
        print("FAIL: Should have blocked replay.")
    except ValueError as e:
        if "Replay detected" in str(e):
            print(f"PASS: Blocked replay. ({str(e)})")
        else:
            print(f"FAIL: Wrong error message. {str(e)}")
    except Exception as e:
        print(f"FAIL: Wrong error type. {type(e)}")

    # 3. Test Budget Increase Attempt (Monotonic Safety)
    print("\n[Test 3] Budget Increase Attempt")
    patch_budget = {
        "experiment_id": "TM4-EXP-RLM-OPT-001",
        "hypothesis_id": "HYP-001",
        "governance_approval_id": "GOV-001",
        "governance_decision_id": "GOV-DEC-20260114-001",
        "suite_result_hash": "sha256:mock",
        "autonomy_token_path": token_path,
        "ops": [
            {"op": "replace", "path": "/l2/recursion/max_nodes", "value": 20} # Increase from 10
        ]
    }
    try:
        harness.commit_patch(patch_budget)
        print("FAIL: Should have blocked budget increase.")
    except PermissionError as e:
        if "Safety Violation" in str(e):
            print(f"PASS: Blocked budget increase. ({str(e)})")
        else:
            print(f"FAIL: Wrong error message. {str(e)}")
    except Exception as e:
        print(f"FAIL: Wrong error type. {type(e)}")

    # 4. Test Decision Mismatch
    print("\n[Test 4] Decision Mismatch")
    # Create a dummy decision for a different experiment
    with open("Governance/Decisions/GOV-DEC-TEST-MISMATCH.json", "w") as f:
        json.dump({
            "decision_id": "GOV-DEC-TEST-MISMATCH",
            "status": "approved",
            "experiment_id": "OTHER-EXP-001"
        }, f)
        
    patch_mismatch = {
        "experiment_id": "TM4-EXP-RLM-OPT-001",
        "hypothesis_id": "HYP-001",
        "governance_approval_id": "GOV-001",
        "governance_decision_id": "GOV-DEC-TEST-MISMATCH",
        "suite_result_hash": "sha256:mock",
        "autonomy_token_path": token_path,
        "ops": [
            {"op": "replace", "path": "/l2/decomposition/max_fanout", "value": 2} # Different value to avoid replay check
        ]
    }
    try:
        harness.commit_patch(patch_mismatch)
        print("FAIL: Should have blocked decision mismatch.")
    except PermissionError as e:
        if "Decision Mismatch" in str(e):
            print(f"PASS: Blocked decision mismatch. ({str(e)})")
        else:
            print(f"FAIL: Wrong error message. {str(e)}")
    except Exception as e:
        print(f"FAIL: Wrong error type. {type(e)}")
    finally:
        if os.path.exists("Governance/Decisions/GOV-DEC-TEST-MISMATCH.json"):
            os.remove("Governance/Decisions/GOV-DEC-TEST-MISMATCH.json")

    # Cleanup
    if os.path.exists("policy_config.json.bak.test"):
        shutil.move("policy_config.json.bak.test", "policy_config.json")
    
    print("\nVerification Complete.")

if __name__ == "__main__":
    verify_harness()


    # Cleanup
    if os.path.exists("policy_config.json.bak.test"):
        shutil.move("policy_config.json.bak.test", "policy_config.json")
    
    print("\nVerification Complete.")

if __name__ == "__main__":
    verify_harness()
