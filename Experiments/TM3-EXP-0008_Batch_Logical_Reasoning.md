# TM3-EXP-0008 — Batch Logical Reasoning (TM 3.5 Hardening Phase)

> **Status:** Proposed  
> **Owning Layer:** L2 — Reasoning & Metacognition  
> **Risk Classification:** Low  
> **Governance Requirement:** None (Standard Validation)

This experiment is conducted under:
- TM3_Experiments_Framework.md
- Experiment_Registry.md
- TM3_Summary_and_TM4_Roadmap.md (Section 2: The Hardening Phase)

---

## 1. Experiment Identification

**Proposed Experiment ID:** TM3-EXP-0008  
**Title:** Batch Logical Reasoning — Statistical Hardening Baseline  
**Proposing Author(s):** Architect (Antigravity)  
**Date:** 2026-01-10  

---

## 2. Owning Scope

**Primary Owning Layer(s):** L2 (Reasoning & Metacognition)  
**Secondary Affected Layer(s):** L1 (Execution), L3 (Observation)

---

## 3. Hypothesis

> **H₁:** The L2 Plan-Act-Critique-Revise loop demonstrates consistent reasoning performance across diverse logical problem types when measured at scale (N=50 test cases).

**Expected Outcome if Supported:**  
- Constraint satisfaction rate ≥ 80% across all problem categories
- Critic effectiveness (false positive rate) ≤ 10%
- L3 traces show stable failure patterns (not random noise)
- Performance is reproducible across multiple runs

**Expected Outcome if Rejected:**  
- Constraint satisfaction rate < 80% indicates L2 reasoning instability
- High false positive rate suggests Critic is too strict or poorly calibrated
- Chaotic failure patterns indicate architectural issues requiring redesign

---

## 4. Motivation and Rationale

**Problem Being Addressed:**  
TM 3.0 has successfully demonstrated the 4-layer architecture in controlled experiments (EXP-0001 through EXP-0007). However, these experiments were limited in scope (1-5 test cases each). Before advancing to TM 4.0, we must establish a **statistical baseline** that proves the architecture is robust under high-throughput, diverse workloads.

**Why Existing Approaches Are Insufficient:**  
- EXP-0004 (L2 Reasoning Prototype) validated the architecture but used only 2-3 test cases
- EXP-0007 (First Contact) proved real LLM integration but focused on a single constraint type ("e-free" text)
- No experiment has systematically evaluated L2 performance across multiple reasoning categories (logic, math, planning, creativity)

**Relation to Known Failure Modes:**  
- EXP-0005 identified the "FAIL_LETTER_E" pattern as a recurring issue
- This experiment will determine if similar patterns emerge in other constraint domains
- Results will inform L3 hypothesis generation for TM 4.0 improvements

---

## 5. Baseline Definition

**Baseline System Configuration:**  
- **Runtime Version:** TM 3.0 (post-EXP-0007)
- **L1 Adapter:** `ollama` (qwen2.5:latest) as primary, `echo` as fallback
- **L2 Orchestrator:** `max_revisions=3` (standard configuration)
- **L3 Observation:** Enabled (trace collection to `mvp/runs/`)
- **L4 Governance:** Active (constitution.json v1.0)

**Baseline Assumptions:**  
- All test cases are solvable by the selected LLM under ideal conditions
- Constraints are unambiguous and programmatically verifiable
- Test cases are independent (no cross-contamination)

The baseline must be reproducible.

---

## 6. Proposed Change

**Description of Change:**  
This is a **validation experiment** — no architectural changes are proposed. Instead, we are creating a comprehensive test suite and batch execution harness.

**Change Type:**  
- Evaluation change (new test suite)
- Infrastructure addition (batch runner script)

**Expected Impact:**  
- Establishes empirical performance baseline for TM 3.0
- Identifies failure patterns for L3 analysis
- Provides regression test suite for future experiments

---

## 7. Evaluation Plan

**Evaluation Suite(s) to be Used:**  
- **NEW:** `SUITE-0001-LOGICAL-REASONING` (to be created)
  - 50 test cases across 5 categories (10 cases each):
    1. **Mathematical Logic:** Solve equations, verify proofs
    2. **Constraint Satisfaction:** Generate text under specific rules
    3. **Deductive Reasoning:** Syllogisms, logical puzzles
    4. **Planning:** Multi-step task decomposition
    5. **Creative Constraints:** Poetry/prose with structural requirements

