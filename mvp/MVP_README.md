# MVP — Minimal Runnable Implementation (TM 3.0)

> **Authority Level:** Non-authoritative (demonstration layer)  
> **Audience:** Engineers, reviewers, experimenters  
> **Purpose:** This directory contains a minimal, runnable implementation that demonstrates the feasibility of the TM 3.0 architecture.

The **mvp/** directory exists to **prove that the architecture can run**, not to define what TM 3.0 is.

---

## MVP Principle

> **The MVP demonstrates feasibility.  
> It does not define truth.**

Nothing in this directory is authoritative over:
- Foundations,
- Architecture,
- Governance,
- Experiments.

If the MVP conflicts with canonical documents, **the MVP is wrong**.

---

## What Lives in the MVP

```
mvp/
├── README.md
│
└── TM3_Minimal_Runnable_MVP_Blueprint/
    ├── README.md
    ├── docker-compose.yml
    ├── services/
    ├── sql/
    └── docs/
```
See canonical repository structure:
Foundations/Project_Repository_Structure/TM3_Project_Repository_Structure_v3.md
(this local subtree is illustrative and scoped to this section).

---

## Purpose of the MVP

The TM 3.0 MVP is designed to:

- demonstrate strict L1–L3 separation,
- show how metacognitive observation works without agency,
- support the bootstrap experiment **TM3-EXP-0001**,
- provide a concrete reference for engineers.

The MVP intentionally omits:
- autonomous learning,
- L4 governance enforcement,
- production hardening,
- performance optimization.

---

## What the MVP Is Allowed to Do

The MVP **may**:

- execute prompts via L1,
- coordinate reasoning via L2,
- collect telemetry via L3,
- store experiment data locally,
- be modified freely for experimentation.

---

## What the MVP Is Explicitly Forbidden to Do

The MVP **must not**:

- introduce persistent behavior changes,
- bypass experiment registration,
- perform ungated learning,
- redefine architecture or governance rules,
- be treated as a production system.

> **If the MVP starts deciding, the project is in danger.**

---

## Relationship to TM 3.0 Layers

| Layer | MVP Role |
|-----|----------|
| **L1** | Execution stub / adapter |
| **L2** | Reasoning control prototype |
| **L3** | Observation & telemetry |
| **L4** | *Not implemented* (simulated by immutability) |

The absence of L4 is intentional at the MVP stage.

---

## Change Discipline

Changes under `mvp/`:

- do not require Change Requests,
- must not leak upward into Architecture or Governance,
- must be treated as disposable.

Canonical changes always flow **downward** from specifications.

---

## How to Use the MVP Safely

1. Read **Foundations/** first  
2. Understand **Architecture/** and **Governance/**  
3. Register experiments in **Experiments/**  
4. Run the MVP only to gather evidence  
5. Never infer authority from MVP behavior

---

## Final Note

The MVP directory exists to ensure that:

> **TM 3.0 can be executed without compromising  
> control, identity, or safety.**

Treat the MVP as a laboratory instrument, not a system of record.
