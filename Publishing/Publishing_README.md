# Publishing — Thinking Machine 3.0

> **Authority Level:** Non-authoritative (derivative layer)  
> **Audience:** External reviewers, funders, collaborators, the public  
> **Purpose:** This directory contains all externally facing material derived from the canonical TM 3.0 documents.

The **Publishing/** directory exists to **explain, summarize, and communicate** TM 3.0 — never to define or modify it.

---

## Publishing Principle

> **Publishing reflects truth; it does not create truth.**

All content in this directory must be:
- traceable to canonical sources,
- consistent with Architecture, Governance, and Experiments,
- free of speculative claims not backed by evidence.

If a conflict exists, **Publishing is always subordinate**.

---

## What Lives in Publishing

```
Publishing/
├── README.md
│
├── Whitepaper/
├── Grant_Submissions/
├── Technical_Memos/
└── Diagrams/
```
See canonical repository structure:
Foundations/Project_Repository_Structure/TM3_Project_Repository_Structure_v3.md
(this local subtree is illustrative and scoped to this section).

---

## Role of Each Section

### Whitepaper/
The **canonical external narrative** of TM 3.0.

Includes:
- system overview,
- architectural rationale,
- governance model,
- experimental methodology.

Rules:
- one active whitepaper at a time,
- appendices must reference canonical documents,
- no claims without evidence.

---

### Grant_Submissions/
Context-specific adaptations of the core narrative.

Used for:
- research grants,
- public funding calls,
- institutional proposals.

Rules:
- never fork the theory,
- only reframe emphasis,
- always cite experiments and architecture.

---

### Technical_Memos/
Focused deep dives on specific topics.

Examples:
- metacognition without agency,
- governance design patterns,
- EXP-0001 methodology.

Rules:
- scoped and dated,
- explicitly non-authoritative,
- technically rigorous.

---

### Diagrams/
Visual representations of TM 3.0.

Includes:
- architecture diagrams,
- governance flows,
- experiment pipelines.

Rules:
- diagrams must match canonical documents,
- no new semantics introduced,
- Mermaid or SVG preferred for diffability.

---

## What Does *Not* Belong in Publishing

The following must never appear here:

- new architectural definitions,
- governance rules or policies,
- experiment results (except summarized),
- implementation code,
- MVP-specific shortcuts.

Those belong in their respective directories.

---

## Change Discipline

Publishing artifacts:
- may be updated freely,
- must be regenerated after canonical changes,
- do not require Change Requests,
- must not diverge semantically.

Publishing never drives system evolution.

---

## Relationship to TM 3.0 Layers

Publishing interacts with TM 3.0 as follows:

- **Foundations:** summarized and referenced
- **Architecture:** explained, not extended
- **Governance:** described, not redefined
- **Experiments:** reported, not interpreted beyond evidence
- **MVP:** demonstrated, not canonized

---

## Final Note

The Publishing directory exists to ensure that:

> **TM 3.0 can be shared with the world  
> without compromising rigor, safety, or truth.**

Treat Publishing as a lens — not a lever.
