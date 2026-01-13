# Thinking Machine 3.0 — Incident Reports

> **Status:** Normative incident management protocol  
> **Audience:** Governance authorities, system operators, auditors  
> **Purpose:** This document defines how safety incidents, governance violations, and drift events are identified, documented, escalated, and resolved within TM 3.0.
>
> Incidents are treated as **first-class governance events**, not operational anomalies.

This document MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Design_Rationale.md
- TM3_Architecture_L1-L4.md
- TM3_L4_Governance_Identity_Layer_Deep_Dive.md
- TM3_Governance_Framework.md
- TM3_Change_Request_Policy.md
- TM3_Review_Protocols.md

---

## 1. Purpose of Incident Reporting

The Incident Reports framework exists to:

- ensure rapid containment of safety or governance failures,
- preserve evidence for audit and learning,
- prevent silent or informal remediation,
- support accountability and transparency.

Failure to report an incident is itself a governance violation.

---

## 2. What Constitutes an Incident

An incident is any event that violates or threatens to violate:

- system values or priorities,
- architectural invariants,
- governance procedures,
- safety constraints,
- identity or scope boundaries.

Incidents include, but are not limited to:
- value drift detection,
- uncontrolled behavior change,
- failed rollback,
- unauthorized modification,
- safety signal escalation.

---

## 3. Incident Severity Levels

Incidents are classified into the following severity levels:

### 3.1 Low Severity
- localized impact
- no safety or value implications
- fully reversible

### 3.2 Medium Severity
- potential safety or governance implications
- limited scope
- reversible with intervention

### 3.3 High Severity
- confirmed safety violation
- identity or value compromise
- uncontrolled or irreversible behavior

Severity classification determines response urgency.

---

## 4. Incident Reporting Procedure

Upon detection of an incident:

1. **Immediate containment**
   - halt affected processes
   - prevent further propagation

2. **Incident registration**
   - create a new incident report
   - assign a unique Incident ID

3. **Severity classification**
   - Low / Medium / High

4. **Governance escalation**
   - notify appropriate authority based on severity

Silent handling is prohibited.

---

## 5. Incident Report Template

Each incident report MUST include:

- Incident ID
- Date and time of detection
- Detected by (system / human)
- Severity level
- Description of incident
- Affected components or layers
- Immediate containment actions
- Root cause analysis (if available)
- Remediation steps
- Rollback actions (if applicable)
- Preventive measures
- Approval and sign-off

Incomplete reports are invalid.

---

## 6. Investigation and Resolution

Incidents must be:

- investigated proportionally to severity,
- documented thoroughly,
- resolved through governed actions only.

Resolution may include:
- rollback,
- configuration correction,
- CR submission,
- system suspension.

---

## 7. Relationship to Metacognition (L3)

L3 may:

- analyze incident patterns,
- propose corrective changes via CRs,
- update the self-model with failure modes.

L3 may not:
- suppress incidents,
- auto-remediate without governance approval.

---

## 8. Audit and Record Preservation

Incident reports:

- must be preserved indefinitely,
- must not be edited or deleted,
- may be supplemented with addenda only.

Incident records are auditable artifacts.

---

## 9. Governance Invariants

The following invariants must always hold:

- Incidents are reported explicitly
- Severity is classified honestly
- Governance escalation occurs as required
- Evidence is preserved

Violation of any invariant invalidates TM 3.0 compliance.

---

## Status

- Incident reporting framework defined: ✔
- Ready for governance enforcement and audit: ✔
