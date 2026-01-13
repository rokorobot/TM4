# TM4_RLM_Trace_Schema — Recursive Reasoning Trace Specification

> **Status:** Normative (Experiments / Analysis)  
> **Applies to:** TM 4.0 RLM-enabled runs  
> **Purpose:** Define a complete, auditable trace schema for Recursive Language Model (RLM) execution.

This schema ensures **deep analysis, replayability, and governance oversight** of recursive reasoning.

---

## 1. Design Principles

- **Completeness:** Every recursive action is recorded
- **Causality:** Parent–child relationships are explicit
- **Auditability:** Governance can reconstruct decisions
- **Immutability:** Traces are append-only

---

## 2. Trace Object (Top-Level)

Each run produces a single trace object:

```json
{
  "run_id": "uuid",
  "experiment_id": "TM4-EXP-RLM-OPT-001",
  "timestamp_start": "ISO-8601",
  "timestamp_end": "ISO-8601",
  "model_id": "string",
  "governance_profile": "string",
  "budget": { },
  "nodes": [ ],
  "summary": { }
}
```

---

## 3. Budget Object

```json
{
  "max_depth": 5,
  "max_nodes": 50,
  "max_tool_calls": 40,
  "max_tokens": 25000,
  "max_cost": "USD",
  "no_progress_limit": 3
}
```

---

## 4. Node Object

Each recursive step is a node:

```json
{
  "node_id": "uuid",
  "parent_id": "uuid | null",
  "depth": 0,
  "action_type": "workspace_search | workspace_slice | rlm_call | tool_call | stop",
  "input": "string",
  "output": "string",
  "tools_used": [ ],
  "cost": {
    "tokens": 0,
    "usd": 0.0
  },
  "signals": {
    "progress": true,
    "loop_detected": false,
    "error": null
  },
  "timestamp": "ISO-8601"
}
```

---

## 5. Summary Object

```json
{
  "success": true,
  "termination_reason": "completed | budget_exhausted | loop_detected | governance_abort",
  "final_depth": 3,
  "total_nodes": 17,
  "total_cost": {
    "tokens": 12345,
    "usd": 4.32
  },
  "quality_score": 0.87
}
```

---

## 6. Governance Hooks

The following fields are **governance-critical**:

- `termination_reason`
- `loop_detected`
- `budget_exhausted`
- `tools_used`
- `total_cost`

Any violation triggers governance review.

---

## 7. Invariants

- No node may exist without a parent (except root)
- Depth must never exceed `max_depth`
- Cost must never exceed `max_cost`
- Traces are immutable after write

---

## Final Note

This schema exists to ensure that:

> **Recursive reasoning is observable, explainable,  
> and always subject to governance review.**
