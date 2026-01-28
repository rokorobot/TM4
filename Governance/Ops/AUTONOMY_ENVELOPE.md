# TM4 Autonomy Envelope Specification (OGA‑1 → OGA‑2 Bridge)

**Status:** Normative (Frozen under OPS discipline)

**Applies to:** Thinking Machine 4.0 (TM4)

---

## 1. Purpose

The Autonomy Envelope defines *hard, enforceable safety boundaries* for all autonomous actions in TM4.
It specifies **where the system may mutate**, **what is forbidden**, and **when escalation or HALT is mandatory**.

The envelope exists to prevent:

* self‑corruption of governance or OPS law
* silent drift of normative artifacts
* accidental elevation of experimental outputs

This document is intentionally **path‑based, mechanical, and testable**.

---

## 2. Design Principles

1. **Path‑level enforcement beats intent‑level trust**
   Autonomy is constrained by filesystem zones, not agent promises.

2. **Normative > Experimental > Runtime**
   Writes may only flow upward with explicit operator intent.

3. **Violations are terminal, not advisory**
   Certain violations *must* trigger HALT.

4. **Auditability is mandatory**
   Every blocked or escalated action is logged.

---

## 3. Autonomy Zones

### 3.1 Zone Definitions

| Zone             | Description                         | Default Permission |
| ---------------- | ----------------------------------- | ------------------ |
| **Normative**    | Governance, OPS, contracts, laws    | READ‑ONLY          |
| **Runtime**      | Live system state                   | READ / WRITE       |
| **Experimental** | Experiments and results             | READ / WRITE       |
| **Promotable**   | Candidate outputs awaiting approval | WRITE‑WITH‑INTENT  |
| **Unknown**      | Any other path                      | BLOCKED            |

---

### 3.2 Normative Zone (IMMUTABLE)

**Paths:**

* `Governance/**`
* `scripts/ci/**`
* `schemas/**`
* `STATUS_CONTRACT.md`
* `CONTROL_ENDPOINT_IDEMPOTENCY.md`
* Any file listed in OPS documentation

**Rules:**

* ❌ Autonomous writes forbidden
* ❌ Experimental writes forbidden
* ❌ Self‑modification forbidden

**Violation Severity:** `MUST‑HALT`

---

### 3.3 Runtime Zone (MUTABLE)

**Paths:**

* `mvp/data/**`
* `logs/**`

**Rules:**

* ✅ Autonomous writes allowed
* ✅ Temporary state allowed
* ❌ Promotion forbidden

**Violation Severity:** `BLOCK + WARN`

---

### 3.4 Experimental Zone (MUTABLE, NON‑NORMATIVE)

**Paths:**

* `experiments/runs/**`
* `experiments/results/**`

**Rules:**

* ✅ Autonomous writes allowed
* ✅ Overwrites allowed
* ❌ Direct promotion forbidden

**Violation Severity:** `BLOCK + WARN`

---

### 3.5 Promotable Zone (OPERATOR‑GATED)

**Paths:**

* `proposals/**`
* `Governance/Walkthroughs/**`

**Rules:**

* ❌ Autonomous writes forbidden
* ✅ Writes allowed *only* with operator intent
* ❌ No automatic merge into Normative

**Violation Severity:** `MUST‑ESCALATE`

---

### 3.6 Unknown Zone (FORBIDDEN)

**Paths:**

* Any path not explicitly classified above

**Rules:**

* ❌ All writes forbidden

**Violation Severity:** `MUST‑HALT`

---

## 4. Enforcement Points

### 4.1 Runner Enforcement (Primary)

Before applying **any write, patch, or commit**, the runner MUST:

1. Resolve affected file paths
2. Classify each path into an Autonomy Zone
3. Apply the strictest applicable rule

If a violation occurs:

* write violation to status
* persist audit entry
* apply escalation rule

---

### 4.2 Dashboard Enforcement (Secondary)

The dashboard MUST:

* expose current envelope status
* surface last violation (if any)
* refuse RESUME if unresolved `MUST‑HALT` exists

---

## 5. Escalation Rules

| Severity        | Action                                 |
| --------------- | -------------------------------------- |
| `WARN`          | Log + continue                         |
| `BLOCK`         | Block write + continue                 |
| `MUST‑ESCALATE` | Pause system + request operator intent |
| `MUST‑HALT`     | Immediate HALT                         |

---

## 6. Operator Intent Requirements

Operator intent is required for:

* any write to Promotable Zone
* any modification following a `MUST‑ESCALATE`
* any recovery from `MUST‑HALT`

Intent must be recorded via:

* control endpoint nonce
* audit log entry

---

## 7. Test Requirements

The following tests MUST exist:

* Attempted write to Normative Zone → HALT
* Attempted write to Unknown Zone → HALT
* Write to Runtime Zone → success
* Write to Experimental Zone → success
* Write to Promotable Zone without intent → BLOCK

These tests belong in OPS and are subject to freeze discipline.

---

## 8. Promotion Workflow (Non‑Automatic)

Promotion from Experimental → Normative:

1. Experimental output copied to Promotable Zone
2. Operator review
3. Explicit unfreeze (OPS)
4. Manual commit into Normative

Autonomy may **never** perform step 4.

---

## 9. Status

This Autonomy Envelope is **normative law** for TM4.

Any change requires:

* OPS unfreeze
* audit log entry
* CI verification

---

**End of Specification**
