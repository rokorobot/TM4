# Clock Skew and UTC Usage

Severity: WARN

## Purpose

This document defines time-handling rules in Thinking Machine 4.0 to prevent ordering and audit ambiguity.

---

## Canonical Time Standard

All timestamps MUST:
- Be recorded in UTC
- Use ISO-8601 format
- Include timezone offset

---

## Clock Skew Reality

System clocks may:
- Drift
- Jump (NTP correction)
- Differ between processes or machines

This is expected behavior.

---

## Governance Rules

Governance logic MUST NOT:
- Assume monotonic wall-clock time
- Use timestamps as the sole ordering mechanism
- Treat time regressions as fatal errors

Sequence numbers, hashes, and cycle IDs are authoritative.

---

## Audit Interpretation

Timestamps are:
- Informational
- For human interpretation
- For approximate sequencing only

They are not proofs of causality.

---

## Status

UTC usage is mandatory.

Clock skew tolerance is required for robustness.
