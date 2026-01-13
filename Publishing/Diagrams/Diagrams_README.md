# Diagrams — Thinking Machine 3.0

## Authority Level
**Non-authoritative, explanatory visual artifacts**

This directory contains **visual representations** of the Thinking Machine 3.0 (TM 3.0) system.
Diagrams exist to **explain and clarify** canonical documents — never to define or extend them.

If a diagram conflicts with canonical text, **the text always prevails**.

---

## Purpose

The Diagrams directory exists to:

- visually explain TM 3.0 architecture, governance, and experiments
- support whitepapers, grant submissions, and presentations
- reduce misinterpretation of complex system relationships
- provide reviewer-friendly visual grounding

Diagrams are **interpretive aids**, not sources of authority.

---

## Canonical Dependency Rule

All diagrams must be directly traceable to at least one canonical source:

- `/Foundations/`
- `/Architecture/`
- `/Governance/`
- `/Experiments/`

No diagram may introduce:
- new concepts
- new authority
- new system behavior

---

## Directory Structure

```text
Diagrams/
├── README.md
│
├── Architecture/
│   ├── TM3_L1-L4_Overview.mmd
│   └── TM3_Reference_Implementation.svg
│
├── Experiments/
│   └── TM3_EXP_0001_Flow.svg
│
└── Governance/
    └── TM3_Governance_Flow.svg
```

Each subdirectory corresponds to a **semantic domain**, not a document type.

See canonical repository structure:
Foundations/Project_Repository_Structure/TM3_Project_Repository_Structure_v3.md
(this local subtree is illustrative and scoped to this section).


---

## Diagram Format Rules

Preferred formats:
- **Mermaid (.mmd)** — for architecture and flow logic
- **SVG (.svg)** — for publication-quality visuals

Rationale:
- diffable
- version-controllable
- tooling-agnostic
- suitable for grants and papers

Raster formats (PNG/JPEG) should be avoided unless unavoidable.

---

## Design Constraints (Strict)

All diagrams must:

- avoid agentic or anthropomorphic imagery
- avoid arrows implying autonomous control
- avoid feedback loops suggesting self-modification
- clearly indicate boundaries and constraints
- remain consistent across all publications

If a diagram makes TM 3.0 appear **more powerful than it is**, it is incorrect.

---

## Reuse and Consistency

Diagrams should be reused consistently across:
- whitepapers
- grant submissions
- presentations
- public documentation

Any diagram update must be checked against:
- the Diagram Insertion Plan
- relevant canonical documents

---

## Change Discipline

- Diagrams do **not** require Change Requests
- Canonical changes may require diagram updates
- Diagrams must never justify upstream changes

Visuals follow the system — they do not drive it.

---

## Design Principle

> **Diagrams minimize misunderstanding, not maximize impact.**

Their purpose is clarity, restraint, and trust.

---

**End of Diagrams Definition**
