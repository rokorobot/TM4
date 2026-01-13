# L4 — Governance & Identity Layer

> **Authority Level:** Highest (Architecture layer; ultimate authority subject only to Foundations)  
> **Audience:** Project maintainers, governance leads, reviewers, safety officers  
> **Purpose:** This directory defines the Governance & Identity Layer (L4) of Thinking Machine 3.0.

The **L4 Governance & Identity Layer** is responsible for *who the system is allowed to be* and *how change is authorized*.

L4 introduces **authority without execution**.

---

## Core Purpose of L4

L4 exists to:

- define and preserve system identity,
- enforce core values and invariants,
- approve or reject proposed changes,
- govern learning and capability evolution,
- handle incidents and drift.

L4 is the **only layer with authority to approve change**, and it **never executes actions**.

> **If L4 executes behavior, the architecture is broken.**

---

## What L4 Is Allowed to Do

L4 **may**:

- define and update values (via governed process),
- approve or reject Change Requests (CRs),
- authorize experiments and deployments,
- enforce rollbacks and freezes,
- record governance decisions immutably,
- classify and respond to incidents.

All L4 actions are **explicit, reviewable, and logged**.

---

## What L4 Is Explicitly Forbidden to Do

L4 **must not**:

- execute prompts or actions,
- perform reasoning within runs,
- learn or adapt automatically,
- bypass review protocols,
- modify lower layers directly,
- suppress incident reporting.

> **L4 governs change; it does not produce behavior.**

Any direct execution or learning at L4 is a critical violation.

---

## Interaction with Other Layers

### Interaction with L3 (Metacognition)

- **L3 → L4:** Change Requests, experiment proposals, evidence summaries  
- **L4 → L3:** approvals, rejections, constraints, rollback instructions

L4 is the gatekeeper for all learning outcomes.

---

### Interaction with L2 and L1

L4 has **no direct interaction** with L2 or L1.

All influence is mediated through:
- approved changes,
- versioned deployments,
- governance decisions.

---

## Identity and Invariants

L4 enforces:

- system identity boundaries,
- non-negotiable safety constraints,
- value priorities,
- long-term coherence.

Identity is **explicitly defined**, not emergent.

---

## Change Control Model

All changes must follow:

1. Proposal (usually from L3)
2. Risk classification
3. Independent review
4. Approval or rejection
5. Logged decision
6. Controlled deployment or rollback

There is **no fast path** around governance.

---

## Incident and Drift Handling

L4 is responsible for:

- detecting governance-level incidents,
- classifying severity,
- enforcing containment,
- initiating corrective actions,
- preserving full incident records.

Silencing incidents is prohibited.

---

## Replaceability and Stability

L4 processes must be:

- stable over time,
- minimally mutable,
- human-auditable,
- resistant to automation shortcuts.

Governance evolves **slowly and deliberately**.

---

## What Does *Not* Belong in L4

The following must never appear in this directory:

- execution code,
- reasoning logic,
- learning algorithms,
- experiment results,
- publishing narratives.

Those concerns live elsewhere.

---

## Architectural Invariants

The following invariants must always hold:

- L4 does not execute
- L4 does not reason within runs
- L4 does not learn autonomously
- L4 is the sole authority for change
- L4 decisions are immutable and auditable

Violation of any invariant breaks TM 3.0 compliance.

---

## Final Note

The L4 Governance & Identity Layer exists to ensure that:

> **TM 3.0 can evolve safely  
> without ever losing control over who it is.**

Treat L4 as constitutional infrastructure, not operational logic.
