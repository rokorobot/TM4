# Thinking Machine 3.0 (TM 3.0)

**Thinking Machine 3.0** is a governed, metacognitive system architecture for building reflective AI systems **without uncontrolled autonomy**.

TM 3.0 is **not a model** and **not an agent**.  
It is a **framework, architecture, and governance system** that defines *how intelligent systems are allowed to reason, learn, and change over time*.

---

## What TM 3.0 Is

TM 3.0 provides:

- A **layered cognitive architecture (L1–L4)** with strict authority separation
- **Metacognition without agency** — observation and improvement without self-directed goals
- A **governed change process** (values, reviews, rollbacks, auditability)
- An **experiment-driven learning model**, not continuous self-modification
- A **reference implementation path** that is runnable, inspectable, and reversible

Core principle:

> **Models think.  
> TM 3.0 governs how thinking is structured, evaluated, and allowed to change.**

---

## What TM 3.0 Is Not

TM 3.0 is explicitly **not**:

- Artificial General Intelligence (AGI)
- An autonomous self-modifying system
- A single large language model
- A performance-optimization framework
- A black-box agent architecture

Any interpretation of TM 3.0 as an “AGI system” is incorrect.

---

## Repository Structure (High-Level)

```
thinking-machine-3.0/
├── Foundations/     # Project identity, scope, and structural definitions
├── Architecture/    # L1–L4 cognitive architecture specifications
├── Governance/      # Values, authority, change control, incident handling
├── Experiments/     # Hypotheses, evaluation suites, results, evidence
├── Publishing/      # Whitepapers, grants, technical memos, diagrams
└── mvp/             # Minimal runnable reference implementation
```

Each directory has a **single, non-overlapping responsibility**.

See canonical repository structure:
Foundations/Project_Repository_Structure/TM3_Project_Repository_Structure_v3.md
(this local subtree is illustrative and scoped to this section).


---

## Foundations (Start Here)

The **Foundations/** directory defines the project’s highest-order truths:

- **Core Definition** — what TM 3.0 is and is not
- **Design Rationale** — why architectural and governance choices were made
- **Repository Structure** — how this project is organized
- **Amendment Protocol** — how structure is allowed to change
- **Reference Implementation Architecture** — mapping from spec to real systems

Nothing in lower directories may contradict Foundations.

---

## Architecture Overview (L1–L4)

TM 3.0 separates intelligence concerns into four strict layers:

| Layer | Role |
|-----|-----|
| **L1** | Execution (stateless action) |
| **L2** | Cognitive control (reasoning, critique) |
| **L3** | Metacognition (observation, experiments, hypotheses) |
| **L4** | Governance & identity (values, authority, drift control) |

Authority flows **downward**.  
Learning proposals flow **upward**.  
No layer may bypass another.

---

## Governance Model

TM 3.0 treats governance as a **first-class system component**.

Governance defines:
- explicit values and priorities
- who may approve change
- how risk is reviewed
- how incidents and drift are handled
- how all governance changes are logged

Governance is not optional and not emergent.

---

## Experiments and Evidence

All learning in TM 3.0 occurs through:

- registered experiments
- predefined evaluation suites
- immutable result records
- governed change requests

Negative and inconclusive results are first-class citizens.

There is **no silent learning**.

---

## Minimal Runnable MVP

The `mvp/` directory contains a **minimal, runnable reference implementation** that:

- demonstrates L1–L3 separation
- supports the bootstrap metacognition experiment (TM3-EXP-0001)
- contains no autonomous adaptation
- is safe to run and inspect

The MVP demonstrates feasibility — it does not define system truth.

---

## Status

TM 3.0 is currently in **private development**.

- Architecture: defined
- Governance: defined
- Experiments: defined
- MVP scaffold: runnable
- Public release: planned, not committed

---

## License and Access

This repository is currently **private**.

Licensing and public access will be determined deliberately after:
- initial experiments are completed
- governance processes are exercised
- architectural stability is confirmed

---

## How to Navigate This Repository

1. Read **Foundations/** first
2. Review **Architecture/** next
3. Inspect **Governance/** carefully
4. Examine **Experiments/** for evidence
5. Run the **mvp/** only after understanding constraints

Skipping steps will lead to misunderstanding.

---

## Final Note

TM 3.0 is designed to answer a specific question:

> **How do we build systems that can reflect and improve their reasoning  
> without surrendering control over values, identity, or safety?**

This repository is the answer in progress.
