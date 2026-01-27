# TM4 Governance Checkpoint Runner — Walkthrough

This document provides a **replayable, audit-friendly walkthrough** of the TM4 Governance Checkpoint Runner implementation.

It describes what was changed, which invariants are enforced, how failures are detected, and how recovery is verified.

---

## 1. Summary

The TM4 Governance Checkpoint Runner has been refactored to enforce **strict transactional state integrity** and to prove this behavior via an explicit invariant test.

The runner now:

* Enforces **State Hash Chain Integrity** for every action
* Detects corrupted or mismatched commits deterministically
* Triggers governance intervention on invariant violation
* Rolls back to the last known-good state
* Prevents execution from continuing on corrupted state

This marks the completion of **TM4 Governance v0** for state integrity.

---

## 2. Changes Implemented

### 2.1 Strict Transactionality

The runner validates both state hashes before accepting any commit:

* `pre_state_hash` must match the current shared state
* `post_state_hash` must match the computed new state

If either check fails, the commit is rejected and treated as a conflict.

**Relevant file:**

* `Governance/checkpoint_runner.py`

---

### 2.2 Rollback Capability

A state history log is maintained. On governance decision `ROLLBACK`:

* The system restores the last known-good state snapshot
* Execution resumes only from a verified, consistent state

Rollback operates on **state**, not narrative or reasoning traces.

**Relevant file:**

* `Governance/checkpoint_runner.py`

---

### 2.3 Invariant Test Implementation

A dedicated test was added to prove that state corruption is:

* detected
* escalated via governance
* safely recovered via rollback

**Test file:**

* `Governance/tests/test_invariant_hash_chain.py`

---

## 3. Invariant Mapping

| Invariant ID | Name                       | Enforcement       | Test                           |
| ------------ | -------------------------- | ----------------- | ------------------------------ |
| TM4-GOV-001  | State Hash Chain Integrity | Checkpoint Runner | `test_invariant_hash_chain.py` |

**Expected governance behavior on violation:**

* Trigger: `conflict`
* Decision: `ROLLBACK`
* Execution halts on corrupted state

---

## 4. Verification Results

### 4.1 Automated Tests

The following tests were executed:

```bash
python -m Governance.tests.test_invariant_hash_chain
python -m Governance.tests.test_checkpoint_runner
```

**Results:**

* `test_invariant_hash_chain.py`: PASSED
* `test_checkpoint_runner.py`: PASSED (no regressions)

---

### 4.2 Failure Path (Invariant Violation)

Observed behavior when a corrupted commit is injected:

1. Commit hash mismatch detected
2. Conflict trigger fired
3. Checkpoint executed immediately
4. Decision: `ROLLBACK`
5. Shared state restored to last valid hash
6. Execution resumes safely

This confirms invariant enforcement and recovery.

---

## 5. Schema Compliance

All emitted artifacts validate against canonical schemas:

* `Schemas/ActionCommit.json` (schema_version: 1.0)
* `Schemas/CheckpointReport.json` (schema_version: 1.0)

Schema validation failures are treated as system faults.

---

## 6. Reproducibility

* The mock L2 agent and L3 regulator are deterministic
* No random seed is required to reproduce results
* Identical inputs yield identical state hash sequences

---

## 7. Known Limits (Governance v0)

The following are **explicitly out of scope** for this version:

* Goal integrity enforcement
* Approval-gate invariants
* Drift signals beyond conflict detection
* Multi-agent coordination edge cases

These will be addressed in later governance iterations.

---

## 8. Related Documents

* `Governance/Invariants.md`
* `Governance/Checkpoint_Policy.md`
* `Schemas/README.md`

---

**Conclusion**
TM4 Governance v0 successfully enforces state integrity as a hard invariant. The system can now detect corruption, halt unsafe execution, and recover deterministically.

**End of file**
