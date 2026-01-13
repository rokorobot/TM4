# Thinking Machine 3.0 — Decision Classes

> **Status:** Normative governance taxonomy  
> **Audience:** Governance authorities, reviewers, system architects  
> **Purpose:** This document defines the classes of decisions recognized within Thinking Machine 3.0, their scope, and their governance implications.
>
> Decision Classes define **what kinds of decisions exist** within the system.  
> They do **not** define how decisions are processed or approved — those mechanisms are governed by existing governance policies.

This document MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Governance_Value_Registry.md
- TM3_Governance_Framework.md
- TM3_Change_Request_Policy.md
- TM3_Review_Protocols.md

---

## 1. Purpose of Decision Classification

Decision classification exists to:

- make decision types explicit and non-ambiguous,
- prevent authority creep and category confusion,
- simplify governance review and risk assessment,
- enable consistent decision handling at scale.

Decision classes are **descriptive**, not procedural.

---

## 2. Classification Principles

- Every governed action maps to **exactly one primary decision class**
- Decision class determines:
  - applicable governance policies
  - expected review rigor
  - escalation expectations
- Decision classes do **not** grant authority
- Decision classes do **not** override risk classification
- Values defined in the Governance Value Registry override all classes

---

## 3. Decision Classes

### 3.1 Architectural Decisions

**Definition:**  
Decisions that modify or constrain the structural design of Thinking Machine 3.0.

**Examples:**
- Changes to L1–L4 layer boundaries
- Introduction or modification of architectural invariants
- Reassignment of layer responsibilities

**Characteristics:**
- High systemic impact
- Long-lived effects
- Often identity-adjacent

**Governance Notes:**
- Typically Medium to High risk
- Always subject to the Change Request Policy
- Frequently require L4 Governance involvement

---

### 3.2 Metacognitive Decisions

**Definition:**  
Decisions that affect how the system evaluates, compares, or improves its reasoning strategies.

**Examples:**
- Introduction of new evaluation heuristics
- Modification of reasoning comparison logic
- Changes to learning-loop mechanisms

**Characteristics:**
- Evidence-driven
- Iterative by nature
- Central to system evolution

**Governance Notes:**
- Initiated primarily by L3 Metacognition
- Must be fully reversible
- Governed strictly via Change Requests

---

### 3.3 Experimental Decisions

**Definition:**  
Decisions related to the design, execution, evaluation, or retirement of experiments.

**Examples:**
- Experiment approval or rejection
- Evaluation suite assignment
- Experiment termination or extension

**Characteristics:**
- Time-bounded
- Hypothesis-driven
- May involve controlled risk

**Governance Notes:**
- Governed under the Experiments framework
- High-risk experiments require governance review
- Experimental freedom does not override values

---

### 3.4 Safety and Risk Decisions

**Definition:**  
Decisions addressing safety, misuse prevention, failure handling, or risk mitigation.

**Examples:**
- Emergency rollback
- Kill-switch activation
- Risk reclassification following incidents

**Characteristics:**
- Time-sensitive
- Conservative by default
- Override-capable

**Governance Notes:**
- Safety has absolute priority
- May bypass normal sequencing in emergencies
- Must always be recorded post hoc

---

### 3.5 Governance Decisions

**Definition:**  
Decisions that modify governance structures, policies, or enforcement mechanisms.

**Examples:**
- Amendments to governance documents
- Changes to authority models or roles
- Modifications to review or enforcement protocols

**Characteristics:**
- Rare
- High scrutiny
- System-defining

**Governance Notes:**
- Require explicit L4 Governance Authority approval
- Full documentation and rationale mandatory
- Retroactive application is prohibited

---

### 3.6 Semantic and Documentation Decisions

**Definition:**  
Decisions affecting definitions, terminology, or authoritative documentation.

**Examples:**
- Clarifications to the Core Definition
- Terminology standardization
- Updates to reference documents

**Characteristics:**
- Low operational risk
- High interpretive impact

**Governance Notes:**
- May be Low or Medium risk
- Must preserve semantic stability
- Silent or implicit redefinition is prohibited

---

### 3.7 Operational Decisions (Non-Governed)

**Definition:**  
Routine execution actions that do not modify system behavior, values, or structure.

**Examples:**
- Running approved experiments
- Executing approved deployments
- Performing audits or monitoring tasks

**Characteristics:**
- Procedural
- Reversible
- Non-normative

**Governance Notes:**
- Do not require Change Requests
- Do not constitute system change
- Remain subject to audit

---

## 4. Mapping to Governance Processes

| Decision Class | Change Request Required | Formal Review Required |
|---------------|------------------------|------------------------|
| Architectural | Yes | Yes |
| Metacognitive | Yes | Yes |
| Experimental | Sometimes | Risk-dependent |
| Safety / Risk | Yes (post hoc if urgent) | Yes |
| Governance | Yes | Always |
| Semantic / Documentation | Sometimes | Risk-dependent |
| Operational | No | No |

---

## 5. Decision Invariants

The following invariants must always hold:

- Every governed action has an explicit decision class
- Decision class does not imply approval or authority
- Governance values override all decision classes
- Safety decisions may override sequencing, not documentation

Violation of any invariant invalidates TM 3.0 governance compliance.

---

## Status

- Decision classes defined: ✔
- Aligned with governance framework: ✔
- Ready for operational use: ✔
