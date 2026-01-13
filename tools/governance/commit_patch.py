"""
Governance Tool: commit_patch
Enforces strict L4 governance rules for configuration patches.
Hardened with:
- Tamper-evident hash chain
- Governance decision binding
- Replay prevention
- Atomic file locking
"""
import json
import os
import shutil
import hashlib
import re
import uuid
import time
from datetime import datetime
from typing import Dict, Any, List, Optional

# Configuration
POLICY_CONFIG_PATH = "policy_config.json"
TOKENS_DIR = "Governance/Autonomy_Tokens"
DECISIONS_DIR = "Governance/Decisions"
MAX_PATCH_OPS = 5

# Safety Constraints
ALLOWLIST = [
    r"^/l2/decomposition/.*",
    r"^/l2/recursion/.*",
    r"^/l2/critique/.*"
]

DENYLIST = [
    r"^/l4/.*",
    r"^/governance/.*",
    r"^/values/.*",
    r"^/autonomy/.*",
    r"^/tools_allowlist/.*"
]

MONOTONIC_CONSTRAINTS = {
    "/l2/recursion/max_depth": "max",
    "/l2/recursion/max_nodes": "max",
    "/l4/governance/max_cost_per_run": "max",
    "/l4/governance/max_tokens_per_run": "max"
}

class FileLock:
    """Simple atomic file lock using os.open with O_EXCL."""
    def __init__(self, lock_file: str, timeout: int = 10):
        self.lock_file = lock_file
        self.timeout = timeout
        self.fd = None

    def __enter__(self):
        start_time = time.time()
        while True:
            try:
                self.fd = os.open(self.lock_file, os.O_CREAT | os.O_EXCL)
                return self
            except FileExistsError:
                if time.time() - start_time > self.timeout:
                    raise TimeoutError(f"Could not acquire lock: {self.lock_file}")
                time.sleep(0.1)

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.fd:
            os.close(self.fd)
            os.remove(self.lock_file)

def commit_patch(run_id: str, patch_request: Dict[str, Any]) -> Dict[str, Any]:
    """
    Applies a governed patch to policy_config.json.
    """
    # 1. Validate Request Schema
    required_fields = [
        "experiment_id", "hypothesis_id", "governance_approval_id", 
        "ops", "autonomy_token_path", "suite_result_hash", "governance_decision_id"
    ]
    for field in required_fields:
        if field not in patch_request:
            raise ValueError(f"Missing required field: {field}")

    if len(patch_request["ops"]) > MAX_PATCH_OPS:
        raise ValueError(f"Too many operations. Max: {MAX_PATCH_OPS}")

    # 2. Validate Autonomy Token
    _validate_token(patch_request["autonomy_token_path"], patch_request["experiment_id"])

    # 3. Validate Governance Decision
    _validate_decision(patch_request["governance_decision_id"], patch_request["experiment_id"])

    # 4. Replay Prevention (Calculate Patch Hash)
    patch_hash = _calculate_hash(patch_request["ops"])
    
    # 5. Acquire Lock
    lock_path = f"{POLICY_CONFIG_PATH}.lock"
    with FileLock(lock_path):
        # 6. Load Current Config
        if not os.path.exists(POLICY_CONFIG_PATH):
            raise FileNotFoundError(f"{POLICY_CONFIG_PATH} not found")
            
        with open(POLICY_CONFIG_PATH, "r") as f:
            current_config = json.load(f)
        
        pre_hash = _calculate_hash(current_config)

        # 7. Check Replay (Log Scan)
        governance_dir = f"mvp/runs/{run_id}/governance"
        os.makedirs(governance_dir, exist_ok=True)
        log_path = f"{governance_dir}/commit.log"
        
        prev_record_hash = "0" * 64
        if os.path.exists(log_path):
            with open(log_path, "r") as f:
                for line in f:
                    record = json.loads(line)
                    prev_record_hash = record["record_hash"]
                    if record.get("patch_hash") == patch_hash:
                        raise ValueError(f"Replay detected: Patch {patch_hash} already applied.")

        # 8. Apply Operations (In-Memory)
        new_config = json.loads(json.dumps(current_config)) # Deep copy
        
        for op in patch_request["ops"]:
            _apply_op(new_config, op, current_config)

        post_hash = _calculate_hash(new_config)

        # 9. Atomic Commit
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        backup_path = f"{POLICY_CONFIG_PATH}.bak.{timestamp}"
        temp_path = f"{POLICY_CONFIG_PATH}.tmp"

        try:
            # Backup
            shutil.copy2(POLICY_CONFIG_PATH, backup_path)
            
            # Write Temp
            with open(temp_path, "w") as f:
                json.dump(new_config, f, indent=2)
            
            # Atomic Rename
            os.replace(temp_path, POLICY_CONFIG_PATH)
            
        except Exception as e:
            # Rollback if anything fails during file ops
            if os.path.exists(backup_path):
                shutil.copy2(backup_path, POLICY_CONFIG_PATH)
            raise RuntimeError(f"Commit failed, rolled back: {str(e)}")

        # 10. Write Tamper-Evident Commit Record
        commit_record = {
            "commit_id": str(uuid.uuid4()),
            "timestamp": datetime.now().isoformat(),
            "run_id": run_id,
            "patch_request": patch_request,
            "patch_hash": patch_hash,
            "pre_hash": pre_hash,
            "post_hash": post_hash,
            "backup_path": backup_path,
            "prev_record_hash": prev_record_hash
        }
        
        # Calculate Record Hash (Hash Chain)
        commit_record["record_hash"] = _calculate_hash(commit_record)
        
        with open(log_path, "a") as f:
            f.write(json.dumps(commit_record) + "\n")

    return {"status": "success", "commit_id": commit_record["commit_id"], "post_hash": post_hash}

