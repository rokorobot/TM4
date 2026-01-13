# L2 — Cognitive Control Layer

> **Authority Level:** Normative (Architecture, subordinate to Foundations)  
> **Audience:** System architects, reasoning engineers, reviewers  
> **Purpose:** This directory defines the Cognitive Control Layer (L2) of Thinking Machine 3.0.

The **L2 Cognitive Control Layer** is responsible for *how reasoning is performed*, not *what the system learns over time* and not *what the system is allowed to become*.

L2 introduces **intelligence without memory**.

---

## Core Purpose of L2

L2 exists to:

- structure reasoning processes,
- decompose tasks into steps,
- select reasoning strategies,
- critique and validate outputs,
- manage bounded revision loops.

L2 is the **thinking layer**, but it leaves **no trace after a run completes**.

> **If L2 starts learning, the architecture is broken.**

---

## What L2 Is Allowed to Do

L2 **may**:

- create execution plans for a task,
- select predefined reasoning strategies,
- invoke L1 to execute prompts,
- critique L1 outputs for correctness, coherence, and safety signals,
- request limited revisions within a run,
- halt execution on detected failures.

All L2 behavior is **run-scoped and ephemeral**.

---

## What L2 Is Explicitly Forbidden to Do

L2 **must not**:

- persist memory across runs,
- modify prompts or strategies permanently,
- learn from past executions,
- change evaluation metrics,
- initiate Change Requests,
- interact directly with Governance,
- bypass L3 experimentation.

> **L2 reasons, but does not remember.**

Any persistent adaptation at L2 is a critical violation.

---

## Interaction with Other Layers

### Interaction with L1

- **L2 → L1:** prompts, execution constraints, retry instructions  
- **L1 → L2:** raw outputs, execution metadata

L2 never executes actions directly.

---

### Interaction with L3

- **L2 → L3:** failure signals, critique outcomes, telemetry  
- **L3 → L2:** none (L3 does not feed behavior changes directly)

L2 provides **evidence**, not learning.

---

### Interaction with L4

L2 has **no direct interaction** with Governance (L4).  
All governance mediation occurs above L2.

---

## Bounded Revision Model

L2 may perform revisions only if:

- a specific critique signal is present,
- a predefined maximum revision count is enforced,
- each revision addresses an explicit failure.

Infinite loops, self-refinement, or open-ended retries are prohibited.

---

## Replaceability and Determinism

L2 implementations must be:

- deterministic at the control-logic level,
- replaceable without affecting system identity,
- auditable via logs and critique traces.

Replacing an L2 implementation must not change L3 or L4 semantics.

---

## Failure Handling

On failure, L2 must:

- stop execution deterministically,
- surface failure signals,
- escalate via telemetry.

L2 must never:

- suppress errors,
- silently degrade output,
- auto-adapt behavior.

---

## What Does *Not* Belong in L2

The following must never appear in this directory:

- persistent memory stores,
- learning algorithms,
- experiment logic,
- governance rules,
- value definitions.

Those concerns live in higher layers.

---

## Architectural Invariants

The following invariants must always hold:

- L2 is stateless across runs
- L2 does not learn
- L2 does not self-modify
- L2 does not govern
- L2 controls reasoning only within a run

Violation of any invariant breaks TM 3.0 compliance.

---

## Final Note

The L2 Cognitive Control Layer exists to ensure that:

> **Reasoning is structured and corrigible,  
> but never self-directing or self-improving.**

Treat L2 as a *temporary mind*, not a memory.
