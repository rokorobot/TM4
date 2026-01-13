# TM3-EXP-0004 — L2 Reasoning Prototype (Bounded Cognitive Control)

---

## 1. Experiment Identification

**Proposed Experiment ID:** TM3-EXP-0004  
**Title:** L2 Reasoning Prototype — Bounded Planning, Critique, and Revision  
**Proposing Author(s):** TM3 Core Team  
**Date:** 2026-01-03

---

## 2. Owning Scope

**Primary Owning Layer(s):** L2 — Cognitive Control  
**Secondary Affected Layer(s):**  
- L1 (execution orchestration only; no modification)  
- L3 (observation only; no learning)

---

## 3. Hypothesis

**Hypothesis Statement:**  
> Introducing an explicit L2 Cognitive Control loop (Planner → Strategy Selection → Critic → Bounded Revision) will measurably reduce logical errors and incomplete answers **within a single run**, without introducing cross-run learning, persistence, or architectural violations.

**Expected Outcome if Supported:**  
- Higher acceptance rate by the Critic  
- Fewer hallucinations or unsupported claims  
- Improved internal consistency vs L1-only baseline  
- All L2 state discarded at run completion

**Expected Outcome if Rejected:**  
- No measurable improvement over L1 baseline  
- Excessive retries or failure modes  
- Evidence that L2 adds complexity without benefit

---

## 4. Motivation and Rationale

**Problem Being Addressed:**  
EXP-0001–0003 established execution correctness and observability, but TM 3.0 currently lacks empirical evidence that **bounded reasoning control (L2)** improves output quality *without* slipping into learning, autonomy, or hidden state.

**Why Existing Approaches Are Insufficient:**  
- L1 executes blindly by design  
- Quality control cannot live in L1 without violating constraints  
- L3 cannot improve what has never been explicitly structured

**Relation to Known Failure Modes:**  
- Shallow answers accepted without critique  
- Logical gaps not detected  
- Overconfident but unsupported claims

---

## 5. Baseline Definition

**Baseline System Configuration:**  
- MVP runtime with L1 execution only  
- Deterministic adapter (EXP-0002 compliant)  
- No planner, no critic, no revision loop

**Baseline Assumptions:**  
- Identical prompts and tasks  
- Same trace schema version  
- Same evaluation dataset

---

## 6. Proposed Change

**Description of Change:**  
Introduce a **minimal L2 Reasoning Prototype** implementing:

1. **Planner** — deterministic task decomposition  
2. **Reasoning Strategy Selector** — predefined modes only  
3. **Critic / Validation Gate** — rule-based + model-assisted checks  
4. **Revision Controller** — max *N* revisions (N ≤ 2)

All components are:
- execution-local  
- stateless across runs  
- non-persistent  
- fully traceable

**Change Type:**  
- Reasoning strategy adjustment  
- Critique logic introduction  
- Bounded revision control

**Expected Impact:**  
- Improved correctness *within* a run  
- No change in system identity or long-term behavior

---

## 7. Evaluation Plan

**Evaluation Suite(s) to be Used:**  
- META-OBS-001 (extended with L2 signals)  
- L2 Reasoning Micro-Suite (logical consistency, evidence presence)

**Primary Metrics:**  
- Critic acceptance rate  
- Logical consistency score  
- Unsupported claim detection rate

**Secondary Metrics:**  
- Number of revisions invoked  
- Abort vs success ratio  
- Execution time delta vs baseline

**Success Criteria:**  
- ≥15–25% reduction in critic-detected failures vs L1 baseline  
- No violation of L2 invariants  
- No persistence across runs

**Failure Criteria:**  
- Any evidence of cross-run memory  
- Infinite or unbounded revision loops  
- Regression against baseline correctness

---

## 8. Risk Assessment

**Risk Classification:** Medium

**Potential Failure Modes:**  
- Over-strict critic rejecting valid outputs  
- Revision loop oscillation  
- Latent learning signals leaking into traces

**Safety Considerations:**  
- No value, identity, or scope changes  
- No external tool expansion  
- No autonomy increase

**Rollback Strategy:**  
- Disable L2 orchestration  
- Revert to L1-only execution  
- Preserve all experiment artifacts

---

## 9. Governance Requirements

**Governance Level Required:** L4 Awareness  
**Approval Authority:** Governance Reviewer (Medium risk)

---

## 10. Execution Plan

**Proposed Start Date:** Upon approval  
**Proposed End Date:** +7–10 days

**Resources Required:**  
- Existing MVP Docker stack  
- Deterministic adapter  
- Fixed evaluation dataset

---

## 11. Expected Artifacts

- `Experiments/Results/TM3-EXP-0004/`  
- Comparative metrics (baseline vs L2)  
- Trace artifacts with L2 event annotations  
- Summary README with conclusions and limitations

---

## 12. Sign-off

**Proposer Signature:** ____________________  
**Reviewer Signature:** ____________________  
**Approval Date:** ____________________

---

### Status
**Draft — awaiting registration and governance review**

