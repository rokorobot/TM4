# IMPL-003: EXP-0003 L3 Read-Only Trace Observer

## Goal Description
Implement the **L3 Trace Observer** to validate L1 execution artifacts without modifying them, serving as the "Metacognitive Eye" of the system.

## User Review Required
> [!NOTE]
> This is a read-only tool. It runs post-hoc on `trace.jsonl` files.

## Proposed Changes

### 1. New Tool
Create `tools/trace_observer.py`.

#### Logic
1. **Input:** Accepts a run directory path (e.g., `mvp/runs/run_ID`).
2. **Read:** Parses `trace.jsonl` line by line.
3. **Validate:**
   - Checks presence of `trace_schema_version`.
   - Checks structural invariants (e.g., `run_started` must precede `run_completed`).
   - Checks Adapter consistency (event metadata matches expected adapter).
4. **Output:** 
   - Prints `[PASS]` or `[FAIL]` with details.
   - Returns exit code 0 for success, 1 for failure.

### 2. Failure Analysis Prototype
Create `tools/failure_analyzer.py` (Simple Regex).
- Scans `result.json` for known error patterns (timeout, exception).
- Outputs a clustering classification.

## Verification Plan

### Automated Verification
1. **Schema V1 Check:** Run against a new `echo` run.
2. **Legacy Check:** Run against an old `acceptance` run (expect warnings or pass with v0 assumption).
3. **Failure Check:** Run against a known failed run (if available).

### Manual Verification
- Verify tool prints clear, colorful logs to stdout.
