# Appendix — Architecture (Thinking Machine 3.0)

**Document Type:** Whitepaper Appendix  
**Authority Level:** Non-authoritative (derivative)  
**Canonical Reference:** `/Architecture/`  
**Purpose:** Provide architectural clarification and cross-links for external readers.

This appendix **explains** the TM 3.0 architecture.  
It does not define or modify it.

If a conflict exists, canonical Architecture documents prevail.

---

## A1. Architectural Overview

Thinking Machine 3.0 (TM 3.0) is structured as a **four-layer system (L1–L4)** designed to strictly separate:

- execution,
- reasoning,
- observation,
- governance.

This separation is intentional and foundational to safety, auditability, and controlled improvement.

For the authoritative definition, see:
- `/Architecture/TM3_Architecture_L1-L4.md`

---

## A2. Layer Responsibilities (Summary)

### L1 — Execution Layer
- Stateless task execution
- No learning
- No self-modification
- Replaceable engines

Canonical source:
- `/Architecture/L1/`

---

### L2 — Reasoning Layer
- Performs reasoning and inference
- Applies prompts and strategies
- No cross-run memory
- No authority to change itself

Canonical source:
- `/Architecture/L2/`

---

### L3 — Observation Layer
- Collects metrics, logs, and outcomes
- Detects regressions and patterns
- Produces evidence only
- Makes no decisions

Canonical source:
- `/Architecture/L3/`

---

### L4 — Governance Layer
- Reviews evidence and proposals
- Approves or rejects changes
- Controls deployment and rollback
- Owns risk posture

Canonical source:
- `/Architecture/L4/`

---

## A3. Authority Boundaries

A core architectural invariant:

> No layer may both **decide** and **act** on system change.

Specifically:
- L2 cannot modify its own reasoning strategies
- L3 cannot deploy changes
- L4 cannot execute tasks

This prevents agency emergence through architectural shortcuts.

---

## A4. Data and Control Flow (Narrative)

Typical flow:
1. L1 executes a task
2. L2 produces reasoning output
3. L3 records outcomes and metrics
4. Evidence is evaluated
5. L4 governs any proposed change

At no point does the system:
- generate its own goals
- self-deploy unreviewed changes
- bypass governance gates

---

## A5. Relationship to Experiments

Experiments are not a layer.
They are a **governed process** spanning L2–L4.

See:
- `/Experiments/`
- `/Publishing/Diagrams/Experiments/`

---

## A6. Why This Architecture Matters

This architecture ensures:

- improvement without autonomy
- learning without self-modification
- power without agency
- evolution without drift

It is the structural backbone of TM 3.0’s safety posture.

---

**End of Appendix — Architecture**
