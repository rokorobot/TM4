# Thinking Machine 3.0 — L1 Execution Layer (Deep Dive) v1.0

> **Status:** Normative specification  
> **Audience:** System architects, senior engineers, reviewers  
> **Scope:** This document defines the complete and enforceable design of the L1 Execution Layer.  
>
> This document MUST remain consistent with:
> - TM3_Core_Definition.md
> - TM3_Architecture_L1-L4.md
> - TM3_Design_Rationale.md
>
> Any deviation from the constraints defined here constitutes an architectural violation.

---

## 1. Role of the L1 Execution Layer

The L1 Execution Layer is the **operational substrate** of Thinking Machine 3.0.

It is the **only layer** permitted to:
- interact directly with foundation models (LLMs),
- invoke external tools and APIs,
- produce user-facing outputs.

L1 does **not** perform reasoning oversight, learning, evaluation, or self-improvement.

**Primary question answered by L1:**

> **“What action is executed right now?”**

L1 must never answer *why* an action is executed, nor *whether* it was correct.

---

## 2. Non‑Negotiable Design Constraints

L1 is intentionally constrained to prevent emergent autonomy.

### 2.1 Statelessness
- No cross-run persistence
- No memory of past successes or failures
- No adaptive behavior across executions

### 2.2 Structural Determinism
- Identical inputs produce identical execution paths
- Any stochasticity is confined to the foundation model itself

### 2.3 No System Awareness
- L1 has no knowledge of L2, L3, or L4
- L1 does not know it is part of an adaptive system

### 2.4 Replaceability
- L1 must be fully replaceable without modifying higher layers
- L1 implementations must be interchangeable

### 2.5 Execution-Only Responsibility
- L1 executes instructions
- L1 never evaluates outcomes

---

## 3. Explicit Responsibilities

L1 is responsible for the following actions only:

- Task routing
- Context assembly
- Prompt instantiation
- Model invocation
- Tool invocation
- Output emission
- Mechanical logging

L1 is explicitly **not** responsible for:

- Quality assessment
- Retry logic
- Error recovery strategies
- Policy enforcement
- Optimization
- Evolutionary change

---

## 4. Component-Level Specification

### 4.1 Task Router

**Purpose**  
Classify incoming tasks into predefined execution categories.

**Constraints**
- Rule-based or lightweight classifier only
- Must not call the primary foundation model
- Must not learn from past routing decisions

**Example task categories**
- Factual
- Analytical
- Creative
- Code
- Safety-sensitive

The router produces a **routing label**, not a decision.

---

### 4.2 Context Builder

**Purpose**  
Assemble the execution context required for model invocation.

**Inputs**
- User input
- Retrieved memory fragments (RAG)
- System instructions

**Constraints**
- Pure data composition
- No prioritization, scoring, or inference
- No quality-based filtering

Context Builder output must be fully traceable and reproducible.

---

### 4.3 Prompt Template Engine

**Purpose**  
Select and instantiate a prompt template appropriate for the routed task.

**Rules**
- Templates are versioned and immutable at runtime
- L1 selects templates; it never edits them
- All template changes require L3 governance

Prompt templates are treated as executable specifications.

---

### 4.4 Model Interface

**Purpose**  
Provide a provider-agnostic interface to foundation models.

**Requirements**
- Uniform invocation contract
- No model selection logic
- No adaptive parameter tuning
- No performance optimization logic

**Canonical interface**
```
generate(prompt, parameters) → output
```

---

### 4.5 Tool Interface

**Purpose**  
Execute external tool calls on behalf of the model.

**Security constraints**
- Explicit allowlist only
- Static tool schemas
- No dynamic discovery
- No autonomous retries

All tool calls must be fully logged.

---

## 5. Execution Flow

The L1 execution flow is strictly linear:

```
Input
  → Task Router
  → Context Builder
  → Prompt Template Engine
  → Model Interface
  → Tool Interface (if required)
  → Output
```

No loops.  
No revisions.  
No internal retries.

Any deviation is escalated to L2.

---

## 6. State and Memory Model

L1 may maintain:
- Ephemeral session-local state
- Execution-scoped variables

L1 must never maintain:
- Persistent memory
- User profiles
- Performance metrics
- Historical execution context

All persistent memory belongs to L3.

---

## 7. Logging and Observability

L1 logs **mechanical facts only**:

- Input identifiers
- Output payloads
- Tool invocation details
- Execution timestamps
- Execution IDs

L1 must not log:
- Interpretations
- Evaluations
- Hypotheses
- Internal judgments

Logging exists solely to enable L3 analysis.

---

## 8. Failure Containment

L1 must fail **loudly and immediately**.

Acceptable failure modes:
- Explicit error return
- Controlled abort

Unacceptable behavior:
- Silent degradation
- Self-correction
- Implicit retries

L1 does not recover from failure.  
Recovery is the responsibility of L2.

---

## 9. Architectural Invariants

The following invariants must hold at all times:

- L1 never modifies itself
- L1 never evaluates correctness
- L1 never accumulates experience
- L1 never reasons about the system

If any invariant is violated, the system is no longer TM 3.0 compliant.

---

## 10. Architectural Verdict

A correct L1 implementation is:
- boring,
- predictable,
- auditable,
- replaceable.

> **L1 is the least intelligent layer by design —  
> and therefore the most critical for system integrity.**

---

## Next Step

Proceed to:

> **L2 — Cognitive Control Layer (Deep Dive)**

This is where reasoning structure begins, but still without metacognition.
