# Control Endpoint Idempotency

Severity: MUST

## Purpose

This document defines idempotency requirements for all operator control endpoints in Thinking Machine 4.0.

Control actions affect autonomy safety and must be safe under repetition, retries, and UI errors.

---

## Controlled Actions

Control endpoints include:
- PAUSE
- RESUME
- HALT

These actions may be issued:
- Manually
- Via dashboard
- Via scripts
- Via automated operators

---

## Idempotency Requirement

All control actions MUST be idempotent.

This means:
- Repeating the same command MUST NOT change system state beyond the first application
- Replayed requests MUST be safely ignored

---

## Nonce-Based Design

Each control request includes:
- A unique nonce
- An action type
- An operator identity

The system records:
- Last applied nonce
- Timestamp of application

Requests with already-seen nonces are ignored.

---

## UI Safety Guarantees

Dashboards MUST:
- Disable buttons while requests are in flight
- Never assume success without confirmation
- Treat retries as normal behavior

---

## Governance Risk

Without idempotency:
- Double-clicks could cause unintended transitions
- Network retries could corrupt control history
- Operators could lose trust in system state

---

## Status

Control idempotency is a **safety-critical invariant**.

Any regression is considered a governance failure.
