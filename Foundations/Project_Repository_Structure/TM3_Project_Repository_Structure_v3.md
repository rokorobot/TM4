# TM3 Project Repository Structure (Canonical)

**Status:** Canonical, normative

This document defines the **single authoritative repository structure** for **Thinking Machine 3.0 (TM 3.0)**.

All other documents **MUST NOT** redefine, partially reproduce, or restate the full repository tree. Any document that needs to reference structure **MUST link to this file** instead.

> **Rule:** If a full repository tree appears anywhere else, it is either a defect or it is explicitly labeled *illustrative only*.

---

## Purpose

The repository structure is part of the governance mechanism. It enforces:

- Separation of **normative constraints** from **experiments** and **implementations**
- Clear architectural layering (L1–L4)
- Governed change and traceability
- Reviewer readability and auditability (EU/Horizon-friendly)

---

## Canonical Repository Tree

This tree is derived from the current repository snapshot and is the **only authoritative** version.

```text
thinking-machine-3.0/
├── Architecture/
│   ├── Architecture_README.md
│   ├── TM3_Architecture_L1-L4.md
│   ├── L1/
│   │   ├── L1_README.md
│   │   └── TM3_L1_Execution_Layer_Deep_Dive.md
│   ├── L2/
│   │   ├── L2_README.md
│   │   └── TM3_L2_Cognitive_Control_Layer_Deep_Dive.md
│   ├── L3/
│   │   ├── L3_README.md
│   │   └── TM3_L3_Metacognitive_Layer_Deep_Dive.md
│   └── L4/
│       ├── L4_README.md
│       └── TM3_L4_Governance_Identity_Layer_Deep_Dive.md
│
├── Experiments/
│   ├── Experiments_README.md
│   ├── TM3_Experiments_Framework.md
│   ├── Experiment_Registry.md
│   ├── Experiment_Proposal_Template.md
│   ├── TM3-EXP-0001_Bootstrap_Metacognition.md
│   ├── Evaluation_Suites/
│   │   ├── Evaluation_Suites_README.md
│   │   ├── Metrics/
│   │   │   └── Evaluation_Suites_Metrics_README.md
│   │   └── Suite_Definitions/
│   │       ├── Evaluation_Suites_Suite_Definitions_README.md
│   │       └── TM3-SUITE-META-OBS-001.zip
│   ├── Results/
│   │   ├── Results_README.md
│   │   └── TM3-EXP-0001/
│   │       └── TM3-EXP-0001_Bootstrap_Metacognition.md
│   └── Retired_Experiments/
│       └── Retired_Experiments_README.md
│
├── Foundations/
│   ├── TM3_Core_Definition.md
│   ├── TM3_Design_Rationale.md
│   ├── TM3_Project_Repository_Structure_v3.md   ← (this document)
│   ├── TM3_Project_Repository_Structure_Amendment_Protocol.md
│   └── TM3_Reference_Implementation_Architecture.md
│
├── Governance/
│   ├── Governance_README.md
│   ├── Governance_Change_Log.md
│   ├── TM3_Change_Request_Policy.md
│   ├── TM3_Governance_Framework.md
│   ├── TM3_Review_Protocols.md
│   └── Value_Registry.md
│
├── Publishing/
│   ├── Publishing_README.md
│   ├── Diagrams/
│   │   ├── Diagrams_README.md
│   │   ├── TM3_Diagram_Insertion_Plan.md
│   │   ├── Architecture/
│   │   │   └── TM3_L1-L4_Overview.mmd
│   │   ├── Experiments/
│   │   │   └── TM3_EXP_0001_Flow.mmd
│   │   └── Governance/
│   │       └── TM3_Governance_Flow.mmd
│   ├── Grant_Submissions/
│   │   ├── Grant_Submissions_README.md
│   │   └── Horizon_Europe/
│   │       └── Grant_Submissions_Horizon_Europe_README.md
│   ├── Technical Memos/
│   │   ├── Technical_Memos_README.md
│   │   ├── TM3-TM-001_Metacognition_Without_Agency.md
│   │   └── TM3-TM-XXX_Technical_Memo_Template.md
│   ├── Technical_Memos_Policy.md
│   └── Whitepaper/
│       ├── Whitepaper_README.md
│       ├── TM3_Whitepaper_v0.1.md
│       └── TM3_Whitepaper_v0.1_Grant.md
│
├── mvp/
│   ├── MVP_README.md
│   ├── Experiments/
│   │   └── mvp_experiments_README.md
│   └── TM3_Minimal_Runnable_MVP_Blueprint/
│       └── TM3_Minimal_Runnable_MVP_Blueprint/
│           ├── .env.example
│           ├── docker-compose.yml
│           ├── README.first.md
│           ├── README.runtime.md
│           ├── README.evaluation.md
│           ├── docs/
│           │   ├── ARCHITECTURE_MAPPING.md
│           │   ├── MVP_LIMITATIONS.md
│           │   └── TRACEABILITY_TM3-EXP-0001.md
│           ├── services/
│           │   ├── gateway/
│           │   │   ├── Dockerfile
│           │   │   ├── app.py
│           │   │   └── requirements.txt
│           │   ├── l1_execution/
│           │   │   ├── Dockerfile
│           │   │   ├── app.py
│           │   │   └── requirements.txt
│           │   ├── l2_control/
│           │   │   ├── Dockerfile
│           │   │   ├── app.py
│           │   │   └── requirements.txt
│           │   └── l3_observer/
│           │       ├── Dockerfile
│           │       ├── app.py
│           │       └── requirements.txt
│           └── sql/
│               └── init.sql
│
└── README.md
```
Previous versions of this document (v1, v2) are retained in
`Foundations/Project_Repository_Structure/_Archive/`
for historical and audit purposes and are non-normative.
---

## Normative Rules

### 1) Single Source of Truth

- This file is the **only** place where the full repository tree is defined.
- Any structural change **MUST** be processed via the amendment protocol:
  - `Foundations/TM3_Project_Repository_Structure_Amendment_Protocol.md`

### 2) No Redefinition Elsewhere

Other documents **MUST NOT**:

- Reproduce the full tree
- Reorder top-level folders
- Omit folders (especially `Publishing/` and `mvp/`)
- Present alternative hierarchies as if authoritative

Instead, they **MUST** link here:

> “See canonical repository structure: `Foundations/TM3_Project_Repository_Structure.md`”

### 3) Illustrative Exceptions

If a document includes a simplified or partial structure for explanation, it **MUST** be labeled:

> *Illustrative subset — not normative. Canonical structure defined in `Foundations/TM3_Project_Repository_Structure.md`.*

---

## Structural Semantics (Why This Shape Exists)

### Foundations/
Defines **what must be true** (normative constraints). No experiments. No runtime implementation.

### Architecture/
Defines **layering and interfaces** (L1–L4) independent of any single implementation.

### Governance/
Defines **authority, change control, review protocols**, and value constraints.

### Experiments/
Defines **how evidence is produced** (registered, auditable, and non-authoritative by default).

### mvp/
A **non-normative reference implementation** used to validate feasibility and traceability.

### Publishing/
Downstream communication artifacts (whitepaper, grant skeletons, diagrams, memos). Publishing **does not** define constraints.

---

## Reviewer Guidance

If you encounter a document that appears to contradict this structure:

1. Treat this document as authoritative
2. Treat the other document as erroneous or illustrative
3. Report the discrepancy as a documentation defect

---

**End of Canonical Repository Structure**

