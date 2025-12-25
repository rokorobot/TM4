# Amendment Protocol  
## TM 3.0 — Project / Repository Structure

> **Status:** Normative governance addendum  
> **Audience:** Project maintainers, reviewers, governance authorities  
> **Scope:** This document defines how the TM 3.0 Project / Repository Structure may be amended over time.

This protocol is an integral extension of:
- `TM3_Project_Repository_Structure.md`
- `TM3_Core_Definition.md`
- `TM3_L4_Governance_Identity_Layer_Deep_Dive.md`

---

## 1. Purpose

The Amendment Protocol exists to ensure that **structural evolution does not become conceptual drift**.

It defines:
- when structural changes are allowed,
- how they must be documented,
- and which invariants must always be preserved.

Structural stability is treated as a **safety property**, not a convenience feature.

---

## 2. Amendment Principles

All amendments must comply with the following principles:

1. **Stability over convenience**  
   Structural changes are exceptional events, not routine refactors.

2. **Explicit over implicit change**  
   No structural modification is valid unless explicitly recorded.

3. **Backward interpretability**  
   Amendments must preserve the meaning of existing documents.

4. **Auditability by default**  
   Every change must be attributable and reviewable.

---

## 3. Permitted Amendments

The following amendments are permitted **without redefining system identity**:

- Adding new subdirectories within existing top-level categories  
  (e.g., additional folders under `Experiments/` or `Publishing/`)
- Adding new documents that do not alter authority boundaries
- Marking directories or documents as `Retired/` (never deleting silently)

These amendments do **not** require L4 escalation.

---

## 4. Restricted Amendments (Governance Review Required)

The following amendments require **explicit L4 governance approval**:

- Adding, removing, or renaming top-level directories
- Moving documents across top-level boundaries  
  (e.g., from `Architecture/` to `Governance/`)
- Introducing new categories that affect:
  - authority,
  - learning,
  - values,
  - system identity,
  - or scope boundaries

Restricted amendments must include a formal review record.

---

## 5. Prohibited Amendments

The following actions are explicitly prohibited:

- Silent restructuring
- Overwriting canonical documents
- Collapsing or merging architectural layers
- Mixing identity, architecture, and governance concerns
- Retroactive modification without an amendment record

Prohibited amendments are invalid by definition.

---

## 6. Amendment Record Requirements

Every approved amendment must include a short record specifying:

- **What changed**
- **Why the change was necessary**
- **Which structural invariants remain unchanged**
- **Approval authority (if applicable)**

Amendment records are stored alongside the affected documents.

---

## 7. Structural Invariants

All amendments must preserve the following invariants:

- System identity resides at the project root
- Architecture remains explicitly layered (L1–L4)
- Learning evidence remains isolated from execution
- Governance retains final authority
- Publishing artifacts remain derivative

> **Any amendment that violates an invariant is automatically invalid.**

---

## 8. Project Repository Structure (Canonical)

This folder contains the canonical, versioned definitions of the
Thinking Machine 3.0 repository structure.

The current authoritative version is:

- TM3_Project_Repository_Structure_v3.md

All other documents must reference this file and must not redefine
the full repository tree.

---

## 9. Final Clause

This Amendment Protocol exists to ensure that:

> **The project structure evolves deliberately,  
> not accidentally.**

Compliance with this protocol is mandatory for TM 3.0 compliance.
