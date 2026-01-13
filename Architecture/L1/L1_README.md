# L1 — Execution Layer

> **Authority Level:** Normative (Architecture, subordinate to Foundations)  
> **Audience:** System architects, platform engineers, reviewers  
> **Purpose:** This directory defines the Execution Layer (L1) of Thinking Machine 3.0.

The **L1 Execution Layer** is responsible for *doing*, not *deciding*.

L1 exists to execute actions deterministically and transparently, without learning, reflection, or autonomy.

---

## Core Purpose of L1

L1 is designed to:

- execute prompts against foundation models,
- invoke external tools and APIs,
- return outputs exactly as produced,
- emit **mechanical telemetry**.

L1 is intentionally **non-intelligent beyond execution**.

> **If L1 starts “thinking”, the architecture is broken.**

---

## What L1 Is Allowed to Do

L1 **may**:

- call foundation models using provided prompts,
- invoke explicitly allowed tools,
- assemble execution context passed from L2,
- return raw outputs,
- log execution facts (inputs, outputs, timestamps).

L1 decisions are always **local, stateless, and reversible**.

---

## What L1 Is Explicitly Forbidden to Do

L1 **must not**:

- learn from past executions,
- modify prompts or reasoning strategies,
- revise its own outputs,
- evaluate correctness or quality,
- decide whether a task succeeded,
- store persistent memory,
- initiate Change Requests,
- interact with Governance or Experiments directly.

> **L1 has no memory, no preferences, and no goals.**

Any violation of these constraints is a critical architectural defect.

---

## Interaction with L2 (and Only L2)

L1 interacts **exclusively** with **L2 — Cognitive Control Layer**.

### Direction of Interaction

- **L2 → L1:** execution instructions, prompts, constraints  
- **L1 → L2:** raw outputs, execution metadata

L1 does **not**:
- interpret L2 intent,
- question L2 instructions,
- communicate with L3 or L4.

This strict interface ensures that:
- execution remains replaceable,
- reasoning remains auditable,
- learning remains governed.

---

## Replaceability and Isolation

L1 implementations must be:

- hot-swappable,
- provider-agnostic,
- isolated from higher-layer logic.

Replacing:
- an LLM provider,
- a tool runner,
- or an execution engine

must not affect L2–L4 semantics.

---

## Failure Handling

On failure, L1 must:

- fail explicitly,
- return error signals to L2,
- avoid retries unless instructed.

L1 must never:
- mask failures,
- auto-correct behavior,
- degrade silently.

---

## What Does *Not* Belong in L1

The following must never appear in this directory:

- reasoning logic,
- critique mechanisms,
- learning heuristics,
- governance rules,
- experiment definitions.

Those concerns live in higher layers.

---

## Architectural Invariants

The following invariants must always hold:

- L1 is stateless across runs
- L1 does not learn
- L1 does not self-revise
- L1 does not govern
- L1 executes only what it is told

Violation of any invariant breaks TM 3.0 compliance.

---

## Final Note

The L1 Execution Layer exists to ensure that:

> **Action is always simpler than thought,  
> and thought is always simpler than governance.**

Treat L1 as infrastructure, not intelligence.
