# Grant Submissions — Thinking Machine 3.0

## Authority Level
**Non-authoritative, context-specific adaptations**

This directory contains **grant-oriented materials** derived from the canonical Thinking Machine 3.0 (TM 3.0) documents.

Grant submissions adapt emphasis, framing, and language for specific funding calls.  
They **do not introduce new theory, architecture, or governance**.

If a conflict exists, canonical documents always prevail.

---

## Purpose

The Grant_Submissions directory exists to:

- adapt TM 3.0 for specific funding programs and calls
- align project narrative with funder priorities and evaluation criteria
- support public, institutional, and academic funding applications
- preserve traceability between grant claims and canonical sources

This structure allows TM 3.0 to pursue funding **without fragmenting its intellectual core**.

---

## Canonical Dependency Rule

All grant materials must be traceable to at least one of:

- `/Foundations/`
- `/Architecture/`
- `/Governance/`
- `/Experiments/`
- `/Publishing/Whitepaper/`

Grant documents may **reframe**, but never **redefine**.

---

## Directory Structure

```text
Grant_Submissions/
├── README.md
│
├── Horizon_Europe/
│   ├── README.md
│   └── Proposal_vX.md
│
└── Other_Grants/
    ├── README.md
    └── Proposal_vX.md
```

Each subdirectory corresponds to a **funding program or class of funders**.

See canonical repository structure:
Foundations/Project_Repository_Structure/TM3_Project_Repository_Structure_v3.md
(this local subtree is illustrative and scoped to this section).


---

## Horizon_Europe/

Contains materials specifically adapted for **Horizon Europe** and related EU calls.

Typical focus areas:
- safety and governance of AI systems
- transparency and auditability
- long-term reliability of AI infrastructure
- societal trust and regulatory alignment

Documents here must explicitly map TM 3.0 contributions to:
- call objectives
- work packages
- expected impact

---

## Other_Grants/

Used for:
- national research grants
- foundations
- institutional or philanthropic funding
- non-EU programs

Each grant should either:
- have its own subfolder, or
- be clearly documented in the README.md within this directory

---

## Rules for Grant Documents

Grant submissions **may**:
- emphasize safety, governance, and public-interest impact
- tailor language to reviewer expertise
- reference selected experiments or diagrams

Grant submissions **must not**:
- fork the theory or architecture
- claim unvalidated capabilities
- imply autonomy, agency, or AGI
- override canonical definitions

---

## Versioning and Status

- Grant proposals must be versioned (e.g., `Proposal_v1.md`)
- Draft status should be clearly marked
- Submitted versions should be archived, not overwritten

---

## Change Discipline

- Grant documents do **not** require Change Requests
- Canonical changes may require updating grant materials
- Grant language must never be used to justify upstream changes

Funding follows the system — not the other way around.

---

## Design Principle

> **Grants adapt the narrative, not the truth.**

This directory enables funding pursuit while preserving
the integrity, safety, and coherence of TM 3.0.

---

## Internal Materials

The `_Internal/` subdirectory contains **internal-only working documents** used to improve
the quality and acceptance probability of grant submissions.

Contents may include:
- reviewer red-team analyses,
- rejection risk assessments,
- internal checklists or strategy notes.

These materials are **not part of any submission** and must never be shared externally.

They exist solely to inform and strengthen the externally facing grant artifacts.

---

**End of Grant Submissions Definition**
