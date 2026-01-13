# TM3 Trace Schema Versioning
Version: 1.0

## Purpose

This document defines the versioning rules for TM3 execution trace artifacts.
Its goal is to ensure that traces remain interpretable, auditable, and
compatible across system evolution, without silent breakage.

Trace schema versioning is a **normative contract** between:
- runtime execution (L1)
- observer tooling (L3)
- governance and review (L4)

---

## Definition

### Trace Schema Version

`trace_schema_version` is an integer embedded in:
- every event in `trace.jsonl`
- `result.json`

It defines the structural contract required to parse and validate TM3 run
artifacts.

---

## Current Baseline

- **trace_schema_version = 1**

All new runs MUST emit `trace_schema_version = 1` consistently across:
- all trace events
- result artifacts

Runs created prior to the introduction of schema versioning MAY omit this field.

---

## Compatibility Rules

### Backward Compatibility (Legacy Runs)

- Traces without `trace_schema_version` are considered **legacy artifacts**
- Observer tooling MUST emit a warning
- Legacy traces MAY still be accepted as evidence

### Forward Compatibility

- If `trace_schema_version` is present and unsupported, the trace MUST be rejected
- Fail-closed behavior is required to prevent silent misinterpretation

### Consistency Requirement

- If any trace event contains `trace_schema_version`, all events MUST contain it
- All events in a trace MUST share the same version value

---

## Allowed Changes

### Patch-Level Changes (No Version Bump)

Allowed without changing `trace_schema_version`:
- adding optional fields to events
- adding observer warnings
- adding non-semantic metadata

### Minor Changes (Version Bump Recommended)

Require governance review and new experiments:
- adding new event types
- changing required fields
- changing field meanings

### Major Changes (Version Bump Required)

Require governance approval and new milestone tags:
- changing event ordering semantics
- redefining baseline invariants
- altering trace interpretation rules

---

## Enforcement

- Observer tooling MUST validate `trace_schema_version`
- Missing version → WARN (legacy)
- Unsupported or inconsistent version → ERROR
- Errors invalidate the run as acceptable evidence

---

## Governance Relationship

Trace schema evolution is governed.
Any change that affects interpretability, invariants, or evidence validity
must be registered as a new experiment and reviewed under governance policy.

---

End of document.
