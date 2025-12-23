# Thinking Machine 3.0 — L2 Cognitive Control Layer (Deep Dive) v1.0

> **Status:** Normative specification  
> **Audience:** System architects, senior engineers, reviewers  
> **Scope:** This document defines the complete and enforceable design of the L2 Cognitive Control Layer.
>
> This document MUST remain consistent with:
> - TM3_Core_Definition.md
> - TM3_Architecture_L1-L4.md
> - TM3_Design_Rationale.md
> - TM3_L1_Execution_Layer_Deep_Dive.md
>
> Any deviation from the constraints defined here constitutes an architectural violation.

---

## 1. Role of the L2 Cognitive Control Layer

The L2 Cognitive Control Layer governs **how reasoning is performed** without changing **what the system is** or **how it evolves over time**.

L2:
- structures reasoning,
- decomposes tasks,
- validates outputs,
- controls execution flow,

but does **not**:
- learn across runs,
- modify prompts or policies persistently,
- change system goals or values.

**Primary question answered by L2:**

> **“How should this task be reasoned about?”**

---

## 2. Position in the TM 3.0 Stack

L2 sits strictly between:

- **L1 (Execution)** — which executes actions blindly
- **L3 (Metacognition)** — which improves reasoning over time

L2 is:
- intelligent,
- adaptive within a run,
- but non-evolutionary across runs.

This separation is critical to prevent hidden learning and uncontrolled drift.

---

## 3. Non-Negotiable Design Constraints

### 3.1 No Cross-Run Learning
- L2 maintains no persistent state across executions
- All adaptations are discarded after the run ends

### 3.2 No Self-Modification
- L2 cannot modify:
  - prompts,
  - routing logic,
  - policies,
  - model selection rules.

### 3.3 Deterministic Control
- Reasoning structure is deterministic
- Stochasticity is limited to L1 model inference

### 3.4 Authority Without Permanence
- L2 may override or halt L1 actions
- L2 cannot alter future behavior

---

## 4. Core Responsibilities

L2 is responsible for:

- Task decomposition and planning
- Reasoning strategy selection
- Critique and validation of outputs
- Revision control within a single run
- Enforcement of reasoning constraints

L2 is explicitly **not** responsible for:

- Performance optimization
- Long-term improvement
- Value alignment
- Governance decisions

---

## 5. Component-Level Specification

### 5.1 Planner

**Purpose**  
Decompose tasks into structured steps.

**Characteristics**
- Stateless across runs
- Deterministic planning logic
- Explicit step ordering

Planner output is an **execution plan**, not an opinion.

---

### 5.2 Reasoning Strategy Controller

**Purpose**  
Select the appropriate reasoning mode for the task.

**Examples**
- Direct answer
- Step-by-step reasoning
- Tool-augmented reasoning
- Evidence-first reasoning

**Constraints**
- Strategies are predefined
- No strategy generation or mutation

---

### 5.3 Critic / Validation Gate

**Purpose**  
Evaluate outputs produced by L1.

**Capabilities**
- Detect logical inconsistencies
- Detect missing evidence
- Detect policy violations
- Detect hallucinations

**Authority**
- Accept output
- Request revision
- Abort execution

Critic decisions are final within the run.

---

### 5.4 Revision Controller

**Purpose**  
Manage limited, controlled revision cycles.

**Constraints**
- Maximum number of revisions is fixed
- No infinite loops
- Each revision must address a specific critique

Revision exists **only** within a single run.

---

### 5.5 Evidence Manager

**Purpose**  
Separate claims from evidence.

**Responsibilities**
- Track which statements require evidence
- Verify presence of supporting sources
- Prevent unsupported assertions

---

## 6. Reasoning Flow

Canonical L2 reasoning loop:

```
Task
  → Planner
  → Reasoning Strategy Selection
  → L1 Execution
  → Critic Evaluation
      → (optional) Revision
  → Final Output
```

L2 may loop **within strict bounds**.  
L2 must never loop indefinitely.

---

## 7. State and Memory Model

L2 may maintain:
- Execution-local reasoning state
- Temporary plans and critiques

L2 must not maintain:
- Persistent memory
- Performance statistics
- User profiles
- Cross-run preferences

All persistence belongs to L3.

---

## 8. Failure Handling

L2 handles failures by:
- halting execution,
- escalating errors,
- marking the run as failed.

L2 must never:
- silently degrade output,
- bypass validation,
- retry indefinitely.

---

## 9. Architectural Invariants

The following invariants must always hold:

- L2 reasoning is bounded
- L2 has authority only within a run
- L2 does not evolve
- L2 cannot affect system identity

Violation of any invariant breaks TM 3.0 compliance.

---

## 10. Architectural Verdict

A correct L2 implementation is:

- structured,
- bounded,
- skeptical,
- disposable.

> **L2 is the mind of the system —  
> but it leaves no memory behind.**

---

## Next Step

Proceed to:

> **L3 — Metacognitive Layer (Deep Dive)**

This is where controlled, cross-run learning begins.
