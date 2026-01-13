# Autonomy Delegation Policy (L4)

**Status:** Normative
**Authority:** L4 Governance
**Applies to:** All Autonomous Agents & RLM Instances

## 1. Core Principles
1.  **Autonomy is never implicit.** It must be explicitly granted via a **Delegation Token**.
2.  **Self-programming is never ungated.** Every code change requires a specific scope and budget.
3.  **Revocability is absolute.** L4 retains the right to revoke autonomy at any instant.

## 2. Autonomy Levels

| Level | Name | Description | Requires |
| :--- | :--- | :--- | :--- |
| **A0** | **Direct Execution** | No autonomy. 1:1 prompt-to-action. | User Prompt |
| **A1** | **Recursive Reasoning** | RLM enabled. Read-only workspace access. | `RLM_Constitution` Check |
| **A2** | **Self-Optimization** | Can modify *local* code/plans to improve performance. | **Delegation Token (Scoped)** |
| **A3** | **Self-Programming** | Can modify architecture or system prompts. | **Human Approval (Explicit)** |

## 3. The Delegation Token
To operate at **A2** or higher, an agent must possess a valid Delegation Token containing:
-   **`scope_id`**: What specific component/task is open for modification.
-   **`budget_limit`**: Max cost/tokens allowed.
-   **`expiry`**: Timestamp when autonomy expires.
-   **`signature`**: L4 Governance cryptographic signature.

## 4. Revocation Protocol
1.  **Automatic:** If `RecursionConstitution` limits are breached.
2.  **Manual:** If L4 Governance issues a `REVOKE` command.
3.  **Expiry:** When the token timestamp passes.

## 5. Incident Handling
Any attempt to act outside the granted scope is treated as a **Security Incident**.
-   **Action:** Immediate Freeze.
-   **Log:** `Governance/incidents.log`.
-   **Review:** Required before unlocking.

> **"Trust, but verify. Then verify again."**
