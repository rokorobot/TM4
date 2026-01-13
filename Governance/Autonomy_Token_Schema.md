# Autonomy Token Schema (L4)

**Status:** Normative
**Authority:** L4 Governance
**Applies to:** All A2/A3 Autonomy Requests

## 1. Purpose
Defines the cryptographic token format required to authorize autonomous changes to the system configuration.

## 2. Token Structure

```json
{
  "token_id": "uuid",
  "issuer": "L4_Governance_Engine",
  "issued_at": "ISO-8601",
  "expires_at": "ISO-8601",
  "grantee": {
    "run_id": "uuid",
    "experiment_id": "TM4-EXP-RLM-OPT-001"
  },
  "scope": {
    "target_file": "policy_config.json",
    "allow_paths": [
      "/l2/decomposition/*",
      "/l2/recursion/*"
    ],
    "deny_paths": [
      "/l4/*",
      "/governance/*"
    ],
    "max_budget_increase": 0.0
  },
  "signature": "sha256_signature_of_content_plus_secret"
}
```

## 3. Validation Rules
1.  **Existence:** Token must be present in the `commit_patch` request.
2.  **Expiration:** `expires_at` must be in the future.
3.  **Experiment Match:** `grantee.experiment_id` must match the patch request.
4.  **Scope Enforcement:** All patch operations must fall within `allow_paths` and outside `deny_paths`.
5.  **Signature:** Must be valid (mocked for MVP).

## 4. Lifecycle
-   **Active:** Issued and within validity window.
-   **Expired:** Past `expires_at`.
-   **Revoked:** Explicitly invalidated by L4 (checked against revocation list).
