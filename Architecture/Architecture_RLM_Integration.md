# RLM Integration — Recursive Language Models in Thinking Machine

> **Status:** Normative (Architecture)  
> **Applies to:** TM 3.0 (reasoning upgrade), TM 4.0 (governed self-programming)  
> **Purpose:** Define how Recursive Language Models (RLMs) are integrated without violating TM layer invariants.

This document specifies **where recursion lives**, **who controls it**, and **how it is governed**.

---

## 1. Definition

A **Recursive Language Model (RLM)** is an inference framework in which a language model:
- treats large context as an external workspace,
- programmatically inspects that workspace,
- recursively invokes itself on subproblems,
- operates under explicit resource budgets.

RLM is an **inference-time scaling technique**, not training.

---

## 2. Layer Placement

| Layer | Responsibility |
|------|----------------|
| **L1 — Execution** | Workspace + recursion runtime |
| **L2 — Cognitive Control** | Recursive planning & stopping |
| **L3 — Metacognition** | Trace analysis & improvement proposals |
| **L4 — Governance** | Constitutional limits & rollback |

No layer may exceed its authority.

---

## 3. L1 — RLM Runtime (Execution Layer)

L1 provides **mechanical primitives only**.

### Required Primitives

- `workspace_put(name, blob)`
- `workspace_search(query) -> spans`
- `workspace_slice(span_id) -> text`
- `rlm_call(prompt, budget, tools_allowed) -> result`
- `emit_trace(event)`

L1 **must not**:
- decide recursion depth,
- select subgoals,
- evaluate success.

L1 is stateless in policy.

---

## 4. L2 — Recursive Control Logic

L2 determines:
- when to recurse,
- what subproblem to explore,
- when to stop.

### Mandatory Budget Fields

- `max_depth`
- `max_nodes`
- `max_tool_calls`
- `max_tokens`
- `max_cost`
- `no_progress_limit`

Unbounded recursion is prohibited.

---

## 5. Loop & Thrash Detection

L2 must halt recursion if:
- identical queries repeat,
- identical subtasks recur,
- no new evidence appears for N steps,
- depth increases without improvement.

---

## 6. L3 — Metacognitive Use of RLM Traces

L3 may:
- cluster recursion failure patterns,
- detect inefficiencies,
- propose new decomposition heuristics,
- propose budget or policy changes via experiments.

L3 **may not** modify runtime behavior directly.

---

## 7. L4 — Governance Constraints

L4 defines:
- maximum allowable recursion budgets,
- forbidden tool combinations,
- acceptable cost ceilings,
- automatic freeze / rollback triggers.

All RLM policy changes require governance approval.

---

## 8. TM 3.0 vs TM 4.0

### TM 3.0
- RLM improves reasoning quality.
- No self-modifying merges.

### TM 4.0
- RLM supports governed self-programming.
- Changes are versioned, auditable, and reversible.

---

## 9. Architectural Invariants

- Recursion is controlled, not emergent.
- Learning requires experiments.
- Governance always overrides execution.

Violation breaks TM compliance.
