# TM3 Regression & Invalidation Rules
Version: 1.0

## Purpose
This document defines **objective, automatic pass/fail criteria** for TM3 baseline behavior
and specifies what must happen when a regression is detected.

It exists to prevent:
- silent drift
- “it still runs” acceptance
- ungoverned changes to L1/L3 semantics

---

## Scope
Applies to:
- MVP L1 execution runs written to `mvp/runs/<run_id>/`
- L3 read-only observation tooling that inspects those runs

Out of scope:
- new capability authorizations (those require experiment registration)
- non-MVP production systems (not defined here)

---

## Baseline Anchors (Authoritative References)
The following experiments define the **current accepted baseline**:

- **EXP-0001** — L1 baseline execution (echo adapter)
- **EXP-0002** — L1 replaceability via second deterministic adapter (fixed adapter)
- **EXP-0003** — L3 read-only trace observer validation

Milestone tags:
- `mvp-v0.1` — L1 baseline milestone
- `tm3-observer-v0.1` — L3 observer milestone

---

## Definitions

### Run Artifact Set (RAS)
A run is considered “present” if the directory exists:

`mvp/runs/<run_id>/`

and contains:
- `trace.jsonl`
- `result.json`

### Trace Event Sequence (TES)
A run is considered “trace-valid” if `trace.jsonl` contains **exactly 3** JSONL events,
in **strict** order:

1. `run_started`
2. `model_called`
3. `run_completed`

---

## Regression Categories

### Category A — Structural Regressions (Automatic FAIL)
These are non-negotiable. If any occur, the run is **invalid**.

A1. Missing artifacts:
- `trace.jsonl` missing OR
- `result.json` missing

A2. Trace cannot be parsed as valid JSONL.

A3. Trace Event Sequence violation:
- not exactly 3 events, OR
- event names/order differ from TES

A4. run_id inconsistency:
- events do not share the same `run_id`

A5. Adapter/model inconsistency:
- adapter differs between `run_started` and `model_called`, OR
- model differs between `run_started` and `model_called`

A6. Completion failure:
- `run_completed.data.status != "ok"` OR
- `result.json.status != "ok"`

---

### Category B — Semantic Regressions (Automatic FAIL)
These indicate a violation of L1 or L3 semantics.

B1. Evidence of learning / self-modification signals in trace:
Any event types or fields suggesting:
- policy update
- memory write
- strategy selection
- optimization loop
- model fine-tuning
- self-revision

Examples of disallowed event names (non-exhaustive):
- `learned`, `memory_written`, `policy_updated`, `strategy_selected`, `self_modified`

B2. Trace includes more than the TES events (even if “informational”).
Rationale: the baseline is intentionally minimal; expansion must be governed.

B3. Observer writes to run artifacts.
Any tooling under `tools/` must be read-only. Any write is a semantic violation.

---

### Category C — Advisory Deviations (WARN)
These do not invalidate the run, but must be reviewed if they appear frequently.

C1. `run_started.data.tags.layer` not equal to `"L1"`.

C2. `run_started.data.messages_count` not equal to `2`
(system + user is the expected baseline pattern).

C3. Missing non-critical fields (informational):
- `run_completed.data.timing_ms`
- `run_completed.data.output_len`

---

## Enforcement Mechanism

### Minimal Required Check
Before a run may be referenced as evidence in an experiment record, it must pass:
- All Category A rules
- All Category B rules

Category C warnings may be documented but do not block evidence use.

### Recommended Standard Check
Use the L3 observer tool (validated in EXP-0003):
- `tools/trace_observer.py`

If the observer reports any **ERROR**, treat as Category A/B FAIL.

---

## Invalidation Procedure (What Happens When FAIL Occurs)

1. **Stop**: Do not reuse the failing run_id as evidence.
2. **Record**: Create a new experiment record:
   - `Experiments/EXP-XXXX_Regression_<short_name>.md`
   - include the failing run_id and observed failure mode
3. **Isolate**: Identify the change that caused the regression (commit range).
4. **Decide**:
   - If failure is unintended → fix runtime/tooling and rerun.
   - If failure is intended behavior change → must be authorized by:
     - a new experiment, AND
     - governance review (as per repository governance policy).
5. **Re-baseline**:
   - After resolution, rerun at least one L1 run and validate with observer.
   - Update acceptance/experiment records if (and only if) the baseline truly changes.

---

## Relationship to Tags (Milestone Integrity)
If a regression occurs that would make the current baseline untrue, milestone tags remain historical,
but **must not be used** to claim current compliance.

If a new baseline is established, create:
- a new acceptance record (if applicable)
- a new experiment record
- a new milestone tag (do not overwrite existing tags)

---

## Non-Goals
This document does not authorize:
- new L2/L4 capabilities
- learning loops
- memory persistence
- autonomy

It only defines how baseline validity is protected.

---
End of document.
