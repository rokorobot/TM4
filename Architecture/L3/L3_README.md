# L3 — Metacognitive Layer

> **Authority Level:** Normative (Architecture, subordinate to Foundations; constrained by Governance)  
> **Audience:** System architects, research engineers, reviewers  
> **Purpose:** This directory defines the Metacognitive Layer (L3) of Thinking Machine 3.0.

The **L3 Metacognitive Layer** is responsible for *observing, evaluating, and proposing improvements* to how the system reasons — **without directly changing behavior**.

L3 introduces **learning without agency**.

---

## Core Purpose of L3

L3 exists to:

- observe reasoning outcomes across runs,
- aggregate and analyze failure signals,
- maintain an explicit system self-model,
- generate falsifiable improvement hypotheses,
- trigger governed experiments.

L3 is the **only layer permitted to learn across runs**, but it may **never act unilaterally**.

> **If L3 changes behavior directly, the architecture is broken.**

---

## What L3 Is Allowed to Do

L3 **may**:

- collect telemetry from L1 and L2,
- cluster and classify recurring failure modes,
- maintain a persistent, auditable self-model,
- propose experiments to test improvements,
- generate Change Requests (CRs) with evidence,
- request evaluation via predefined suites.

All L3 outputs are **proposals**, not actions.

---

## What L3 Is Explicitly Forbidden to Do

L3 **must not**:

- modify prompts, strategies, or configurations directly,
- inject feedback into L1 or L2 execution paths,
- bypass experiment registration or evaluation,
- approve its own changes,
- redefine values or identity,
- suppress negative or inconclusive results.

> **L3 can suggest change, but never decide it.**

Any direct behavioral modification from L3 is a critical violation.

---

## Interaction with Other Layers

### Interaction with L2

- **L2 → L3:** critique signals, failure tags, telemetry  
- **L3 → L2:** none (no direct feedback loops)

L3 observes L2; it does not guide it.

---

### Interaction with L1

- **L1 → L3:** execution metadata and raw signals  
- **L3 → L1:** none

L3 never participates in execution.

---

### Interaction with L4 (Governance)

- **L3 → L4:** Change Requests, experiment proposals, evidence summaries  
- **L4 → L3:** approvals, rejections, constraints

All L3 learning is **gated by governance**.

---

## Experiment-Centered Learning Model

L3 learning occurs only through:

1. registered experiments,
2. predefined evaluation suites,
3. immutable result records,
4. governed change approval.

There is **no online, continuous, or implicit learning**.

---

## Self-Model Responsibility

L3 maintains an explicit self-model that includes:

- known strengths,
- known failure modes,
- confidence boundaries,
- unresolved uncertainties.

The self-model is descriptive, not aspirational.

---

## Replaceability and Transparency

L3 implementations must be:

- replaceable without affecting L1 or L2 semantics,
- fully observable and auditable,
- deterministic in control flow (not outcomes).

Learning logic must never be hidden inside opaque components.

---

## Failure Handling

On failure, L3 must:

- record evidence,
- preserve negative results,
- escalate via governance channels.

L3 must never:

- auto-correct behavior,
- discard unfavorable data,
- optimize metrics silently.

---

## What Does *Not* Belong in L3

The following must never appear in this directory:

- execution logic,
- reasoning strategies,
- governance authority,
- publishing narratives.

Those concerns live in other layers.

---

## Architectural Invariants

The following invariants must always hold:

- L3 does not execute
- L3 does not reason within a run
- L3 does not govern
- L3 does not self-approve changes
- L3 learning is experiment-driven

Violation of any invariant breaks TM 3.0 compliance.

---

## Final Note

The L3 Metacognitive Layer exists to ensure that:

> **The system can learn about itself  
> without becoming self-directing or self-authorizing.**

Treat L3 as the system’s *reflective observer*, not its will.
