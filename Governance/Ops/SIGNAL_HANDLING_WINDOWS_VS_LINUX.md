# Signal Handling: Windows vs Linux

Severity: WARN

## Purpose

This document describes platform differences in process signal handling that affect runtime behavior.

---

## Linux / POSIX

- Signals (SIGINT, SIGTERM) are reliable
- systemd integration is robust
- Graceful shutdown hooks are dependable

---

## Windows

- Signal semantics are limited
- CTRL+C and process termination are less deterministic
- File handles may remain open briefly after termination
- Graceful shutdown cannot be assumed

---

## Governance Implications

On Windows:
- Shutdown must be tolerant of abrupt termination
- Partial writes must be avoided via atomic patterns
- Restart safety is more important than graceful exit

---

## Design Requirements

Governance-critical state MUST:
- Be written atomically
- Be recoverable after abrupt exit
- Not depend on shutdown hooks for correctness

---

## Status

Signal handling differences are operational constraints.

Governance design must assume worst-case termination behavior.
