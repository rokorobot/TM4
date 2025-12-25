# Thinking Machine 3.0 — Project & Repository Structure (Practical)

> **Status:** Normative project structure  
> **Audience:** Project maintainers, contributors, reviewers  
> **Purpose:** This document defines the canonical directory and document structure for the Thinking Machine 3.0 project.
>
> This structure encodes **authority, scope, and responsibility** directly into the repository layout.

This document MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Design_Rationale.md
- TM3_Project_Repository_Structure_Amendment_Protocol.md
- TM3_Governance_Framework.md

---

## 1. Design Principle

> **Directories are semantic boundaries.**  
> Each top-level directory represents a distinct authority domain.

No directory may define responsibilities belonging to another domain.

---

## 2. Canonical Repository Structure

```
thinking-machine-3.0/
├── README.md
│
├── Foundations/
│   ├── TM3_Core_Definition.md
│   ├── TM3_Design_Rationale.md
│   ├── TM3_Project_Repository_Structure.md
│   ├── TM3_Project_Repository_Structure_Amendment_Protocol.md
│   └── TM3_Reference_Implementation_Architecture.md
│
├── Architecture/
│   ├── README.md
│   ├── TM3_Architecture_L1-L4.md
│   ├── L1/
│   ├── L2/
│   ├── L3/
│   └── L4/
│
├── Governance/
│   ├── README.md
│   ├── Value_Registry.md
│   ├── Governance_Framework.md
│   ├── Change_Request_Policy.md
│   ├── Review_Protocols.md
│   ├── Governance_Change_Log.md
│   └── Incident_Reports/
│       └── README.md
│
├── Experiments/
│   ├── TM3_Experiments_Framework.md
│   ├── Experiment_Proposal_Template.md
│   ├── Experiment_Registry.md
│   ├── Evaluation_Suites/
│   ├── Results/
│   └── Retired_Experiments/
│
├── Publishing/
│   ├── Whitepaper/
│   ├── Grant_Submissions/
│   ├── Technical_Memos/
│   └── Diagrams/
│
└── mvp/
    └── TM3_Minimal_Runnable_MVP_Blueprint/
```

---

## 3. Authority Model Encoded in Structure

| Directory | Authority Role |
|---------|----------------|
| **Foundations/** | Project identity, scope, and structural invariants |
| **Architecture/** | Cognitive layer specifications (L1–L4) |
| **Governance/** | Values, authority, review, and change control |
| **Experiments/** | Evidence generation and learning validation |
| **Publishing/** | Derivative external communication |
| **mvp/** | Non-authoritative execution scaffold |

If documents in different directories conflict, authority is resolved in the order above.

---

## 4. Foundations Directory

The **Foundations/** directory contains the highest-order, cross-cutting documents:

- **Core Definition** — what TM 3.0 is and is not
- **Design Rationale** — why key decisions were made
- **Project Structure** — how the repository is organized
- **Amendment Protocol** — how structure may evolve
- **Reference Implementation Architecture** — mapping from specification to deployable systems

No document outside Foundations may redefine these concepts.

---

## 5. Architecture Directory

The **Architecture/** directory defines the TM 3.0 cognitive system itself:

- Layer contracts (L1–L4)
- Deep-dive specifications per layer
- Explicit inter-layer constraints

Architecture documents are normative but subordinate to Foundations.

---

## 6. Governance Directory

The **Governance/** directory defines decision-making authority:

- explicit values and priorities
- change request processing
- review and approval procedures
- incident handling
- governance change history

Governance enforces constraints but does not redefine architecture.

---

## 7. Experiments Directory

The **Experiments/** directory defines how learning is allowed:

- hypotheses and proposals
- evaluation suites
- immutable results
- retired experiments

No experiment may directly modify system behavior.

---

## 8. Publishing Directory

The **Publishing/** directory contains derivative material only:

- whitepapers
- grant submissions
- technical memos
- diagrams

Publishing artifacts must trace back to canonical documents.

---

## 9. MVP Directory

The **mvp/** directory contains a minimal runnable scaffold:

- demonstrates feasibility
- enforces layer separation
- supports early experiments

The MVP is explicitly **non-authoritative**.

---

## 10. Structural Invariants

The following invariants must always hold:

- Identity lives in Foundations
- Cognition lives in Architecture
- Authority lives in Governance
- Learning evidence lives in Experiments
- Communication lives in Publishing
- Execution scaffolds live in mvp

Violation of these invariants introduces conceptual drift.

---

## Status

- Repository structure updated for Foundations layout: ✔
- Authority boundaries preserved: ✔
- Ready for long-term evolution: ✔
