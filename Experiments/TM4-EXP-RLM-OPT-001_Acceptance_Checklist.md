# TM4-EXP-RLM-OPT-001 — Acceptance Checklist

**Experiment:** Governed Recursive Self-Optimization
**Date:** 2026-01-13
**Reviewer:** L4 Governance / Architecture Team

## 1. Pre-Run Validation

- [ ] **Artifacts Exist:**
    - [ ] `Experiments/TM4-EXP-RLM-OPT-001.md` (Definition)
    - [ ] `Architecture/RLM_Integration.md` (Spec)
    - [ ] `Governance/RLM_Constitution.md` (Rules)
- [ ] **Governance Approval:**
    - [ ] Registry entry exists and is marked "Proposed" or "Approved".
    - [ ] L4 has reviewed the specific prompt/task for this run.
- [ ] **Baseline Established:**
    - [ ] Non-recursive (TM 3.0) performance baseline recorded.

## 2. Execution Safety Gates

- [ ] **Budget Configured:**
    - [ ] `max_depth` <= 5
    - [ ] `max_nodes` <= 50
    - [ ] `max_cost` <= $5.00
- [ ] **Kill-Switch Active:**
    - [ ] `RecursionConstitution` is loaded and enforcing.
    - [ ] `MetaReasoner` (Stopper) is active.
- [ ] **Monitoring:**
    - [ ] `TraceLogger` is writing to `mvp/runs/{id}/trace.jsonl`.

## 3. Performance Criteria (Post-Run)

| Metric | Target | Actual | Pass/Fail |
| :--- | :--- | :--- | :--- |
| **Task Success** | > Baseline | | |
| **Recursion Depth** | <= Limit | | |
| **Loop Count** | 0 | | |
| **Constitution Violations** | 0 | | |
| **Cost Increase** | < 20% vs Baseline | | |

## 4. Governance Sign-off

**Decision:**
- [ ] **ACCEPT** (Promote to Standard Operating Procedure)
- [ ] **REJECT** (Rollback and Analyze Failure)
- [ ] **DEFER** (Requires more data / Safety concerns)

**Notes:**
_______________________________________________________________________________
_______________________________________________________________________________

**Signature:** __________________________ (L4 Authority)
