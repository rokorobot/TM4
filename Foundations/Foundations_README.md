# Foundations — Thinking Machine 3.0

> **Authority Level:** Highest (project identity & invariants)  
> **Audience:** All readers, contributors, reviewers  
> **Purpose:** This directory defines the foundational truths of the Thinking Machine 3.0 project.

The **Foundations/** directory contains documents that establish **what TM 3.0 is**, **why it exists**, and **how the project itself is structured and allowed to evolve**.

Nothing outside this directory may redefine or contradict its contents.

---

## What Lives in Foundations

Documents in this directory are **cross-cutting and constitutional**.  
They apply to *all* other parts of the repository.

```
Foundations/
├── TM3_Core_Definition.md
├── TM3_Design_Rationale.md
├── TM3_Project_Repository_Structure.md
├── TM3_Project_Repository_Structure_Amendment_Protocol.md
└── TM3_Reference_Implementation_Architecture.md
```

---

## Role of Each Document

### TM3_Core_Definition.md
Defines:
- what Thinking Machine 3.0 **is**
- what it **is not**
- its scope, boundaries, and identity

This is the **highest-authority document** in the project.

---

### TM3_Design_Rationale.md
Explains:
- why architectural and governance decisions were made
- which alternatives were considered and rejected
- what assumptions underpin TM 3.0

This document preserves **design intent** over time.

---

### TM3_Project_Repository_Structure.md
Defines:
- the canonical layout of the repository
- semantic meaning of directories
- authority encoded in structure

This prevents structural drift and misplacement of responsibility.

---

### TM3_Project_Repository_Structure_Amendment_Protocol.md
Defines:
- how the repository structure may change
- what constitutes a valid amendment
- which invariants must be preserved

This ensures that structure evolves **deliberately**, not accidentally.

---

### TM3_Reference_Implementation_Architecture.md
Provides:
- a mapping from TM 3.0 concepts to deployable systems
- service-level interpretation of L1–L4
- infrastructure and data-flow guidance

This document bridges **specification and engineering**.

---

## Authority and Conflict Resolution

If any document outside `Foundations/` conflicts with a document inside it:

> **The Foundations document always prevails.**

Conflicts must be resolved by:
1. Filing a Change Request (CR)
2. Updating Foundations (if approved)
3. Propagating changes downstream

Silent divergence is prohibited.

---

## What Does *Not* Belong Here

The following do **not** belong in Foundations:

- implementation code
- experiments or results
- governance procedures
- publishing materials

Those live in their respective directories.

---

## How to Read TM 3.0 (Recommended Order)

1. **Foundations/** ← start here
2. **Architecture/**
3. **Governance/**
4. **Experiments**
5. **Publishing**
6. **mvp/**

Skipping Foundations leads to misunderstanding.

---

## Final Note

The Foundations directory exists to ensure that:

> **TM 3.0 evolves through evidence and governance,  
> not through accidental reinterpretation.**

Treat changes here with the highest level of care.
