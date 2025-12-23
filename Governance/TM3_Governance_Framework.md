# Thinking Machine 3.0 — Governance Framework

> **Status:** Normative governance framework  
> **Audience:** Governance authorities, system architects, auditors  
> **Purpose:** This document defines the overall governance structure, authority model, and decision-making processes for Thinking Machine 3.0.
>
> The Governance Framework specifies *how governance operates*.  
> The Value Registry specifies *what governance protects*.

This document MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Design_Rationale.md
- TM3_L4_Governance_Identity_Layer_Deep_Dive.md
- TM3_Governance_Value_Registry.md

---

## 1. Purpose of the Governance Framework

The Governance Framework exists to:

- define authority boundaries,
- formalize decision-making processes,
- ensure accountability and auditability,
- prevent informal or implicit control structures.

Governance is treated as a **system function**, not an organizational afterthought.

---

## 2. Relationship to the Value Registry (Non-Redundancy Statement)

This document is **not redundant** with `TM3_Governance_Value_Registry.md`.

The distinction is explicit:

| Document | Governs |
|--------|--------|
| **Value Registry** | *What must never change* (values, priorities, prohibitions) |
| **Governance Framework** | *How decisions are made and enforced* |
| **Change Request Policy** | *How change proposals flow* |
| **Review Protocols** | *Who reviews what, when, and how* |

Removing either document would create a governance gap.

---

## 3. Governance Authority Model

TM 3.0 governance follows a **layered authority model**:

- **L4 Governance** holds final authority
- **L3 Metacognition** may propose changes
- **L2 and L1** may not initiate governance actions

No lower layer may bypass or override governance decisions.

---

## 3.5 Mapping: L4 Responsibilities to Governance Enforcement

| L4 Responsibility  | Governance Mechanism |
|------------------  |---------------------|
| Value stability    | Value Registry + CR + Change Log |
| Identity invariants | Incident Reports + Governance Review |
| Absolute veto power | Review Protocols (Governance Authority) |
| Drift intolerance | Incident Reports (Critical severity) |
| Human-in-the-loop | Review Protocols + Attribution rules |

---

## 4. Governance Roles

The following roles are recognized at the system level:

- **Governance Authority**
  - approves or rejects high-impact changes
  - enforces value constraints
- **Reviewers**
  - evaluate proposals and incidents
- **System Operators**
  - execute approved actions
- **Auditors**
  - inspect compliance and traceability

Roles may be held by individuals or committees, but responsibilities must be explicit.

---

## 5. Decision Domains

Governance decisions apply to the following domains:

- system values and priorities
- architectural invariants
- metacognitive change approval
- experiment risk classification
- incident response and remediation

Each domain has defined review thresholds.

---

## 6. Decision Types

Governance decisions fall into three categories:

1. **Routine**
   - low-risk, reversible
   - may proceed with notification

2. **Restricted**
   - medium-risk
   - require explicit review

3. **Critical**
   - high-risk or value-affecting
   - require formal approval and documentation

Decision classification determines process rigor.

---

## 7. Governance Records and Traceability

All governance actions must produce a record including:

- decision type
- rationale
- approving authority
- affected artifacts
- date and version references

Unrecorded governance actions are invalid.

---

## 8. Enforcement and Escalation

If governance rules are violated:

1. Action is halted
2. Incident is recorded
3. Governance review is triggered
4. Remediation or rollback is executed

Silent non-compliance is treated as a critical failure.

---

## 9. Review and Amendment

The Governance Framework itself:

- may be amended only under L4 authority,
- requires explicit rationale and impact analysis,
- must preserve all governance invariants.

---

## Governance Invariants

The following invariants must always hold:

- Governance authority is explicit
- Values override optimization
- Decisions are auditable
- Human authority is preserved

Violation of any invariant invalidates TM 3.0 compliance.

---

## Status

- Governance framework defined: ✔
- Ready for change-control and incident management: ✔
