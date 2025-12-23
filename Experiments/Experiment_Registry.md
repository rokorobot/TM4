# Thinking Machine 3.0 — Experiment Registry

> **Status:** Normative registry  
> **Audience:** Researchers, engineers, reviewers, governance bodies  
> **Purpose:** This document serves as the authoritative registry of all experiments conducted under the TM 3.0 framework.
>
> No experiment is considered valid unless it is registered here **prior to execution**.

This registry is binding under:
- TM3_Core_Definition.md
- TM3_Architecture_L1-L4.md
- TM3_L3_Metacognitive_Layer_Deep_Dive.md
- TM3_Experiments_Framework.md
- TM3_L4_Governance_Identity_Layer_Deep_Dive.md

---

## 1. Registry Purpose

The Experiment Registry provides:

- a single source of truth for experimental activity,
- traceability between hypotheses and outcomes,
- protection against ungoverned experimentation,
- auditability for internal and external review.

Unregistered or retroactively registered experiments are **invalid by definition**.

---

## 2. Experiment Lifecycle States

Each experiment must be in exactly one of the following states:

- **Proposed** — registered but not yet approved
- **Approved** — cleared to execute
- **Running** — execution in progress
- **Completed** — execution finished, results recorded
- **Retired** — superseded or explicitly abandoned

State transitions must be monotonic and logged.

---

## 3. Required Registry Fields

Each experiment entry MUST include the following fields:

- **Experiment ID**
- **Title**
- **Status**
- **Owning Layer(s)** (L1 / L2 / L3 / L4)
- **Hypothesis**
- **Baseline Description**
- **Proposed Change**
- **Evaluation Metrics**
- **Risk Classification** (Low / Medium / High)
- **Governance Requirement** (None / L4 Review Required)
- **Approval Authority**
- **Start Date**
- **End Date**
- **Result Summary**
- **Link to Detailed Results**

Incomplete entries are not valid.

---

## 4. Registry Entry Template

Use the following template for each experiment:

```
### Experiment ID: TM3-EXP-XXXX

**Title:**  
**Status:**  
**Owning Layer(s):**  
**Risk Classification:**  

**Hypothesis:**  

**Baseline Description:**  

**Proposed Change:**  

**Evaluation Metrics:**  

**Governance Requirement:**  
**Approval Authority:**  

**Start Date:**  
**End Date:**  

**Result Summary:**  

**Detailed Results:**  
(link to Results/)
```

---

## 5. Governance Rules

- Experiments classified as **Medium** or **High** risk require L4 awareness.
- Experiments affecting reasoning structure, critique logic, or memory usage require explicit governance review.
- No experiment may bypass L3 mediation.

---

## 6. Registry Maintenance Rules

- Entries may be appended but not silently modified.
- Corrections must be additive and timestamped.
- Retired experiments remain visible indefinitely.

---

## 7. Audit and Review

The Experiment Registry is subject to:

- periodic internal review,
- governance audits,
- external evaluation (where applicable).

Failure to maintain this registry invalidates experimental claims.

---

## Status

- Registry initialized: ✔
- Ready to accept first experiment: ✔
