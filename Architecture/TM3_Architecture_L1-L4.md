# Thinking Machine 3.0 – Architecture L1–L4 (v0.1)

> This document defines the layered architecture of Thinking Machine 3.0 (TM 3.0).
> All architectural decisions MUST remain consistent with TM3_Core_Definition.md.
> This is a living document and will be iteratively refined.

---

## Architectural Principles

The TM 3.0 architecture follows these non-negotiable principles:

1. **Separation of concerns**
   - Model ≠ cognition control ≠ memory ≠ governance
2. **Explicit layering**
   - Each layer has a clear responsibility boundary
3. **No hidden autonomy**
   - All adaptive behavior is observable, logged, and reversible
4. **Governed evolution**
   - Change is allowed only through defined mechanisms
5. **Simulation-first**
   - All self-improvement occurs in sandboxed environments

---

## L1 — Execution Layer (Operational Intelligence)

### Purpose
L1 is responsible for **task execution**. It is the only layer that directly interacts with foundation models and external tools.

### Responsibilities
- Prompt execution
- Tool calling (APIs, search, code, etc.)
- Context assembly (RAG, memory retrieval)
- Output generation

### Characteristics
- Stateless with respect to long-term evolution
- No self-reflection
- No learning across runs

### Components
- Task Router
- Prompt Templates
- Tool Interface
- Context Builder

### Explicit Non-Responsibilities
- Evaluating output quality
- Deciding how thinking should change
- Remembering past failures

L1 answers the question:
> **“What do we do right now?”**

---

## L2 — Cognitive Control Layer (Reasoning Orchestration)

### Purpose
L2 manages **how tasks are reasoned about** by structuring, critiquing, and validating L1 execution.

### Responsibilities
- Planning and decomposition
- Role-based reasoning (planner, critic, researcher)
- Output validation and critique
- Evidence vs inference separation

### Characteristics
- Multi-agent or multi-role
- Deterministic control logic around stochastic models
- No long-term self-modification

### Components
- Planner
- Critic / QA Gate
- Evidence Manager
- Revision Loop Controller

### Explicit Non-Responsibilities
- Changing prompts permanently
- Modifying policies
- Deciding system evolution

L2 answers the question:
> **“How should we think about this task?”**

---

## L3 — Metacognitive Layer (Self-Improvement Engine)

### Purpose
L3 enables **controlled improvement of thinking over time** through observation, hypothesis testing, and governed change.

### Responsibilities
- Logging failures and regressions
- Maintaining a persistent self-model
- Generating improvement hypotheses
- Running sandboxed experiments
- Versioned deployment and rollback

### Characteristics
- Cross-run persistence
- Experiment-driven change
- Fully auditable evolution

### Components
- Telemetry & Failure Logger
- Self-Model Registry
- Hypothesis Generator
- Experiment & Evaluation Harness
- Change Request (CR) Pipeline
- Rollback Manager

### Explicit Non-Responsibilities
- Direct task execution
- Autonomous goal creation
- Ungoverned architectural change

L3 answers the question:
> **“How should we change the way we think?”**

---

## L4 — Governance & Identity Layer (Stability and Values)

### Purpose
L4 ensures **long-term coherence, safety, and legitimacy** of TM 3.0.

### Responsibilities
- Defining system boundaries and invariants
- Managing values and priorities
- Detecting and preventing cognitive drift
- Approving or rejecting high-impact changes
- Red-teaming and adversarial evaluation

### Characteristics
- Slow-changing
- Conservative by design
- Human-in-the-loop by default

### Components
- Value & Constraint Registry
- Identity & Drift Monitor
- Governance Rules Engine
- Red-Team Simulation Agent
- Human Oversight Interface

### Explicit Non-Responsibilities
- Optimizing performance metrics
- Frequent iteration
- Autonomous evolution

L4 answers the question:
> **“Why do we think this way, and what must never change?”**

---

## Cross-Layer Interaction Summary

- L1 executes
- L2 controls reasoning
- L3 improves cognition
- L4 governs evolution

No layer may bypass another.
Downward control is allowed.
Upward influence is mediated and gated.

---

## Architectural Guardrails

- No layer may modify a lower layer directly
- All persistent changes require L3 CR approval
- All value-affecting changes require L4 review
- Emergency rollback must be possible at all times

---

## Status

- Architecture defined: ✔
- Core alignment verified: ✔
- Ready for detailed L1 design: ⏳

Next step:
> **Deep dive into L1 component design and interfaces**
