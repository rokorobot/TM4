# RLM Integration Architecture

## What it gives you
- Clear definition of Recursive Language Models in TM terms
- Exact placement across L1–L4
- Explicit budgets, stop rules, and invariants
- Clean distinction between TM 3.0 (reasoning upgrade) and TM 4.0 (governed self-programming)

This is the authoritative architectural contract for recursion.

---

## L1 — Execution Layer: RLM “Workspace Runtime”

**L1 hosts the environment, not the intelligence.**

L1 provides:
- A **workspace** (e.g., Python REPL variable holding the full context, docs, repo, etc.)
- **Read/Query primitives** (search, slice, summarize, extract)
- A **recursive-call primitive** (call the same model on a subproblem with a bounded budget)

This matches the “context offloaded into a REPL variable” instantiation described in RLM.

> **Hard Rule:** L1 never decides what to query next or how deep recursion goes.

### Primitives
- `workspace_put(name, blob)`
- `workspace_search(query) -> spans`
- `workspace_slice(span_id) -> text`
- `rlm_call(subtask_prompt, budget, tools_allowed) -> result`
- `emit_trace(event)` (node_id, parent_id, action, cost, outcome)

---

## L2 — Cognitive Control: Recursive Planner + Stopper

**L2 decides recursion.**

This is where you place:
- Task decomposition
- Selection of what chunk/query to pull from workspace
- Recursive call orchestration
- Bounded critique/revision loops

> **Hard Rule:** Bounded recursion (depth/steps/tool calls) + explicit stop criteria to avoid infinite loops.

### Components
- **Recursive Planner**: Decomposes tasks.
- **Budget Object**:
    - `max_depth`
    - `max_nodes`
    - `max_tool_calls`
    - `max_tokens`
    - `max_cost`
    - `must_improve_metric` (optional)
- **Stopper**: Detects when to halt recursion based on budget or lack of progress.

---

## L3 — Metacognition: “RLM Trace Miner”

**RLM produces rich traces (subqueries, tree depth, cost).**

L3 should:
- Detect loop/thrash patterns
- Find systematic failure modes (“keeps rereading”, “fanout explosion”)
- Propose better decomposition heuristics
- Propose governance-safe changes via experiments

> **Hard Rule:** L3 proposes; it never patches L2/L1 directly.

### Loop/Thrash Detection (L2 Guardrail)
Stop when:
- Repeated identical queries / slices
- Repeated identical subtask prompts
- No new evidence retrieved in N steps
- Depth grows without improvement signal

---

## L4 — Governance: Recursion Constitution

**L4 defines the safety boundaries.**

L4 defines:
- Allowed tool classes during recursion
- Hard budgets (depth, fanout, steps, cost ceilings)
- Forbidden patterns (e.g., recursion without progress, unsafe tool combos)
- Rollback/freeze triggers if recursion behavior drifts

This is exactly how you make “powerful inference-time scaling” safe and auditable.

---

## TM 3.0 vs TM 4.0

### TM 3.0
- **RLM is a runtime reasoning upgrade**, not self-modification.
- L2 can use recursion to solve long-context tasks better.
- L3 can evaluate and propose improvements.
- L4 gates any policy changes.
- ✅ **Safe “RLM reasoning”**
- ❌ **No “self-programming merges”**

### TM 4.0
- **RLM becomes the engine for governed self-programming.**
- L2 uses RLM to explore code/docs/genome.
- L3 proposes “mutations” (policy/strategy updates) based on trace evidence.
- L4 approves merges into the versioned “genome”.
- ✅ **Full “learn how to learn” loop, governed**
