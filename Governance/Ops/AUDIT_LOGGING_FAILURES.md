# Audit Logging Failures

Severity: MUST

## Purpose

This document defines how audit logging failures are handled in Thinking Machine 4.0.

Audit logging is critical for traceability but must never block governance execution.

---

## Principle

> Governance must continue even if audit logging fails.

Audit logs are observational, not causal.

---

## Failure Modes

Audit logging may fail due to:
- Filesystem permission errors
- Disk full conditions
- Transient IO errors
- OS-level locking

---

## Required Behavior

When audit logging fails:
- The failure MUST be recorded in runtime warnings
- Execution MUST continue
- Governance decisions MUST NOT be rolled back or blocked

---

## Explicit Non-Behavior

The system MUST NOT:
- Raise fatal exceptions on audit write failure
- Halt autonomy loops due to logging issues
- Block control actions due to audit failures

---

## Governance Rationale

Blocking execution on logging failure would:
- Convert observability issues into safety issues
- Allow external conditions to halt autonomy
- Create denial-of-service vectors

---

## Status

Audit logging is **best-effort but mandatory-to-attempt**.

Failure is reportable, not fatal.
