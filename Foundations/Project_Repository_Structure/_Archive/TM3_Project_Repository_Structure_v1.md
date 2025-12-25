# Thinking Machine 3.0 — Project & Repository Structure (Practical)

> **Status:** Normative project structure  
> **Audience:** Project maintainers, contributors, reviewers  
> **Purpose:** This document defines the canonical directory and document structure for the Thinking Machine 3.0 project.
>
> This structure is designed to:
> - enforce architectural separation of concerns,
> - preserve long-term conceptual integrity,
> - support publication, audit, and governance workflows.

---

## 1. Root-Level Project Structure

The root of the **Thinking Machine 3.0** project contains **identity-defining documents only**.

```
Thinking Machine 3.0/
│
├── TM3_Core_Definition.md
├── TM3_Design_Rationale.md
│
├── Architecture/
├── Experiments/
├── Governance/
└── Publishing/
```

### Root-Level Rules
- Only **system identity and intent** documents may live at root level.
- No implementation details belong at the root.
- Root documents change rarely and deliberately.

---

## 2. Architecture Directory

The `Architecture/` directory contains **all structural system definitions**.

```
Architecture/
│
├── TM3_Architecture_L1-L4.md
│
├── L1/
│   └── TM3_L1_Execution_Layer_Deep_Dive.md
│
├── L2/
│   └── TM3_L2_Cognitive_Control_Layer_Deep_Dive.md
│
├── L3/
│   └── TM3_L3_Metacognitive_Layer_Deep_Dive.md
│
└── L4/
    └── TM3_L4_Governance_Identity_Layer_Deep_Dive.md
```

### Architecture Rules
- `TM3_Architecture_L1-L4.md` defines **layer contracts**.
- Layer subdirectories contain **normative deep-dive specifications**.
- No executable code is stored here.
- All changes must remain consistent with `TM3_Core_Definition.md`.

---

## 3. Experiments Directory

The `Experiments/` directory contains **controlled empirical work**.

```
Experiments/
│
├── Experiment_Registry.md
├── Evaluation_Suites/
├── Results/
└── Retired_Experiments/
```

### Experiment Rules
- Every experiment must be registered before execution.
- Experiments may not modify production behavior directly.
- Results must be reproducible and auditable.

---

## 4. Governance Directory

The `Governance/` directory captures **decision-making and authority artifacts**.

```
Governance/
│
├── Value_Registry.md
├── Change_Request_Policy.md
├── Review_Protocols.md
└── Incident_Reports/
```

### Governance Rules
- Governance documents override architectural convenience.
- Human authority is always explicit and attributable.
- Emergency procedures must be documented here.

---

## 5. Publishing Directory

The `Publishing/` directory contains **externally consumable material**.

```
Publishing/
│
├── Whitepaper/
├── Grant_Submissions/
├── Technical_Memos/
└── Diagrams/
```

### Publishing Rules
- Publishing materials are derived from canonical documents.
- No new system behavior is defined here.
- External narratives must not contradict core definitions.

---

## 6. Structural Invariants

The following invariants must always hold:

- Identity lives at the root.
- Architecture lives under `Architecture/`.
- Learning evidence lives under `Experiments/`.
- Authority lives under `Governance/`.
- External communication lives under `Publishing/`.

Violation of these invariants introduces conceptual drift.

---

## 7. Architectural Rationale

This structure mirrors the TM 3.0 cognitive hierarchy:

| Project Area | Cognitive Analogue |
|-------------|-------------------|
| Root Docs | System identity |
| Architecture | Cognitive structure |
| Experiments | Learning evidence |
| Governance | Values & authority |
| Publishing | External interface |

> **The project structure is itself a metacognitive safeguard.**

---

## Status

- Structure defined: ✔
- Architecture aligned: ✔
- Ready for implementation and publication: ✔
