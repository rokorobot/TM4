# Governance / OPS

## Purpose

The `Governance/OPS/` directory contains **operational knowledge required to run Thinking Machine 4.0 safely and correctly in real-world environments**.

OPS documents describe **environmental, platform, and runtime constraints** that affect governance correctness **without being part of governance logic itself**.

> OPS exists to prevent real-world execution details from silently undermining governance guarantees.

---

## What OPS Is

OPS is the **operational safety layer** between:
- Governance theory (policies, autonomy, invariants)
- The physical reality of operating systems, filesystems, runtimes, and deployment environments

OPS answers the question:

> *“What must operators and agents know about the environment so governance remains truthful?”*

---

## What Belongs in OPS

Include documentation for:

### 1. Platform-specific behavior
Examples:
- Windows file locking semantics
- Linux vs Windows atomic rename guarantees
- macOS fsync or signal handling differences
- Filesystem quirks affecting atomicity or durability

### 2. Operational invariants
Rules that must hold for governance to function correctly, such as:
- Status files must be written atomically
- Audit logging failures must not halt execution
- Control commands must be idempotent
- Dashboard readers must never hold persistent file handles

### 3. Known failure modes & mitigations
Examples:
- Transient OS-level locks
- Clock skew handling
- Process restarts and partial writes
- Safe degradation behaviors

### 4. Operator runbook knowledge
Information required to:
- Diagnose incidents
- Interpret warnings correctly
- Avoid “fixing” intentional safeguards
- Understand why certain defensive code exists

---

## What Does *Not* Belong in OPS

❌ Governance rules or decision logic  
❌ Autonomy algorithms  
❌ Policy definitions  
❌ Experiment designs or results  
❌ Architectural blueprints  

Those belong in:
- `Governance/Policies/`
- `Architecture/`
- `Experiments/`
- `Foundations/`

---
## OPS Index

| Document | Severity |
|--------|----------|
| ATOMIC_WRITE_GUARANTEES | MUST |
| WINDOWS_FILE_LOCKING | MUST |
| CONTROL_ENDPOINT_IDEMPOTENCY | MUST |
| AUDIT_LOGGING_FAILURES | MUST |
| CLOCK_SKEW_AND_UTC | WARN |
| SIGNAL_HANDLING_WINDOWS_VS_LINUX | WARN |

---

## Why OPS Lives Under Governance

Operational failures can **invalidate governance correctness**.

Examples:
- If status writes fail → dashboard lies → operator decisions are unsafe
- If pause/resume is unreliable → autonomy safety is compromised
- If audit logs block execution → governance availability is broken

OPS documents **constraints that governance assumes are satisfied**.

---

## Severity Levels (Recommended)

OPS documents may optionally declare a severity level:

- **INFO** – Informational, awareness only
- **WARN** – Known risk with safe mitigation
- **MUST** – Required for correct or safe operation

Example:
```md
Severity: MUST
