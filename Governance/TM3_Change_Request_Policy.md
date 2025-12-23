# Thinking Machine 3.0 — Change Request Policy

> **Status:** Normative governance policy  
> **Audience:** System architects, governance authorities, auditors  
> **Purpose:** This document defines how changes to Thinking Machine 3.0 are proposed, evaluated, approved, deployed, or rejected.
>
> This policy is the formal interface between **L3 Metacognition** and **L4 Governance**.

This document MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Design_Rationale.md
- TM3_Architecture_L1-L4.md
- TM3_L3_Metacognitive_Layer_Deep_Dive.md
- TM3_L4_Governance_Identity_Layer_Deep_Dive.md
- TM3_Governance_Value_Registry.md
- TM3_Governance_Framework.md

---

## 1. Purpose of the Change Request (CR) Policy

The Change Request Policy exists to:

- prevent uncontrolled system evolution,
- ensure all changes are evidence-driven,
- enforce value and identity constraints,
- preserve auditability and reversibility.

No persistent system change is valid unless processed through this policy.

---

## 2. Definition of a Change Request

A **Change Request (CR)** is a formal proposal to modify any of the following:

- prompts or reasoning strategies
- evaluation logic or metrics
- metacognitive heuristics
- architectural configurations
- governance-related parameters

Temporary or experimental changes outside this policy are prohibited.

---

## 3. Who May Initiate a Change Request

- **L3 Metacognitive Layer** may generate CR proposals
- **Human operators** may submit CRs directly
- **L2 and L1** are not permitted to initiate CRs

All CRs must be explicit, versioned artifacts.

---

## 4. Required Contents of a Change Request

Each CR MUST include:

- Change Request ID
- Description of proposed change
- Motivation and evidence
- Affected layer(s)
- Risk classification (Low / Medium / High)
- Evaluation plan
- Rollback strategy
- Compatibility assessment with Core Definition

Incomplete CRs are invalid.

---

## 5. Risk Classification

CRs are classified as:

### 5.1 Low Risk
- reversible
- non-value-affecting
- limited scope

### 5.2 Medium Risk
- affects reasoning structure or evaluation
- may influence behavior patterns

### 5.3 High Risk
- value-adjacent
- identity-affecting
- scope-expanding

Risk classification determines review rigor.

---

## 6. Review and Approval Process

| Risk Level | Review Required | Approval Authority |
|----------|----------------|-------------------|
| Low | L3 Review | Auto-approval permitted |
| Medium | Governance Review | Designated Reviewer |
| High | Full L4 Review | Governance Authority |

No CR may bypass its required review stage.

---

## 7. L4 Clearance Requirement (Non-Negotiable)

No Change Request that affects persistent behavior, values,
identity boundaries, or cross-run learning MAY be deployed
without explicit L4 Governance clearance.

---

## 8. Deployment Rules

Approved CRs:

- are deployed via controlled mechanisms only,
- must support canary or staged rollout,
- must remain fully reversible.

Direct production mutation is prohibited.

---

## 9. Rollback and Failure Handling

Each CR MUST define:

- rollback trigger conditions,
- rollback execution steps,
- post-rollback review procedure.

Rollback is mandatory on:
- regression,
- safety signal,
- governance violation.

---

## 10. Rejected Change Requests

Rejected CRs:

- must be recorded,
- must include rationale,
- may not be resubmitted unchanged.

Rejected CRs remain part of the governance record.

---

## 11. Audit and Traceability

All CRs must be:

- uniquely identifiable,
- time-stamped,
- linked to evaluation evidence,
- traceable across versions.

Untraceable changes invalidate compliance.

---

## 12. Architectural Invariants

The following invariants must always hold:

- No change without a CR
- No CR without evidence
- No approval without authority
- No deployment without rollback

Violation of any invariant invalidates TM 3.0 compliance.

---

## Status

- Change Request policy defined: ✔
- Ready for governed system evolution: ✔
