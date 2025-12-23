# Thinking Machine 3.0  
## Whitepaper v0.1 (Draft)

**Status:** Draft  
**Authority Level:** Non-authoritative, derivative publication  
**Canonical Sources:** Foundations, Architecture, Governance, Experiments  
**Last Updated:** v0.1

---

## Executive Summary

Thinking Machine 3.0 (TM 3.0) is a **metacognitive governance framework** designed to systematically improve how large language model (LLM)–based systems reason over time.

Rather than training new foundation models or granting autonomy to agents, TM 3.0 operates *above* existing models as a structured layer for:
- observing reasoning behavior,
- evaluating outcomes,
- governing change,
- and enabling controlled cognitive improvement.

The core insight is simple but consequential:

> **Models think. TM 3.0 thinks about how models think.**

TM 3.0 introduces a disciplined alternative to ad‑hoc prompt tuning, uncontrolled self‑modification, and opaque agentic behavior. It replaces these with **explicit architecture, experimental learning, and governance constraints**.

---

## 1. Problem Statement

Modern LLM systems exhibit impressive capabilities, but they suffer from systemic weaknesses:

- Inconsistent reasoning quality across runs
- Fragile prompt-based improvements
- No durable memory of past failures
- Uncontrolled behavioral drift
- Lack of auditability and governance

Most current approaches attempt to solve these issues by:
- increasing model size,
- fine-tuning weights,
- or introducing autonomous agents.

These strategies increase capability but also **increase risk**.

TM 3.0 addresses a different question:

> *How can reasoning systems improve over time without becoming autonomous, opaque, or unsafe?*

---

## 2. Design Principles

TM 3.0 is built on the following core principles:

### 2.1 Separation of Concerns
Reasoning, learning, execution, and governance are separated into distinct layers.

### 2.2 Governance Before Capability
Any increase in system capability must be preceded by explicit governance rules.

### 2.3 Learning Through Experiments
Improvement is allowed only through registered, evaluated experiments.

### 2.4 No Autonomous Goal Formation
TM 3.0 does not generate its own goals or intentions.

### 2.5 Auditability and Traceability
Every change must be attributable, reviewable, and reversible.

---

## 3. System Architecture (L1–L4)

TM 3.0 is structured as a layered system:

### L1 — Execution Layer
- Stateless execution
- No learning or self-modification
- Replaceable engines

### L2 — Reasoning Layer
- Performs reasoning tasks
- Uses prompts and strategies
- No memory across runs

### L3 — Observation Layer
- Collects metrics and outcomes
- Detects failures, regressions, and patterns
- Produces evidence, not decisions

### L4 — Governance Layer
- Evaluates proposed changes
- Approves or rejects experiments
- Controls deployment and rollback

Each layer has **strictly bounded authority**.

---

## 4. Metacognition Without Agency

TM 3.0 enables metacognition without creating an agent.

Metacognition is defined as the system’s ability to:
- observe its own reasoning strategies,
- compare alternatives,
- and improve across runs.

Crucially, TM 3.0:
- does not introspect model weights,
- does not self-train,
- does not pursue objectives.

Metacognition is implemented as a **process**, not an identity.

---

## 5. Governance and Safety Model

Governance is a first-class architectural component.

Key mechanisms include:
- explicit decision classes,
- change request protocols,
- review thresholds based on risk,
- incident reporting and rollback.

Any capability change that alters risk posture is treated as a **governed change**, not an implementation detail.

This prevents:
- silent behavior shifts,
- accidental autonomy,
- and irreversible degradation.

---

## 6. Experimental Framework

TM 3.0 allows learning only through experiments.

An experiment must:
- be registered,
- define success and failure metrics,
- run in isolation,
- produce auditable results.

Negative results are preserved and valued.

Experiments do not directly modify the system; they **propose evidence**.

---

## 7. Evidence and Early Results

The bootstrap experiment (EXP‑0001) demonstrates:

- feasibility of metacognitive observation,
- separation between reasoning and learning,
- controlled iteration without drift.

These results validate the architectural premise but do not claim completeness.

---

## 8. Limitations and Boundaries

TM 3.0 explicitly does **not** address:
- AGI or general intelligence
- autonomous agents
- consciousness or intent
- foundation model training
- embodiment

These exclusions are deliberate design constraints.

---

## 9. Future Work (Non‑Binding)

Possible future directions include:
- richer evaluation metrics,
- additional decision classes,
- improved tooling for experiment analysis.

All future work remains subject to governance approval.

---

## 10. Conclusion

TM 3.0 reframes progress in reasoning systems as a **governance and systems-design problem**, not a race for autonomy.

By making improvement explicit, auditable, and constrained, TM 3.0 offers a path toward more reliable and trustworthy AI systems.

---

## References

See canonical documents in:
- `/Foundations`
- `/Architecture`
- `/Governance`
- `/Experiments`

---

**End of Draft v0.1**
