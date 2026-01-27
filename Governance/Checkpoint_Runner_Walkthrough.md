# Walkthrough - Governance Checkpoint Runner

I have implemented the `CheckpointRunner` as a standalone Python script that orchestrates the governance loop described in `Governance/Checkpoint_Runner_Pseudocode.md`.

## Summary

This implementation provides a deterministic, transaction-safe governance loop that enforces state integrity via hash chains. It is designed to be replayable and audit-ready.

## Changes

### Governance

#### [MODIFY] [checkpoint_runner.py](Governance/checkpoint_runner.py)

Refactored to enforce **State Hash Chain Integrity**:
- **State Hashing**: Uses SHA256 to hash the `shared_state` JSON.
- **Transactionality**: `_apply_commit` strictly verifies `pre_state_hash` matches current state and `post_state_hash` matches new state.
- **Rollback**: Implemented `_rollback(n)` to restore state from a history log.
- **Drift**: Updated drift calculation to be driven by conflict rate.

#### [NEW] [tests/test_invariant_hash_chain.py](Governance/tests/test_invariant_hash_chain.py)

Implements **Invariant Test #1**:
1.  Establishes a valid history.
2.  Injects a malformed commit (bad hash).
3.  Asserts that the runner detects the conflict.
4.  Asserts that the L3 regulator triggers a `ROLLBACK`.
5.  Asserts that the state is restored to the last valid hash.

#### [NEW] [test_checkpoint_runner.py](Governance/test_checkpoint_runner.py)

A unit test script that verifies:
- The run loop executes without errors.
- `ActionCommit` and `CheckpointReport` objects are generated with the correct structure.
- Triggers fire correctly when conditions are met.

## Invariant Mapping

| Invariant | Test File | Expected Decision | Trigger |
| :--- | :--- | :--- | :--- |
| **TM4-GOV-001 State Hash Chain Integrity** | `Governance/tests/test_invariant_hash_chain.py` | `ROLLBACK` | `conflict` |

## Verification Results

### Automated Tests

#### Invariant Test #1 (State Hash Chain)
Ran `python Governance/tests/test_invariant_hash_chain.py`:
```text
...
Invariant Test Passed!
```

#### Regression Test
Ran `python Governance/test_checkpoint_runner.py`:
```text
...
Ran 2 tests in 0.001s

OK
```

### Manual Verification
The runner outputs a detailed log. Below is a snippet showing the **rollback event** during the invariant test:

```text
Injecting malformed commit...
Conflict detected: Pre-state hash mismatch. Expected CORRUPTED_HASH_VALUE, got 740e11d5...
>>> CHECKPOINT TRIGGERED <<<
Checkpoint Decision: ROLLBACK
Hash after rollback: e521fdea...
```

**Schema Validation**: Validated against `Schemas/ActionCommit.json` (schema_version 1.0) and `Schemas/CheckpointReport.json` (schema_version 1.0).

## Repro Commands

Runner behavior is **deterministic** under the mock L2/L3 (no random seed required for the invariant test).

To run the invariant test:
```bash
python Governance/tests/test_invariant_hash_chain.py
```

To run the regression tests:
```bash
python Governance/test_checkpoint_runner.py
```

## Known Limits (v0)

- **Drift Score**: Currently driven mainly by conflict rate; other signals (uncertainty, novelty) are placeholders.
- **Goal Integrity**: Not enforced yet; `goal_drift` trigger is present but not wired to real metrics.
- **Approval Gates**: Logic is mocked (`_obtain_approval` returns `True`).
- **L2/L3 Mocks**: The agent and regulator are hardcoded mocks for orchestration testing.
