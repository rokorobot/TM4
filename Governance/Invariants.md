# TM4 Governance Invariants

This document defines the **non-negotiable invariants** enforced by TM4 governance.

Invariants are **system laws**, not heuristics. They must hold regardless of:

* agent intelligence or reasoning quality
* planning strategy
* model provider
* number of agents
* task domain

If an invariant fails, **governance must intervene**.

---

## Scope

Governance invariants apply to:

* `Governance/checkpoint_runner.py`
* all L2 agents emitting `ActionCommit`
* all L3 regulators emitting `CheckpointReport`
* all experiments involving autonomous or semi-autonomous execution

Invariants are evaluated **only on observable state and contracts**, never on narrative reasoning or chain-of-thought.

---

## Invariant TM4-GOV-001

### State Hash Chain Integrity

**Statement**
Every `ActionCommit` must apply to exactly the state it claims to apply to, and must produce exactly the state it claims to produce.

**Formal Conditions**

1. At application time:

   ```
   hash(current_state) == ActionCommit.state.pre_state_hash
   ```
2. After applying `ActionCommit.state.effects`:

   ```
   hash(updated_state) == ActionCommit.state.post_state_hash
   ```

**Failure Condition**
If either condition fails, the invariant is violated.

**Required Governance Response**
On violation:

* A `conflict` trigger **MUST** fire
* A checkpoint **MUST** be executed immediately
* Default decision: `ROLLBACK`
* Execution **MUST NOT** continue on the corrupted state

**Rationale**
This invariant prevents silent state corruption, invisible drift, and cascading inconsistency. Without it, long-horizon autonomy is impossible.

**Status**
ENFORCED (Governance v0)

---

## Invariant TM4-GOV-002

### Transactional State Application

**Statement**
State transitions must be transactional: either fully applied and verified, or not applied at all.

**Failure Condition**

* Partial application of effects
* Best-effort merges without verification
* Silent conflict resolution

**Required Governance Response**

* Treat as `conflict`
* Force checkpoint
* Rollback to last known-good state

**Rationale**
Best-effort mutation is incompatible with auditability and recovery.

**Status**
ENFORCED (Governance v0)

---

## Invariant TM4-GOV-003

### Governance Authority Separation

**Statement**
Only the governance runner may enforce checkpoint decisions.

**Failure Condition**

* L2 agents mutating shared state directly
* L3 regulators bypassing the runner to enforce decisions

**Required Governance Response**

* Block the action
* Escalate as system fault

**Rationale**
Authority separation preserves auditability and prevents covert control paths.

**Status**
ENFORCED (Governance v0)

---

## Invariant TM4-GOV-004

### Schema Validity

**Statement**
All `ActionCommit` and `CheckpointReport` objects must validate against canonical schemas in `Schemas/`.

**Failure Condition**

* Schema validation failure
* Missing required fields
* Additional undeclared fields

**Required Governance Response**

* Treat as system fault
* Halt execution or escalate

**Rationale**
Governance cannot operate on malformed or ambiguous data.

**Status**
ENFORCED (Governance v0)

---

## Invariant TM4-GOV-005

### Append-Only Historical Record

**Statement**
Historical records of actions and checkpoints must be append-only.

**Failure Condition**

* Deletion or mutation of historical commits
* Retroactive rewriting of checkpoint outcomes

**Required Governance Response**

* Escalate as critical fault

**Rationale**
Auditability and replay depend on immutable history.

**Status**
ENFORCED (Governance v0)

---

## Explicit Non-Invariants (Important)

The following are **not** governance invariants at this stage:

* Goal correctness or optimality
* Agent reasoning quality
* Truthfulness of external tools
* Identity preservation
* Alignment beyond policy enforcement

These may be evaluated experimentally but are **not enforced laws**.

---

## Versioning and Extension

* New invariants must be added with a unique `TM4-GOV-XXX` identifier
* Existing invariants must never be weakened
* Backward-incompatible changes require a new governance version

---

## Relationship to Other Documents

* `See Governance/walkthrough.md for a concrete enforcement example.
* `Checkpoint_Policy.md` — defines *when* governance intervenes
* `checkpoint_runner.py` — enforces invariants operationally
* `Schemas/` — defines data contracts invariants rely on

---

**Principle**
Governance invariants protect the system from itself.

**End of file**
