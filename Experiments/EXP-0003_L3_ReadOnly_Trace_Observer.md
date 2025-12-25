# EXP-0003 — L3 Read-Only Trace Observer Validation

## Experiment Type
Tooling validation experiment (observation without intervention)

---

## Objective
Validate that a read-only L3 observer tool can inspect and validate L1 execution
artifacts without modifying runtime behavior, execution state, or evidence.

This experiment establishes that observation is strictly separated from execution.

---

## Scope
- Layer under test: **L3 (Observer / Operator Tooling)**
- Tool:
  - `tools/trace_observer.py`
- Inputs:
  - `mvp/runs/<run_id>/trace.jsonl`
  - `mvp/runs/<run_id>/result.json`
- Out of scope:
  - runtime execution
  - learning
  - memory
  - feedback into L1

---

## Hypothesis
If L3 observation is correctly isolated, then:

1. The observer can read L1 artifacts without writing or mutating state.
2. The observer can validate trace schema and invariants.
3. The observer can detect adapter/model differences.
4. Running the observer does not alter artifacts or future runs.

---

## Methodology

### Tool Description
`trace_observer.py` is a standalone, read-only validator that:
- parses `trace.jsonl` and `result.json`
- validates event count and order
- checks key invariants (adapter, model, layer, status)
- produces a human-readable summary
- optionally outputs JSON

The tool performs **no filesystem writes**.

### Execution Commands (Windows PowerShell)
```powershell
python .\tools\trace_observer.py --run-dir .\mvp\runs\run_616d9898256a04c4
python .\tools\trace_observer.py --run-dir .\mvp\runs\run_909f7c2c37f8d421
