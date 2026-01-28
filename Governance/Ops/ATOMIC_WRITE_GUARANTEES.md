# Atomic Write Guarantees

Severity: MUST

## Purpose

This document defines the atomic write guarantees assumed by governance-critical components in Thinking Machine 4.0.

Atomic writes are required to ensure that readers never observe partial, corrupt, or inconsistent state.

---

## Scope

Atomic write guarantees apply to:

- Status files
- Genome state
- Checkpoints
- Audit artifacts
- Control metadata

---

## Canonical Write Pattern

All atomic writes MUST follow this pattern:

1. Write full content to a temporary file
2. Flush and fsync the temporary file
3. Atomically replace the destination file

At no time may readers observe:
- Partially written content
- Mixed old/new state

---

## Platform Guarantees

### POSIX (Linux/macOS)
- `rename()` is atomic
- Replacement succeeds even if destination exists
- Readers either see old file or new file

### Windows
- `os.replace()` is atomic **only if destination is not locked**
- Transient failures are expected
- Retry logic is mandatory (see `WINDOWS_FILE_LOCKING.md`)

---

## Governance Assumptions

Governance logic assumes:
- Every visible file is complete and valid
- Missing updates are preferable to corrupted updates
- Readers must tolerate stale but valid data

---

## Explicit Non-Guarantees

Atomic writes do NOT guarantee:
- Immediate visibility across processes
- Monotonic ordering of timestamps
- Real-time freshness

These are handled at higher layers.

---

## Status

Atomic write semantics are a **hard governance dependency**.

Violating this contract invalidates system correctness.
