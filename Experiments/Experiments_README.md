# Experiments — Thinking Machine 3.0

> **Authority Level:** Normative (evidence layer; subordinate to Governance and Foundations)  
> **Audience:** Researchers, engineers, reviewers, auditors  
> **Purpose:** This directory defines how learning and improvement are *empirically validated* within Thinking Machine 3.0.

The **Experiments/** directory is the **only place** where learning is allowed to occur — and only in a controlled, auditable, and reversible manner.

---

## Experimental Principle

> **No learning without experiments.  
> No experiments without evidence.  
> No evidence without governance.**

TM 3.0 explicitly rejects:
- silent adaptation,
- continuous self-modification,
- performance-only optimization.

Learning exists **only** as hypothesis-driven experimentation.

---

## What Lives in Experiments

```
Experiments/
├── README.md
├── TM3_Experiments_Framework.md
├── Experiment_Proposal_Template.md
├── Experiment_Registry.md
│
├── Evaluation_Suites/
│   ├── README.md
│   ├── Metrics/
│   └── Suite_Definitions/
│
├── Results/
│   └── README.md
│
└── Retired_Experiments/
    └── README.md
```
See whole canonical repository structure:
Foundations/Project_Repository_Structure/TM3_Project_Repository_Structure_v3.md
---

## Role of Each Artifact

### TM3_Experiments_Framework.md
Defines:
- why experiments exist,
- how they are designed,
- constraints on experimentation,
- relationship to metacognition (L3).

This is the **constitution** of experimentation.

---

### Experiment_Proposal_Template.md
Defines:
- how experiments are proposed,
- required fields and risk assessment,
- governance requirements.

No experiment may begin without a proposal.

---

### Experiment_Registry.md
The **single source of truth** for all experiments.

Tracks:
- experiment status,
- ownership,
- risk classification,
- links to results.

Unregistered experiments are invalid.

---

### Evaluation_Suites/
Defines how hypotheses are evaluated.

Includes:
- metric definitions,
- evaluation suite specifications,
- test case organization.

Evaluation is defined *before* execution.

---

### Results/
Contains immutable experiment outcomes.

Rules:
- results are never overwritten,
- negative results are preserved,
- interpretation must be explicit.

Results are **evidence**, not narrative.

---

### Retired_Experiments/
Archives superseded or rejected experiments.

Retirement:
- preserves history,
- prevents repeated failure,
- maintains auditability.

---

## Relationship to TM 3.0 Layers

| Layer | Experiment Interaction |
|-----|------------------------|
| **L1** | Emits execution telemetry |
| **L2** | Emits critique and reasoning signals |
| **L3** | Proposes experiments and consumes results |
| **L4** | Approves, constrains, or halts experiments |

Only L3 may initiate learning proposals.  
Only L4 may authorize them.

---

## What Does *Not* Belong in Experiments

The following must never appear here:

- implementation code,
- architectural definitions,
- governance policies,
- publishing narratives,
- production configurations.

Those belong in other directories.

---

## Change and Governance

Changes to experimental artifacts:

- require explicit registration,
- may require governance review (by risk),
- must preserve experimental invariants.

Experiments never bypass governance.

---

## Architectural Invariants

The following invariants must always hold:

- Learning occurs only through experiments
- Experiments are hypothesis-driven
- Evaluation precedes change
- Results are immutable
- Failed experiments remain visible

Violation of any invariant invalidates metacognitive claims.

---

## Final Note

The Experiments directory exists to ensure that:

> **TM 3.0 learns through evidence,  
> not through hope, intuition, or silent optimization.**

Treat experiments as scientific instruments, not feature factories.
