# TM3-EXP-0009: L3 Metacognitive Self-Correction

**Status:** Proposed  
**Experiment ID:** TM3-EXP-0009  
**Author:** Architect (Antigravity)  
**Date:** 2026-01-10  

---

## 1. Experiment Identification

**Title:** L3 Metacognitive Self-Correction (Addressing Shared Hallucinations)  
**Proposing Author(s):** Architect (Antigravity)  
**Date:** 2026-01-10  

---

## 2. Owning Scope

**Primary Owning Layer(s):** L3 (Observation/Metacognition)  
**Secondary Affected Layer(s):** L2 (Reasoning)  

---

## 3. Hypothesis

**Hypothesis Statement:**  
Introducing a secondary L3 Metacognitive Observer that cross-references L2 traces against independent logic checks (e.g., re-verifying plan steps without seeing tool results) will reduce the incidence of "Shared Hallucinations" where the L2 Critique erroneously agrees with an incorrect outcome.

**Expected Outcome if Supported:**  
1. Significant reduction in false-positive critiques in Math and Planning categories.  
2. Increase in overall CPR (Constraint Pass Rate) for the LOGICAL-REASONING suite.  
3. Emergence of higher-order error detection that L2's single-loop cannot achieve.

**Expected Outcome if Rejected:**  
1. No significant change in CPR.  
2. Increased latency without corresponding accuracy gains.  
3. L3 might introduce its own "hallucinations" (Metacognitive noise).

---

## 4. Motivation and Rationale

**Problem Being Addressed:**  
In **EXP-0008**, the system achieved only a 60% CPR. The primary failure mode was **"Shared Hallucination"**—a state where the L2 Architect generates a wrong answer and the L2 Critique (using the same or similar reasoning) confirms it as correct. This was most evident in Planning (20% CPR) and Math (70% CPR).

**Why Existing Approaches Are Insufficient:**  
The current L2 loop is a "closed circuit" relative to the prompt context. If the model's internal state is biased toward a specific error (e.g., the bat-and-ball problem), both roles in the loop are likely to fall into the same trap.

**Relation to Known Failure Modes:**  
Specifically addresses the **L2 Semantic Saturation** failure mode discovered in EXP-0008, where the loop terminates prematurely with a "Confident Failure."

---

## 5. Baseline Definition

**Baseline System Configuration:**  
TM 3.0 (Post-EXP-0008) running `SUITE-0001-LOGICAL-REASONING` using the `OllamaAdapter` (qwen2.5:latest).

**Baseline Assumptions:**  
Baseline CPR is 60.0% with strong performance in creativity (80%) but catastrophic failure in planning (20%).

---

## 6. Proposed Change

**Description of Change:**  
Implement the **L3 Metacognitive Observer**. 
1. **Trace Interception:** After L2 completes its max revisions or reaches a "Success" state, the L3 layer intercepts the full trace.
2. **Independent Verification:** L3 runs a secondary, isolated reasoning pass that specifically looks for conflicts between the *Plan* and the *Tool Results*. It does not re-run the task but audits the reasoning chain.
3. **Metacognitive Override:** If L3 detects a logical inconsistency (e.g., "The plan asked for 4 steps, but I count 5 in the output"), it issues an **L3_OVERRIDE** event, forcing L2 back into one final revision cycle with the L3 finding added as "System Insight."

**Change Type:**  
- Reasoning strategy adjustment (L3 Integration)
- Critique logic refinement (Metacognitive audit)

**Expected Impact:**  
- Improvement of CPR in "Exact Constraint" tasks (Planning/Math).
- Higher auditability of *why* the machine missed a detail.

---

## 7. Evaluation Plan

**Evaluation Suite(s) to be Used:**  
`SUITE-0001-LOGICAL-REASONING` (Version 1.0) - Re-running the same 50 cases to measure improvement over the baseline.

**Primary Metrics:**  
- **Constraint Pass Rate (CPR):** Target >75% (15% improvement).
- **L3 Detection Accuracy:** Percentage of forced revisions that led to a PASS.

**Secondary Metrics:**  
- **Latency Overhead:** Measured in seconds (Target <15% increase).
- **L3 False Negative Rate:** Successful runs incorrectly flagged by L3.

**Success Criteria:**  
- CPR increases from 60% to over 75%.
- Reduction of "incorrectly confirmed" failures in Planning by at least 50%.

**Failure Criteria:**  
- Latency increase >30% without accuracy gain.
- L3 creates an infinite loop or "Critique deadlock."

---

## 8. Risk Assessment

**Risk Classification:** Medium  

**Potential Failure Modes:**  
- L3 might be as hallucinatory as L2 (Shared delusion at a higher level).
- "Over-correction": L3 might force revisions on valid outputs.

**Safety Considerations:**  
L3 overrides must be logged clearly to avoid obfuscating L2's original logic.

**Rollback Strategy:**  
L3 Metacognition is a modular interceptor; it can be disabled by a single toggle in the `RunSpec`.

---

## 9. Governance Requirements

**Governance Level Required:** L4 Approval Required  

**Approval Authority:** Architect (Antigravity)  

---

## 10. Execution Plan

**Proposed Start Date:** 2026-01-11  
**Proposed End Date:** 2026-01-13  

---

## 11. Expected Artifacts

- Updated L2/L3 Runtime (Metacognitive Observer)
- EXP-0009 Results Matrix
- Trace fragments showing "Metacognitive Correction" in action.

---

## 12. Sign-off

**Proposer Signature:** Architect (Antigravity)  
**Approval Date:** 2026-01-10  

---
