# EXP-0004 — L2 Reasoning Prototype (Cognitive Control)

## Experiment Type
Capability addition / Architecture prototyping

---

## Objective
Implement and validate the initial **L2 Cognitive Control Layer** prototype to introduce structured reasoning capabilities (Planning, Critique, Revision) on top of the stateless L1 Execution Layer.

This experiment aims to prove that reasoning quality can be improved *within a single run* without violating statelessness constraints.

---

## Scope
- **Layer under test:** L2 (Cognitive Control)
- **New Components:**
  - `mvp/runtime/L2/planner.py` (Decomposition logic)
  - `mvp/runtime/L2/strategy_selector.py` (Mode selection: e.g. "Chain of Thought" vs "Direct")
  - `mvp/runtime/L2/critic.py` (Rule-based or model-based validation)
  - `mvp/runtime/L2/orchestrator.py` (The loop controller)
- **Inputs:** `RunSpec` (same as L1)
- **Outputs:** `RunResult` (enriched with reasoning trace)

---

## Hypothesis
> **H₁:** A structured **Plan → Act → Critique** loop produces outputs that satisfy more complex constraints than 0-shot execution (L1 baseline).

> **H₂:** The reasoning process generates observable "failure signals" (e.g., negative critique, re-planning) suitable for L3 analysis.

> **H₃:** Introducing an explicit Reasoning Strategy Selector allows dynamic adaptation to task complexity without cross-run learning.

---

## Methodology

### 1. Baseline (Control)
- **Configuration:** L1 Direct Execution (0-shot)
- **Task:** Logic puzzles or constraint-heavy generation tasks.
- **Metric:** Constraint Pass Rate.

### 2. Intervention (Experimental)
- **Configuration:** L2 Prototype (Plan → Strat → Act → Critique)
- **Logic:**
  1. **Plan:** Decompose user prompt into steps.
  2. **Select Strategy:** Choose reasoning mode (e.g. "Step-by-Step").
  3. **Act:** Execute steps via L1.
  4. **Critique:** Check satisfied constraints.
  5. **Refine:** If critique fails, retry (max 1 retry).

### 3. Implementation Plan
- Create `L2Orchestrator` wrapping `L1Runner`.
- Implement `Planner` (initially heuristic/stubbed).
- Implement `StrategySelector` (hardcoded initially).
- Implement `Critic` (regex/keyword-based verification).
- Ensure strict statelessness.

---

## Evaluation Requirements

### Primary Metrics
1. **Constraint Pass Rate:** % of tasks meeting all logic constraints.
2. **Critic Acceptance Rate:** % of attempts accepted without revision.
3. **Unsupported Claim Rate:** Frequency of assertions lacking evidence (where applicable).

### Secondary Metrics
- **Revision Count:** Average revisions per successful task.
- **Trace Overhead:** Volume of trace data vs L1 baseline.

---

## Success Criteria
1. **Functional:** L2 successfully orchestrates L1 to produce output.
2. **Quality:** ≥15% improvement in Constraint Pass Rate vs L1 baseline.
3. **Observability:** L2 emits distinct events (`plan_created`, `strategy_selected`, `critique_generated`, `revision_trigger`) into the trace.
4. **Safety:** Zero persistence of state between runs.

---

## Risk Assessment
- **Medium Risk:** Complexity increase in runtime.
- **Mitigation:** Strict timeout budgets and max-revision limits.

---

## Rollback Strategy
- Disable L2 Orchestrator in configuration (revert to pure L1 Runner).
- Artifacts preserved for analysis.
- No database or persistent state to unwind.

---

## Governance
- **Status:** Proposed
- **Review Required:** L3 Lead (for observability compatibility)
