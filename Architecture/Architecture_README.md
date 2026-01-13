# Architecture — Thinking Machine 3.0

> **Authority Level:** Normative (subordinate to Foundations)  
> **Audience:** System architects, engineers, reviewers  
> **Purpose:** This directory defines the complete cognitive architecture of Thinking Machine 3.0 (TM 3.0).

The **Architecture/** directory specifies *how intelligence is structured* in TM 3.0 through a strict, layered model.
All documents here are **normative** but must remain consistent with the project’s Foundations.

---

## Architectural Principle

> **Architecture defines how the system may think.  
> It does not define why the system exists or how it is governed.**

Those concerns live in:
- `Foundations/` (identity and invariants)
- `Governance/` (authority and control)

---

## What Lives in Architecture

```
Architecture/
│ ├── Architecture_README.md
│ ├── TM3_Architecture_L1-L4.md
│ ├── L1/
│ │ ├── L1_README.md
│ │ └── TM3_L1_Execution_Layer_Deep_Dive.md
│ ├── L2/
│ │ ├── L2_README.md
│ │ └── TM3_L2_Cognitive_Control_Layer_Deep_Dive.md
│ ├── L3/
│ │ ├── L3_README.md
│ │ └── TM3_L3_Metacognitive_Layer_Deep_Dive.md
│ └── L4/
│ ├── L4_README.md
│ └── TM3_L4_Governance_Identity_Layer_Deep_Dive.md

```
See whole canonical repository structure:
Foundations/Project_Repository_Structure/TM3_Project_Repository_Structure_v3.md

---

## Layer Overview

TM 3.0 separates cognition into four strict layers.

| Layer | Role | Key Property |
|-----|-----|-------------|
| **L1** | Execution | Stateless, non-reflective |
| **L2** | Cognitive Control | Bounded reasoning, no learning |
| **L3** | Metacognition | Observation and improvement proposals |
| **L4** | Governance & Identity | Values, authority, invariants |

Each layer has **explicit permissions and prohibitions**.

---

## Authority and Direction of Flow

- **Control flows downward** (L4 → L1)
- **Learning proposals flow upward** (L1/L2 signals → L3)
- **Approval flows downward** (L4 → L3)

No layer may bypass another.

This separation is a core safety and correctness property.

---

## TM3_Architecture_L1-L4.md

This document defines:
- layer boundaries
- allowed interactions
- forbidden shortcuts
- cross-layer invariants

It is the **entry point** to the architecture.

---

## Layer Deep Dives

Each `Lx/` directory contains a **deep-dive specification** that defines:

- responsibilities
- non-responsibilities
- internal components
- failure modes
- architectural invariants

These documents are written to be:
- implementable
- auditable
- enforceable

---

## What Does *Not* Belong Here

The following must **not** appear in Architecture:

- governance policies
- value definitions
- experiment results
- publishing narratives
- MVP shortcuts

Those live in their respective directories.

---

## Change Control

Architectural changes:

- must be proposed via a Change Request (CR)
- require review according to risk level
- must preserve all architectural invariants

Architecture is stable by default.

---

## Relationship to Implementation

Architecture:
- constrains implementation
- does not prescribe languages or tools
- remains valid across implementations

The mapping from architecture to runnable systems lives in:
- `Foundations/TM3_Reference_Implementation_Architecture.md`
- `mvp/` (demonstration only)

---

## Final Note

The Architecture directory exists to ensure that:

> **TM 3.0 can evolve cognitively  
> without collapsing into a monolith or an uncontrolled agent.**

Treat these documents as contracts, not suggestions.
