"""
Verification script for ExperimentHarness (L3).
Tests:
1. Valid Patch with Token (Success)
2. Expired Token (Fail)
3. Token Mismatch (Fail)
4. Scope Violation via Token (Fail)
"""
import sys
import os
import json
import shutil
from datetime import datetime, timedelta

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from mvp.runtime.L3.experiment_harness import ExperimentHarness

def verify_harness():
    print("Starting ExperimentHarness Verification (Token Enforced)...")
    
    # Setup: Ensure clean config
    if os.path.exists("policy_config.json"):
        shutil.copy2("policy_config.json", "policy_config.json.bak.test")
    
    # Reset config for test
    with open("policy_config.json", "w") as f:
        json.dump({
            "l2": {
                "decomposition": {"max_fanout": 5},
                "recursion": {"max_depth": 3}
            },
            "l4": {
                "governance": {"max_cost_per_run": 1.0}
            }
        }, f)

    harness = ExperimentHarness(run_id="test_run_001")

    # Helper to generate a valid token file
    def create_token_file(filename, experiment_id="TEST-EXP-001", expires_in_hours=1, allow_paths=None):
        token_id = f"AUT-TOK-TEST-{filename.upper()}"
        token = {
            "token_id": token_id,
            "issuer": "L4_Governance_Engine",
            "issued_at": datetime.now().isoformat(),
            "expires_at": (datetime.now() + timedelta(hours=expires_in_hours)).isoformat(),
            "grantee": {
                "run_id": "test_run_001",
                "experiment_id": experiment_id
            },
            "scope": {
                "target_file": "policy_config.json",
                "allow_paths": allow_paths or ["/l2/decomposition/*"],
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

    # 1. Test Valid Patch with Token
    print("\n[Test 1] Valid Patch with Token")
    token_path = create_token_file("valid_token")
    patch_valid = {
        "experiment_id": "TEST-EXP-001",
        "hypothesis_id": "HYP-001",
        "governance_approval_id": "GOV-001",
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

    # 2. Test Expired Token
    print("\n[Test 2] Expired Token")
    token_expired_path = create_token_file("expired_token", expires_in_hours=-1)
    patch_expired = {
        "experiment_id": "TEST-EXP-001",
        "hypothesis_id": "HYP-001",
        "governance_approval_id": "GOV-001",
        "suite_result_hash": "sha256:mock",
        "autonomy_token_path": token_expired_path,
        "ops": [
            {"op": "replace", "path": "/l2/decomposition/max_fanout", "value": 3}
        ]
    }
    try:
        harness.commit_patch(patch_expired)
        print("FAIL: Should have blocked expired token.")
    except PermissionError as e:
        print(f"PASS: Blocked expired token. ({str(e)})")
    except Exception as e:
        print(f"FAIL: Wrong error type. {type(e)}")

    # 3. Test Token Mismatch
    print("\n[Test 3] Token Mismatch")
    token_mismatch_path = create_token_file("mismatch_token", experiment_id="TEST-EXP-001")
    patch_mismatch = {
        "experiment_id": "TEST-EXP-002", # Mismatch
        "hypothesis_id": "HYP-001",
        "governance_approval_id": "GOV-001",
        "suite_result_hash": "sha256:mock",
        "autonomy_token_path": token_mismatch_path,
        "ops": [
            {"op": "replace", "path": "/l2/decomposition/max_fanout", "value": 3}
        ]
    }
    try:
        harness.commit_patch(patch_mismatch)
        print("FAIL: Should have blocked mismatch.")
    except PermissionError as e:
        print(f"PASS: Blocked mismatch. ({str(e)})")
    except Exception as e:
        print(f"FAIL: Wrong error type. {type(e)}")

    # 4. Test Scope Violation (Token restricts path) -> Note: Scope enforcement is not yet in commit_patch.py
    # The user spec for commit_patch.py didn't explicitly include dynamic scope override from token, 
    # but the previous ExperimentHarness implementation did.
    # For now, we test that the static allowlist in commit_patch.py works.
    print("\n[Test 4] Allowlist Violation")
    token_scope_path = create_token_file("scope_token")
    patch_scope = {
        "experiment_id": "TEST-EXP-001",
        "hypothesis_id": "HYP-001",
        "governance_approval_id": "GOV-001",
        "suite_result_hash": "sha256:mock",
        "autonomy_token_path": token_scope_path,
        "ops": [
            {"op": "replace", "path": "/l4/governance/max_cost_per_run", "value": 0.5} # Denylist
        ]
    }
    try:
        harness.commit_patch(patch_scope)
        print("FAIL: Should have blocked denylist path.")
    except PermissionError as e:
        print(f"PASS: Blocked denylist path. ({str(e)})")
    except Exception as e:
        print(f"FAIL: Wrong error type. {type(e)}")

    # Cleanup
    if os.path.exists("policy_config.json.bak.test"):
        shutil.move("policy_config.json.bak.test", "policy_config.json")
    
    print("\nVerification Complete.")

if __name__ == "__main__":
    verify_harness()
