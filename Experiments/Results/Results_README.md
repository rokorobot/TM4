# Thinking Machine 3.0 — Experiment Results

> **Status:** Normative results governance  
> **Audience:** Researchers, engineers, reviewers, auditors  
> **Purpose:** This document defines how experimental results are recorded, stored, interpreted, and preserved within the TM 3.0 project.
>
> Experiment results are treated as **immutable evidence**, not as narrative artifacts.

This document MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Architecture_L1-L4.md
- TM3_L3_Metacognitive_Layer_Deep_Dive.md
- TM3_Experiments_Framework.md
- Experiment_Registry.md

---

## 1. Purpose of the Results Directory

The `Results/` directory exists to:

- store outcomes of all completed experiments,
- preserve negative and inconclusive results,
- provide auditable evidence for metacognitive decisions,
- support internal and external review.

Results do **not** exist to:
- justify predetermined conclusions,
- selectively showcase success,
- overwrite or reinterpret past outcomes.

---

## 2. Results Are Immutable Evidence

Once recorded, experiment results:

- must not be edited or overwritten,
- may only be supplemented with clarifications or annotations,
- must remain accessible even if the experiment is retired.

If an error is discovered, it must be documented as an **addendum**, not a replacement.

---

## 3. Results Directory Structure

The canonical structure of the `Results/` directory is:

```
Results/
│
├── TM3-EXP-XXXX/
│   ├── README.md
│   ├── Metrics/
│   ├── Logs/
│   └── Artifacts/
│
└── README.md
```

Each experiment has its own immutable subdirectory.

See canonical repository structure:
Foundations/Project_Repository_Structure/TM3_Project_Repository_Structure_v3.md
(this local subtree is illustrative and scoped to this section).

---

## 4. Required Contents per Experiment

Each experiment results directory MUST include:

- **README.md**
  - summary of hypothesis
  - experimental setup
  - key findings
  - verdict (supported / rejected / inconclusive)

- **Metrics/**
  - raw metric outputs
  - aggregated statistics

- **Logs/**
  - execution traces
  - evaluation logs

- **Artifacts/**
  - plots
  - tables
  - derived analysis outputs

---

## 5. Reporting Rules

All results must:

- report baseline and variant side-by-side,
- include confidence or uncertainty where applicable,
- explicitly state limitations,
- document observed side effects.

Selective reporting is prohibited.

---

## 6. Negative and Inconclusive Results

Negative and inconclusive results are:

- valid,
- required,
- often more informative than positive ones.

Failure to record negative results invalidates the experiment.

---

## 7. Relationship to L3 Metacognition

L3 may:

- consume results,
- reference conclusions,
- update the system self-model.

L3 may not:

- reinterpret results,
- discard unfavorable evidence,
- assume improvement without explicit support.

---

## 8. Governance and Audit

Results may be reviewed by:

- internal governance bodies,
- external auditors,
- grant or regulatory reviewers.

Results must remain legible and traceable over time.

---

## 9. Architectural Invariants

The following invariants must always hold:

- Results are immutable once recorded
- Evidence precedes system change
- Failed experiments remain visible
- Retired experiments remain auditable

Violation of these invariants invalidates metacognitive claims.

---

## Status

- Results framework defined: ✔
- Ready to accept first experiment outcome: ✔
