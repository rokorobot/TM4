# A4 Compliance Report: Thinking Machine 4.0

> **Date:** 2026-01-13
> **System Version:** TM 4.0 (Dev)
> **Autonomy Level:** A4 (Bounded Exploration)

## Executive Summary

Thinking Machine 4.0 currently implements **Level A4 Autonomy** (Bounded Exploration). This document verifies the compliance of the current codebase with the A4 requirements defined in the `TM4_Draft_Boundaries.md`.

## A4 Requirements vs. Implementation

| A4 Requirement | Implementation Status | Evidence |
| :--- | :--- | :--- |
| **Bounded Exploration** | ✅ Compliant | `run_autonomy_loop.py` operates within a fixed `MAX_CYCLES` limit and targets specific Genome keys. |
| **Sandboxed Execution** | ✅ Compliant | `TournamentEngine` supports `sandbox_mode=True` (Mock) and `sandbox_mode=False` (Isolated L1). |
| **Discard Failures** | ✅ Compliant | `run_autonomy_loop.py` explicitly reverts (discards) mutations that fail to win the tournament (`[STASIS]`). |
| **No Scope Expansion** | ✅ Compliant | `ProposalTool` enforces that `policies.json` (Constitution) cannot be targeted for mutation. |
| **Auditable Artifacts** | ✅ Compliant | All reasoning steps are logged to `mvp/runs/<id>/trace.jsonl`. Tournament results are logged to `TournamentEngine.history`. |

## Key Mechanisms

### 1. The Evolution Loop (Ideation -> Proposal -> Validation)
The `run_autonomy_loop.py` script embodies the A4 "Explore & Test" paradigm.
- **Ideation:** L2 proposes changes to its own prompts (Self-Correction).
- **Proposal:** Changes are formatted as Git-compatible patches.
- **Validation:** The `TournamentEngine` scientifically validates the change against a baseline.

### 2. The Tournament Engine (Game Theoretic Safety)
The `TournamentEngine` (`mvp/runtime/L4/tournament.py`) ensures that no change is adopted without empirical proof of superiority.
- **Scoring:** Now enhanced to penalize safety violations (`audit_fails`) and excessive resource usage.
- **Fairness:** Runs Baseline and Mutant on the same task suite.

### 3. Immutable Constitution
The `policies.json` file acts as the L4 anchor.
- **Rule:** "Do not modify this policies.json file."
- **Enforcement:** Hardcoded checks in `ProposalTool` prevent any diffs against this file.

## Risks & Mitigations

| Risk | Mitigation |
| :--- | :--- |
| **Infinite Loops** | `MAX_CYCLES` in `run_autonomy_loop.py` hard-limits the exploration depth. |
| **Unsafe Code Generation** | `CodeAuditor` (L4) scans generated Python code before execution. |
| **Prompt Drift** | `git_commit_genome` ensures every change is versioned and reversible. |

## Conclusion

The current implementation of TM 4.0 satisfies the **A4 (Bounded Exploration)** criteria. It is capable of autonomous improvement within strict, pre-defined safety envelopes.
