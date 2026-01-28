# Governance — Thinking Machine 4.0

> **Authority Level:** Highest (L4 — Governance & Identity)  
> **Audience:** Project maintainers, reviewers, safety leads  
> **Purpose:** This directory defines how authority, values, and controlled change operate within Thinking Machine 4.0.

The **Governance/** directory encodes *who may decide what*, *how change is approved*, and *how drift or incidents are handled*.
Governance is a **first-class system component**, not an afterthought.

Operational constraints documented in Governance/OPS/ are normative for safe execution and must be respected by operators, agents, and deployments
---

## Normative Authority Anchor

The ultimate source of governance authority, identity invariants,
and veto power is defined in:

- `Architecture/L4/TM3_L4_Governance_Identity_Layer_Deep_Dive.md`

All governance artifacts in this directory exist to *enforce*,
not reinterpret, the constraints defined at L4.

---

## Governance Principle

> **No capability change without governance.  
> No governance without traceability.**

Governance exists to preserve:
- system identity,
- value alignment,
- safety invariants,
- long-term interpretability.

---

## What Lives in Governance

```
 Governance/
 ├── README.md
 ├── Value_Registry.md
 ├── Governance_Framework.md
 ├── Change_Request_Policy.md
 ├── Review_Protocols.md
 ├── Regression_Invalidation_Rules.md
 ├── Governance_Change_Log.md
 ├── OPS/                          # Operational constraints (MUST READ)
 │   ├── README.md
 │   ├── ATOMIC_WRITE_GUARANTEES.md
 │   ├── WINDOWS_FILE_LOCKING.md
 │   ├── CONTROL_ENDPOINT_IDEMPOTENCY.md
 │   ├── AUDIT_LOGGING_FAILURES.md
 │   ├── CLOCK_SKEW_AND_UTC.md
 │   └── SIGNAL_HANDLING_WINDOWS_VS_LINUX.md
 ├── GOVERNANCE_WORKFLOWS.md        # Operational procedures (NEW)
 └── Incident_Reports/
     └── README.md

```

---

## Role of Each Artifact

### Value_Registry.md
Defines:
- core values and priorities
- non-negotiable invariants
- prohibited value patterns

This is the **highest-authority document** in Governance.

---

### Governance_Framework.md
Defines:
- governance structure
- decision classes
- escalation paths
- enforcement mechanisms

This document explains **how governance operates**.

---

### Change_Request_Policy.md
Defines:
- what constitutes a change
- risk classification
- proposal and approval flow
- rollback requirements

This is the **formal interface between learning and change**.

---

### Review_Protocols.md
Defines:
- reviewer roles
- independence requirements
- review procedures by risk class
- documentation standards

This prevents rubber-stamp approvals.

---

### Regression_Invalidation_Rules.md
Defines:
- objective pass/fail criteria for baseline behavior
- automatic invalidation conditions for L1 and L3 regressions
- enforcement rules tied to accepted experiments

This document acts as the system’s **architectural immune system**:
it specifies when a run, claim, or baseline must be rejected without discretion.

---

### Governance_Change_Log.md
Provides:
- an immutable record of governance-level changes
- timestamps, rationale, and authority

Governance without memory is not governance.

---

### GOVERNANCE_WORKFLOWS.md
Defines:
- procedures for control plane operations
- OPS verification steps
- freeze discipline enforcement
- incident reporting flow

This is the **operational manual** for governance.

---

### Incident_Reports/
Handles:
- safety incidents
- governance violations
- drift events
- corrective actions

Incidents are **explicitly documented**, never hidden.

---

### OPS/ (Operational Constraints)
Documents:
- Platform-specific behavior (Windows file locking, signal handling)
- Operational invariants (atomic writes, idempotency, audit failures)
- Known failure modes and mitigations
- Runbook knowledge for operators

**Critical**: OPS documents define **environmental constraints that governance assumes are satisfied**.

See [`OPS/README.md`](file:///c:/Projects/Thinking%20Machine%204.0/ThinkingMachine-4.0-main/Governance/OPS/README.md) for complete documentation.

**Severity levels**:
- **MUST**: Required for correct/safe operation
- **WARN**: Known risk with safe mitigation
- **INFO**: Awareness only

---

## Authority and Conflict Resolution

If a conflict exists between:
- Governance and Architecture → **Governance prevails**
- Governance and Experiments → **Governance prevails**
- Governance and MVP → **Governance prevails**

Only **Foundations/** may override Governance.

---

## What Does *Not* Belong Here

The following must **not** appear in Governance:

- implementation code
- architectural design details
- experiment execution data
- publishing narratives

Those belong in their respective directories.

---

## Change Discipline

Changes to Governance documents:

- are rare by design
- require explicit review
- must be logged in Governance_Change_Log.md
- must preserve all higher-order invariants

Governance evolves slowly and deliberately.

---

## Relationship to TM 3.0 Layers

| Layer | Governance Interaction |
|-----|------------------------|
| **L1** | None |
| **L2** | None |
| **L3** | May propose changes |
| **L4** | Approves, rejects, or rolls back changes |

Governance **never executes**.
Execution **never governs**.

---

## Final Note

The Governance directory exists to ensure that:

> **TM 3.0 can improve its reasoning  
> without losing control over values, identity, or safety.**

Treat governance artifacts as system-critical infrastructure.
