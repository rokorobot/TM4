# Thinking Machine 3.0 — Review Protocols

> **Status:** Normative governance procedure  
> **Audience:** Governance authorities, reviewers, auditors  
> **Purpose:** This document defines who reviews what, at which risk level, and how review decisions are conducted and recorded within TM 3.0.
>
> Review Protocols ensure that governance decisions are consistent, accountable, and auditable.

This document MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Design_Rationale.md
- TM3_Architecture_L1-L4.md
- TM3_Governance_Framework.md
- TM3_Governance_Value_Registry.md
- TM3_Change_Request_Policy.md

---

## 1. Purpose of Review Protocols

Review Protocols exist to:

- formalize review authority,
- standardize decision procedures,
- prevent informal or ad-hoc approvals,
- ensure traceability of governance decisions.

No review is valid unless conducted according to these protocols.

---

## 2. Review Scope

Reviews are required for:

- Change Requests (CRs)
- High-risk experiments
- Governance amendments
- Incident resolution actions
- Identity or value-adjacent proposals

Routine operations outside these scopes do not require formal review.

---

## 3. Reviewer Roles

The following reviewer roles are recognized:

### 3.1 Designated Reviewer
- Authorized to review Low and Medium risk items
- Must be independent of the proposer

### 3.2 Governance Reviewer
- Authorized to review Medium and High risk items
- Operates under L4 authority

### 3.3 Governance Authority
- Holds final decision power
- Required for High risk and identity-affecting decisions

Role assignment must be explicit and recorded.

---

## 4. Risk-Based Review Matrix

| Risk Level | Reviewers Required | Decision Authority |
|----------|--------------------|-------------------|
| Low | Designated Reviewer | Approval / Reject |
| Medium | Governance Reviewer | Approval / Escalate |
| High | Governance Authority | Approve / Reject |

No reviewer may approve beyond their authorized risk level.

Governance Authority decisions represent L4 authority
and may not be overridden by any lower review body.

---

## 5. Review Process

Each review MUST include:

1. Verification of completeness
2. Consistency check against Value Registry
3. Risk assessment validation
4. Evaluation of rollback and failure handling
5. Final decision with rationale

Reviews must be documented in writing.

---

## 6. Review Outcomes

Permissible outcomes:

- **Approved**
- **Approved with Conditions**
- **Rejected**
- **Escalated**

Conditional approvals must specify required follow-up actions.

---

## 7. Independence and Conflict of Interest

- Reviewers must not evaluate their own proposals
- Conflicts of interest must be disclosed
- Violations invalidate the review

Independence is mandatory.

---

## 8. Documentation and Traceability

Each review record must include:

- Item reviewed (CR ID, Experiment ID, etc.)
- Risk classification
- Reviewer(s)
- Decision
- Rationale
- Date and version references

Unrecorded reviews are invalid.

---

## 9. Appeals and Re-Review

Rejected items may be resubmitted only if:

- materially changed,
- addressing the stated rejection reasons.

Appeals do not bypass governance authority.

---

## 10. Governance Invariants

The following invariants must always hold:

- Review authority is explicit
- Decisions are documented
- Values override convenience
- Human authority is preserved

Violation of any invariant invalidates TM 3.0 compliance.

---

## Status

- Review protocols defined: ✔
- Ready for governed review operations: ✔
