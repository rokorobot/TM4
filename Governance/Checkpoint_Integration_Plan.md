# Implementation Plan - Integrate CheckpointRunner into Autonomy Loop

This plan details how to replace the mock components in `Governance/checkpoint_runner.py` with real logic from `mvp/scripts/run_autonomy_loop.py` and orchestrate the loop via the runner.

## User Review Required

> [!IMPORTANT]
> This integration changes the entry point for the autonomy loop. Instead of running `run_autonomy_loop.py` directly as a script, we will refactor it to use `CheckpointRunner` as the driver.
>
> **Current Flow**: `run_autonomy_loop.py` -> `run_evolution_cycle()` (Linear script)
> **New Flow**: `run_autonomy_loop.py` -> `CheckpointRunner.run_loop()` -> `L2Adapter.propose_action()` -> `run_evolution_cycle()` logic

## Proposed Changes

### Governance

#### [MODIFY] [checkpoint_runner.py](file:///c:/Projects/Thinking%20Machine%204.0/ThinkingMachine-4.0-main/Governance/checkpoint_runner.py)

- **Dependency Injection**: Update `__init__` to accept `l2_agent` and `l3_regulator` instances.
- **Interface Definition**: Define abstract base classes (or protocols) for `L2Agent` and `L3Regulator` to ensure type safety.
- **Remove Mocks**: Move `MockL2Agent` and `MockL3Regulator` to `tests/mocks.py` (or keep them as default if None provided, for backward compatibility).

### MVP Scripts

#### [MODIFY] [run_autonomy_loop.py](file:///c:/Projects/Thinking%20Machine%204.0/ThinkingMachine-4.0-main/mvp/scripts/run_autonomy_loop.py)

- **Create Adapters**:
    - `EvolutionCycleL2Adapter`: Wraps the "Ideation" and "Proposal" phases.
        - `propose_action`: Runs Ideation + Proposal. Returns an `ActionCommit` with `proposed_effects`.
        - **Constraint**: Must be **pure** with respect to shared state (no mutation, no file writes).
    - `TournamentL3Adapter`: Wraps the "Tournament" phase.
        - `run_checkpoint`: Runs the Tournament on the *current* shared state (which has the mutation applied).
        - Returns a `CheckpointReport`.
        - **Constraint**: Tournament result is evidence. L3 maps this to `CONTINUE` (if winner=MUTANT) or `ROLLBACK` (if winner=BASELINE).
        - **Constraint**: No `ADOPT` decision. Use `CONTINUE`.
- **Update Main**:
    - Instantiate `EvolutionCycleL2Adapter` and `TournamentL3Adapter`.
    - Instantiate `CheckpointRunner` with these adapters.
    - Call `runner.run_loop()`.

## Verification Plan

### Automated Tests
- Update `Governance/test_checkpoint_runner.py` to use the new dependency injection (passing mocks explicitly).

### Manual Verification
- Run `python mvp/scripts/run_autonomy_loop.py` and verify:
    - It still runs the evolution cycle (Ideation -> Proposal -> Tournament).
    - It now produces `ActionCommit` logs and `CheckpointReport`s (visible in stdout or saved to file).
    - Governance logic (hashing, state tracking) is active.
