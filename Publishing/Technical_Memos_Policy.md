# Technical Memos — Thinking Machine 3.0

## Authority Level
**Non-authoritative, technical explanatory artifacts**

Technical Memos are **focused, technical deep dives** derived from canonical Thinking Machine 3.0 documents.
They exist to explain *how and why* specific design decisions were made — not to define new rules.

They are intended for:
- technically sophisticated reviewers
- collaborators and partners
- auditors and evaluators
- grant and institutional reviewers needing deeper clarity

---

## Purpose

The Technical Memos layer exists to:

- provide rigorous explanations of specific TM 3.0 components
- document design patterns and trade-offs
- support external technical review and scrutiny
- reduce misinterpretation of architecture or governance choices

Technical Memos translate canonical truth into **precise technical language**.

---

## Canonical Dependency Rule

Every Technical Memo must be explicitly traceable to at least one canonical source:

- `/Foundations/`
- `/Architecture/`
- `/Governance/`
- `/Experiments/`

If a memo conflicts with a canonical document:

> **Canonical documents always prevail.**

Memos must be updated or withdrawn — never canonized.

---

## What Belongs in a Technical Memo

✔ Deep technical explanations  
✔ Architectural rationale and constraints  
✔ Design trade-offs and rejected alternatives  
✔ Safety and governance reasoning  
✔ Experimental methodology explanations  
✔ Formal definitions already present in canonical sources  

---

## What Must NOT Appear in a Technical Memo

✖ New architecture layers or capabilities  
✖ New governance rules or decision authority  
✖ Speculative or forward-looking claims  
✖ Implementation code or MVP shortcuts  
✖ Claims of autonomy, agency, or AGI  

Technical Memos **explain decisions** — they do not make them.

---

## Recommended Memo Topics

Typical TM 3.0 Technical Memos may include:

- Metacognition Without Agency
- Separation of Reasoning and Learning
- Governance as an Architectural Constraint
- Experiment-Driven Learning Models
- Risk Posture and Capability Control
- Evaluation Suite Design Principles
- Decision Classes and Review Thresholds
- Auditability and Traceability Patterns

Each memo should have a **narrow, well-defined scope**.

---

## Required Structure for Each Memo

Every Technical Memo should follow this structure:

1. Memo Title and Identifier  
2. Status (Draft / Reviewed / Archived)  
3. Scope and Intent  
4. Canonical References  
5. Technical Explanation  
6. Design Constraints  
7. Trade-offs and Alternatives Considered  
8. Implications and Limitations  
9. Summary  

---

## Naming and Versioning

- Naming format:
  - `TM3-TM-XXX_<Short_Title>.md`
- Example:
  - `TM3-TM-001_Metacognition_Without_Agency.md`

- Versioning:
  - Minor clarifications → increment patch version
  - Substantive rewrites → increment minor version

Superseded memos are archived, not deleted.

---

## Lifecycle

### Draft
- Created to clarify a specific topic
- May evolve rapidly
- Clearly marked as **Draft**

### Review
- Checked for:
  - canonical alignment
  - absence of new authority
  - technical rigor
- Reviewed by at least one project maintainer

### Publish
- Stored in `/Publishing/Technical_Memos/`
- Referenced by whitepapers, grants, or presentations

### Archive
- Retained for traceability
- Marked as superseded if replaced

---

## Relationship to Other Publishing Artifacts

- Whitepapers may **cite** Technical Memos
- Grant submissions may **reference** them as supporting material
- Diagrams may be shared, but semantics must remain unchanged

Technical Memos never override higher-level narratives.

---

## Design Principle

> **Technical Memos maximize precision, not influence.**

Their role is to make the system *understandable under scrutiny* — nothing more.

---

**End of Technical Memos Definition**