def _validate_token(token_path: str, experiment_id: str):
    """
    Validates the Autonomy Token from disk.
    """
    if not os.path.exists(token_path):
        raise FileNotFoundError(f"Autonomy Token not found at {token_path}")
        
    with open(token_path, "r") as f:
        token = json.load(f)

    # 1. Issuer Check
    if token.get("issuer") != "L4_Governance_Engine":
        raise PermissionError("Invalid Token Issuer")

    # 2. Expiration Check
    expires_at = datetime.fromisoformat(token["expires_at"])
    if datetime.now() > expires_at:
        raise PermissionError("Autonomy Token Expired")

    # 3. Experiment Match
    if token["grantee"]["experiment_id"] != experiment_id:
        raise PermissionError(f"Token Mismatch: Granted for {token['grantee']['experiment_id']}, requested for {experiment_id}")

    # 4. Revocation Check (Mock)
    if token.get("status") == "revoked":
        raise PermissionError("Autonomy Token Revoked")

def _validate_decision(decision_id: str, experiment_id: str):
    """
    Validates the Governance Decision Record.
    """
    decision_path = f"{DECISIONS_DIR}/{decision_id}.json"
    if not os.path.exists(decision_path):
        raise FileNotFoundError(f"Governance Decision not found: {decision_id}")
        
    with open(decision_path, "r") as f:
        decision = json.load(f)
        
    if decision.get("status") != "approved":
        raise PermissionError(f"Decision {decision_id} is not approved.")
        
    if decision.get("experiment_id") != experiment_id:
        raise PermissionError(f"Decision Mismatch: Approved for {decision.get('experiment_id')}, requested for {experiment_id}")

def _apply_op(config: Dict[str, Any], op: Dict[str, Any], original_config: Dict[str, Any]):
    """
    Applies a single JSON Patch operation with safety checks.
    """
    op_type = op.get("op")
    path = op.get("path")
    value = op.get("value")

    if op_type != "replace":
        raise ValueError(f"Only 'replace' op is supported. Got: {op_type}")

    # Safety Check 1: Allowlist/Denylist
    if not _check_path_allowed(path):
        raise PermissionError(f"Path not allowed: {path}")

    # Safety Check 2: Monotonic Constraints
    _check_monotonic_safety(path, value, original_config)

    # Apply
    keys = path.strip("/").split("/")
    target = config
    for key in keys[:-1]:
        target = target.get(key, {})
    
    target[keys[-1]] = value

def _check_path_allowed(path: str) -> bool:
    # Check Denylist first
    for pattern in DENYLIST:
        if re.match(pattern, path):
            return False
    
    # Check Allowlist
    for pattern in ALLOWLIST:
        if re.match(pattern, path):
            return True
            
    return False

def _check_monotonic_safety(path: str, new_value: Any, original_config: Dict[str, Any]):
    constraint = MONOTONIC_CONSTRAINTS.get(path)
    if not constraint:
        return

    # Get original value
    keys = path.strip("/").split("/")
    target = original_config
    for key in keys:
        target = target.get(key)
        if target is None: break
    
    original_value = target

    if original_value is None:
        return 

    if constraint == "max" and new_value > original_value:
        raise PermissionError(f"Safety Violation: Cannot increase {path} ({new_value} > {original_value})")

def _calculate_hash(data: Any) -> str:
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()
