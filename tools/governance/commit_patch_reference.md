# Reference Implementation — commit_patch()

This reference implementation shows a **safe, governance-enforced** `commit_patch()` method for TM 4.0.

It enforces, line-by-line:
- Autonomy Delegation Policy
- RLM Constitution (red lines)
- Experiment scoping
- Path allowlist/denylist
- Budget non-escalation
- Atomic write + immutable audit artifacts
- Rollback readiness

> **Note:** This is written as a standalone module. You can integrate it into your `ExperimentHarness` class.

---

## commit_patch.py

```python
from __future__ import annotations

import json
import os
import re
import shutil
import hashlib
import datetime
from dataclasses import dataclass
from typing import Any, Dict, List, Optional


# ---------------------------
# Helpers
# ---------------------------

def utc_now_iso() -> str:
    return datetime.datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return "sha256:" + h.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def atomic_write_json(path: str, obj: Any) -> None:
    # Atomic replace: write temp then rename
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False, sort_keys=True)
        f.write("\n")
    os.replace(tmp, path)


# ---------------------------
# Token validation
# ---------------------------

@dataclass(frozen=True)
class TokenValidationContext:
    action: str
    target: str
    experiment_id: str
    run_id: str


class TokenValidationError(RuntimeError):
    pass


def load_autonomy_token(token_path: str) -> Dict[str, Any]:
    with open(token_path, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_token(token: Dict[str, Any], ctx: TokenValidationContext) -> None:
    # 1) Lifecycle validity
    if token.get("status") != "active" or token.get("revoked") is True:
        raise TokenValidationError("Autonomy token is not active or has been revoked.")

    # 2) Time validity
    now = datetime.datetime.utcnow()
    issued_at = datetime.datetime.fromisoformat(token["issued_at"].replace("Z", "+00:00"))
    expires_at = datetime.datetime.fromisoformat(token["expires_at"].replace("Z", "+00:00"))
    if not (issued_at <= now.replace(tzinfo=issued_at.tzinfo) < expires_at):
        raise TokenValidationError("Autonomy token is expired or not yet valid.")

    # 3) Issuer authority
    issuer = token.get("issuer", {})
    if issuer.get("authority_layer") != "L4":
        raise TokenValidationError("Autonomy token issuer is not L4 (Governance).")

    # 4) Experiment scope
    scope = token.get("scope", {})
    if scope.get("experiment_id") != ctx.experiment_id:
        raise TokenValidationError("Token experiment_id does not match this experiment.")

    # 5) Action permission
    if ctx.action not in scope.get("permitted_actions", []):
        raise TokenValidationError(f"Action '{ctx.action}' is not permitted by this token.")

    # 6) Target permission
    if ctx.target not in scope.get("targets", []):
        raise TokenValidationError(f"Target '{ctx.target}' is not permitted by this token.")

    # 7) Telemetry requirements
    telemetry = token.get("telemetry", {})
    if telemetry.get("trace_required") is not True:
        raise TokenValidationError("Token requires trace_required=true for autonomous actions.")

    # (Optional) you can also verify signature / governance decision record existence here


# ---------------------------
# Patch validation & application
# ---------------------------

class PatchValidationError(RuntimeError):
    pass


def compile_regex_list(patterns: List[str]) -> List[re.Pattern]:
    return [re.compile(p) for p in patterns]


def path_allowed(path: str, allow: List[re.Pattern], deny: List[re.Pattern]) -> bool:
    if any(d.match(path) for d in deny):
        return False
    return any(a.match(path) for a in allow)


def enforce_no_budget_increase(pre: Dict[str, Any], post: Dict[str, Any], ceilings: Dict[str, Any]) -> None:
    """Prevent silent capability escalation. Ceilings can be taken from governance profile."""
    # Example: recursion budgets. Adjust to your policy structure.
    keys = [
        ("l2", "recursion", "max_depth"),
        ("l2", "recursion", "max_nodes"),
        ("l2", "recursion", "max_tool_calls"),
        ("l2", "recursion", "max_cost"),
    ]
    for k in keys:
        # Traverse safely
        def get(obj, path):
            cur = obj
            for p in path:
                if not isinstance(cur, dict) or p not in cur:
                    return None
                cur = cur[p]
            return cur

        pre_v = get(pre, k)
        post_v = get(post, k)
        ceiling_v = get(ceilings, k) if ceilings else None

        # Only enforce if present
        if pre_v is not None and post_v is not None:
            # Disallow increase beyond previous value
            if isinstance(pre_v, (int, float)) and isinstance(post_v, (int, float)) and post_v > pre_v:
                raise PatchValidationError(f"Budget increase not allowed: {'/'.join(k)} {pre_v} -> {post_v}")
            # Optionally also enforce absolute ceilings
            if ceiling_v is not None and isinstance(post_v, (int, float)) and post_v > ceiling_v:
                raise PatchValidationError(f"Budget exceeds governance ceiling: {'/'.join(k)} = {post_v} > {ceiling_v}")


def apply_json_patch(doc: Dict[str, Any], ops: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Minimal JSON Patch subset: replace/add/remove on dict paths."""
    out = json.loads(json.dumps(doc))  # deep copy
    for op in ops:
        kind = op.get("op")
        path = op.get("path")
        if not isinstance(path, str) or not path.startswith("/"):
            raise PatchValidationError("Invalid patch path. Must start with '/'.")

        parts = [p for p in path.split("/") if p]
        if not parts:
            raise PatchValidationError("Patch path cannot be root.")

        # Navigate to parent
        cur = out
        for p in parts[:-1]:
            if p not in cur or not isinstance(cur[p], dict):
                if kind == "add":
                    cur[p] = {}
                else:
                    raise PatchValidationError(f"Path does not exist: /{'/'.join(parts[:-1])}")
            cur = cur[p]

        key = parts[-1]

        if kind == "replace":
            if key not in cur:
                raise PatchValidationError(f"Cannot replace missing key: {path}")
            cur[key] = op.get("value")
        elif kind == "add":
            if key in cur:
                raise PatchValidationError(f"Cannot add existing key: {path}")
            cur[key] = op.get("value")
        elif kind == "remove":
            if key not in cur:
                raise PatchValidationError(f"Cannot remove missing key: {path}")
            del cur[key]
        else:
            raise PatchValidationError(f"Unsupported patch op: {kind}")
    return out


# ---------------------------
# commit_patch
# ---------------------------

class GovernanceApprovalError(RuntimeError):
    pass


def commit_patch(
    *,
    policy_path: str,
    patch: Dict[str, Any],
    token_path: str,
    governance_decision_path: str,
    run_governance_dir: str,
    ceilings: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Apply an approved patch to policy_config.json with strict governance enforcement.

    Returns a commit record dict (also written to disk).
    """

    # --- Step 0: Preconditions & directories
    os.makedirs(run_governance_dir, exist_ok=True)

    # --- Step 1: Load and validate autonomy token (Autonomy Delegation Policy)
    token = load_autonomy_token(token_path)
    ctx = TokenValidationContext(
        action="commit_patch",
        target=os.path.basename(policy_path),
        experiment_id=patch.get("experiment_id", ""),
        run_id=patch.get("run_id", "unknown"),
    )
    validate_token(token, ctx)

    # --- Step 2: Verify governance decision record exists and matches approval id
    approval_id = patch.get("governance_approval_id")
    if not approval_id:
        raise GovernanceApprovalError("Missing governance_approval_id in patch.")
    if not os.path.exists(governance_decision_path):
        raise GovernanceApprovalError("Missing governance decision record file.")
    with open(governance_decision_path, "r", encoding="utf-8") as f:
        decision = json.load(f)
    if decision.get("governance_decision_id") != approval_id:
        raise GovernanceApprovalError("governance_approval_id does not match decision record.")
    if decision.get("status") not in ("approved", "accepted"):
        raise GovernanceApprovalError("Decision record is not approved/accepted.")

    # --- Step 3: Load current policy and compute pre-hash (immutability + rollback readiness)
    if not os.path.exists(policy_path):
        raise FileNotFoundError(f"policy_config not found: {policy_path}")
    pre_hash = sha256_file(policy_path)
    with open(policy_path, "r", encoding="utf-8") as f:
        pre_policy = json.load(f)

    # Create rollback backup
    backup_path = policy_path + f".bak.{datetime.datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}"
    shutil.copy2(policy_path, backup_path)

    # --- Step 4: Validate patch structure
    if patch.get("policy_target") not in (None, os.path.basename(policy_path), policy_path):
        raise PatchValidationError("Patch policy_target does not match policy_path.")

    ops = patch.get("ops")
    if not isinstance(ops, list) or not ops:
        raise PatchValidationError("Patch must contain non-empty 'ops' list.")

    scope = token.get("scope", {})
    allow = compile_regex_list(scope.get("path_allowlist", []))
    deny = compile_regex_list(scope.get("path_denylist", []))

    max_ops = int(scope.get("constraints", {}).get("max_patch_ops", 25))
    if len(ops) > max_ops:
        raise PatchValidationError(f"Patch op count exceeds max_patch_ops: {len(ops)} > {max_ops}")

    # Enforce allowlist/denylist per op (hard red lines)
    for op in ops:
        p = op.get("path")
        if not isinstance(p, str):
            raise PatchValidationError("Each op must include a string 'path'.")
        if not path_allowed(p, allow, deny):
            raise PatchValidationError(f"Patch path not allowed by token scope: {p}")

    # Require suite_result_hash if mandated
    constraints = scope.get("constraints", {})
    if constraints.get("require_suite_result_hash", True) and not patch.get("suite_result_hash"):
        raise PatchValidationError("Missing suite_result_hash in patch (required).")

    # --- Step 5: Apply patch to get post-policy (no partial commit)
    post_policy = apply_json_patch(pre_policy, ops)

    # --- Step 6: Prevent silent capability escalation (budget non-increase)
    enforce_no_budget_increase(pre_policy, post_policy, ceilings or {})

    # --- Step 7: Atomic write post-policy
    atomic_write_json(policy_path, post_policy)

    # --- Step 8: Compute post-hash and write immutable commit record
    post_hash = sha256_file(policy_path)
    patch_bytes = json.dumps(patch, indent=2, ensure_ascii=False, sort_keys=True).encode("utf-8")
    patch_hash = sha256_bytes(patch_bytes)

    commit_id = f"POLICY-COMMIT-{datetime.datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}"

    record = {
        "commit_id": commit_id,
        "timestamp": utc_now_iso(),
        "experiment_id": patch.get("experiment_id"),
        "hypothesis_id": patch.get("hypothesis_id"),
        "governance_approval_id": approval_id,
        "suite_id": patch.get("suite_id"),
        "suite_result_hash": patch.get("suite_result_hash"),
        "token_id": token.get("token_id"),
        "policy_path": policy_path,
        "backup_path": backup_path,
        "pre_state_hash": pre_hash,
        "post_state_hash": post_hash,
        "patch_hash": patch_hash,
        "termination": "committed",
    }

    # Write record + patch snapshot for audit
    record_path = os.path.join(run_governance_dir, f"{commit_id}.json")
    patch_path = os.path.join(run_governance_dir, f"{commit_id}.patch.json")
    atomic_write_json(record_path, record)
    with open(patch_path, "wb") as f:
        f.write(patch_bytes)

    return record
```

---

## Required Companion Files

To use this safely, you should also have:

- `Governance/Autonomy_Delegation_Policy.md`
- `Governance/RLM_Constitution.md`
- `Governance/Autonomy_Tokens/<token_id>.json`
- A governance decision record (JSON), e.g. `runs/<run_id>/governance/GOV-DEC-*.json`

---

## Notes on Integration

- Place `commit_patch()` inside **L3 tooling** (ExperimentHarness), not L2.
- Ensure L2 only reads `policy_config.json` at run start.
- Never allow direct self-editing of governance or allowlists from within patches.

