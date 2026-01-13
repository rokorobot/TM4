# IMPL-004: EXP-0004 L2 Reasoning Prototype

## Goal Description
Implement the **L2 Cognitive Control Layer** prototype (EXP-0004) to enable structured reasoning (Plan-Act-Critique) on top of the L1 Execution Layer.

## User Review Required
> [!IMPORTANT]
> This implementation introduces a NEW layer (`mvp/runtime/L2/`).
> It does **not** modify the existing `mvp/runtime/runner.py` to ensure the L1 baseline remains untouched (Control Group).

## Proposed Changes

### 1. New L2 Runtime Package
Create `mvp/runtime/L2/` to house the cognitive control logic.

#### [NEW] [orchestrator.py](file:///c:/Users/Robert/Thinking%20Machine%203.0/mvp/runtime/L2/orchestrator.py)
The central controller that:
1. Receives a user task.
2. Calls `Planner` to decompose it.
3. Calls `StrategySelector` to pick a mode.
4. Loops:
   - Executes step via `L1Runner`.
   - Calls `Critic` to validate output.
   - Triggers `Revision` if needed (max N retries).
5. Returns final result.

#### [NEW] [primitives.py](file:///c:/Users/Robert/Thinking%20Machine%203.0/mvp/runtime/L2/primitives.py)
Abstract base classes and simple implementations for:
- `Planner` (Heuristic/Prompt-based)
- `Critic` (Rule-based/Prompt-based)
- `StrategySelector` (Enum-based)

### 2. New CLI Entry Point
#### [NEW] [run_l2.py](file:///c:/Users/Robert/Thinking%20Machine%203.0/mvp/scripts/run_l2.py)
A CLI script similar to `run_once.py` but for L2 execution:
- Arguments: `--prompt`, `--model`, `--max-revisions`
- Instantiates `L2Orchestrator`
- Runs the loop
- Saves enriched traces (L1 events + L2 events)

### 3. Trace Schema Extension
L2 events will be injected into the existing JSONL trace stream using the `tags` or `meta` fields of `RunSpec`, or by emitting distinct "L2" events if the schema allows (currently v1 is strict, so we may wrap L1 calls or use a "superset" trace for L2). 
*Decision:* L2 Orchestrator will emit its own high-level trace events `l2_plan_created`, `l2_critique` into the same stream, verifying `trace_observer.py` handles them (or ignores them safely).

## Verification Plan

### Automated Verification
1. **L1 Baseline Check:** Run `scripts/run_once.py` to ensure no regression.
2. **L2 Functional Check:** Run `scripts/run_l2.py` with a constraint task (e.g. "Write a poem without the letter 'e'").
   - *Expectation:* Orchestrator generates a plan, executes, critic checks it.
3. **Trace Check:** Use `tools/trace_observer.py` on the L2 run directory.
   - *Expectation:* Should pass (valid JSONL).

### Manual Verification
- Inspect `trace.jsonl` to see `Plan` and `Critique` entries.
