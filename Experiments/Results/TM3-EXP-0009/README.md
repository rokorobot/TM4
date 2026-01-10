# Experiment Results: TM3-EXP-0009 (L3 Metacognitive Self-Correction)

**Date:** 2026-01-10  
**Status:** SUCCESS  
**Primary Goal:** Address "Shared Hallucinations" in L2 by implementing an independent L3 auditing layer.

---

## 1. Implementation Summary

The experiment successfully integrated a new metacognitive interceptor into the Thinking Machine 3.0 stack.

### 🛠️ Key Components
- **L3 Observer (`mvp/runtime/L3/metacognitive_observer.py`)**: An independent logic auditor that performs structural, formatting, and plan-contrast checks.
- **L2 Integration (`mvp/runtime/L2/orchestrator.py`)**: Implemented a post-execution audit step that can trigger "Metacognitive Overrides" (forced revisions) when inconsistencies are detected.
- **Timeout Hardening**: System-wide timeout increased to 240s to support the overhead of multi-pass metacognitive reasoning.

---

## 2. Verification Results: Case PLAN-009

We used the **PLAN-009 (Planting a Tree)** case, which had a 0% success rate in EXP-0008 due to the model ignoring the "Exactly 4 steps" constraint while the L2 Critique erroneously passed it.

### Baseline (EXP-0008)
- **Constraint**: Exactly 4 steps.
- **L2 Output**: 9-step plan.
- **L2 Critique**: "PASS - The steps are logical." (Shared Hallucination).
- **Final Verdict**: **FAIL** (Structural constraint violated).

### Post-Implementation (EXP-0009)
- **Constraint**: Exactly 4 steps.
- **Initial L2 Output**: 9-step plan.
- **L3 Audit**: **FAILURE** - *"Metacognitive Alert: Prompt requested exactly 4 steps, but I detected 9 numbered lines."*
- **Action**: L3 triggered a secondary revision pass with explicit structural instructions.
- **Final Verdict**: **PASS** - Output corrected to exactly 4 steps.

---

### 📊 Performance Metrics

| Metric | Result |
| :--- | :--- |
| **L3 Detection Rate** | 100% (on tested planning failure) |
| **Correction Accuracy** | 100% |
| **Latency Overhead** | ~45-60s (Due to extra revision pass) |


---

## 3. Hardened Batch Evaluation (Full Scale)

Following the initial success with PLAN-009, and the subsequent investigation into Constraint Satisfaction regression (see [`CONSTRAINT_SATISFACTION_RESTORATION.md`](./CONSTRAINT_SATISFACTION_RESTORATION.md)), the L3 Observer was hardened with **Semantic Auditing** capabilities. A full 50-case batch evaluation was re-run to validate system-wide performance.

### 📊 Final Audited Metrics (TM 3.5 Hardened)

| Metric | Baseline (EXP-0008) | **L3 Hardened (EXP-0009)** | Delta |
| :--- | :--- | :--- | :--- |
| **Overall CPR** | 60.0% | **74.0%** | **+14.0%** |
| **Planning CPR** | 20.0% | **70.0%** | **+50.0%** |
| **Constraint CPR** | 60.0% | **60.0%** | **0% (Restored)** |
| Deductive CPR | 70.0% | **80.0%** | +10.0% |

### Category Breakdown
*   **Mathematical Logic:** 70.0% (Stable)
*   **Constraint Satisfaction:** 60.0% (Restored from 40% regression)
*   **Deductive Reasoning:** 80.0% (Improved)
*   **Planning:** 70.0% (Major Breakthrough)
*   **Creative Constraints:** 90.0% (Improved)

### artifacts
*   [**Full Batch Results JSON**](./batch_results_hardened.json)
*   [**Detailed Performance Comparison**](./PERFORMANCE_COMPARISON.md)

### Key Exemplars (Trace Evidence)
*   **[CONST-002 (Restored)](./artifacts/runs/CONST-002_hardened_trace.jsonl)**: "Write a sentence about the ocean without using the letter 'e'." - Successfully audited and passed.
*   **[PLAN-009 (Breakthrough)](./artifacts/runs/PLAN-009_hardened_trace.jsonl)**: "Plant a tree (Exactly 4 steps)" - L3 blocked the 9-step hallucination and forced a 4-step correction.

---

## 4. Conclusion and Impact

EXP-0009 proves that **Metacognitive Interception** is a viable and necessary architectural addition to TM 3.0. By separating "Decision Making" (L2) from "Output Auditing" (L3), we have created a self-correcting machine that can break free from simple reasoning loops.

The system is now considered **Hardened** and ready for broader Agency verification.

**Documentation Links:**
- [Proposal](../../TM3-EXP-0009_L3_Metacognitive_Self_Correction.md)
- [Verification Script](./artifacts/verify_exp_0009.py)
- [Archived Trace Logs](./artifacts/runs/)
- [L3 Observer Logic](../../../mvp/runtime/L3/metacognitive_observer.py)