**Primary Metrics:**  
1. **Constraint Pass Rate (CPR):** % of test cases where final output satisfies all constraints
2. **Critic Accuracy:** True positive rate (catches real violations) vs. false positive rate (rejects valid outputs)
3. **Revision Efficiency:** Average number of revisions required per successful case
4. **Latency:** Mean time per test case (L2 overhead profiling)

**Secondary Metrics:**  
1. **Failure Pattern Diversity:** Number of unique failure signatures detected by L3
2. **Cross-Category Consistency:** Variance in CPR across the 5 categories
3. **LLM Stability:** Reproducibility when re-running identical test cases

**Success Criteria:**  
- CPR ≥ 80% overall
- Critic false positive rate ≤ 10%
- Mean revisions per case ≤ 2.5
- L3 identifies at least 3 distinct failure patterns

**Failure Criteria:**  
- CPR < 60% (indicates fundamental L2 instability)
- Critic false positive rate > 25% (Critic is broken)
- Mean latency > 60 seconds per case (performance unacceptable)

---

## 8. Risk Assessment

**Risk Classification:** Low

**Potential Failure Modes:**  
1. **LLM Backend Unavailable:** Ollama service crashes or rate-limits
   - Mitigation: Automatic fallback to `echo` adapter (will fail constraints but preserve traces)
2. **Test Suite Ambiguity:** Poorly defined constraints lead to false failures
   - Mitigation: Manual review of first 10 cases before full batch run
3. **Disk Space Exhaustion:** 50 runs × trace files could exceed storage
   - Mitigation: Compress old traces, monitor disk usage

**Safety Considerations:**  
- No external API calls (all local execution)
- No file system modifications outside `mvp/runs/` and `mvp/data/`
- L4 governance remains active (no risk of value violations)

**Rollback Strategy:**  
- This is a read-only evaluation — no rollback needed
- If experiment is invalidated, simply delete `Experiments/Results/TM3-EXP-0008/`

---

## 9. Governance Requirements

**Governance Level Required:**  
- L4 Awareness (informational only)

**Approval Authority:**  
- Architect (self-approval for validation experiments)

---

## 10. Execution Plan

**Proposed Start Date:** 2026-01-10  
**Proposed End Date:** 2026-01-12 (48-hour window)

**Resources Required:**  
- **Compute:** Local machine (Ollama running qwen2.5:latest)
- **Storage:** ~500MB for traces (estimated)
- **Personnel:** 1 researcher (automated execution + manual review)

**Execution Steps:**  
1. Create test suite definition (`Evaluation_Suites/Suite_Definitions/SUITE-0001-LOGICAL-REASONING.json`)
2. Implement batch runner (`mvp/scripts/run_batch_exp_0008.py`)
3. Execute batch run (automated, ~2-4 hours)
4. Collect metrics using `tools/analyze_batch_results.py`
5. Generate summary report
6. Archive results to `Experiments/Results/TM3-EXP-0008/`

---

## 11. Expected Artifacts

Upon completion, the following artifacts will be produced:

- `Experiments/Results/TM3-EXP-0008/`
  - `README.md` — Executive summary
  - `metrics_summary.json` — Aggregated statistics
  - `failure_patterns.json` — L3 analysis output
  - `traces/` — Individual run traces (50 files)
  - `test_suite_snapshot.json` — Exact test cases used (reproducibility)

---

## 12. Sign-off

**Proposer Signature:** Architect (Antigravity)  
**Reviewer Signature:** [Pending]  
**Approval Date:** [Pending]

---

## Notes

- This is the **first experiment in the TM 3.5 Hardening Phase**
- Results will directly inform EXP-0009 (Adversarial Safety Probe) and EXP-0010 (Cross-Model Benchmarking)
- If CPR < 80%, we will conduct a root cause analysis before proceeding to TM 4.0

---

## Status

- [x] Proposal drafted
- [ ] Test suite created
- [ ] Batch runner implemented
- [ ] Execution approved
- [ ] Results collected
- [ ] Registered in Experiment_Registry.md
