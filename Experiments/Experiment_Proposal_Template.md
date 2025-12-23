# Thinking Machine 3.0 — Experiment Proposal Template

> **Status:** Normative proposal template  
> **Audience:** Researchers, engineers, reviewers  
> **Purpose:** This template defines the required structure for proposing experiments within the TM 3.0 framework.
>
> No experiment may be registered or executed unless it is proposed using this template and approved according to governance rules.

This template MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Architecture_L1-L4.md
- TM3_L3_Metacognitive_Layer_Deep_Dive.md
- TM3_Experiments_Framework.md
- Experiment_Registry.md

---

## 1. Experiment Identification

**Proposed Experiment ID:**  
**Title:**  
**Proposing Author(s):**  
**Date:**  

---

## 2. Owning Scope

**Primary Owning Layer(s):** (L1 / L2 / L3 / L4)  
**Secondary Affected Layer(s):** (if any)

---

## 3. Hypothesis

> Clearly state a **falsifiable hypothesis**.

**Hypothesis Statement:**  

**Expected Outcome if Supported:**  
**Expected Outcome if Rejected:**  

Hypotheses must be empirically testable and free of vague language.

---

## 4. Motivation and Rationale

**Problem Being Addressed:**  

**Why Existing Approaches Are Insufficient:**  

**Relation to Known Failure Modes:**  
(reference prior experiments if applicable)

---

## 5. Baseline Definition

**Baseline System Configuration:**  
(version, prompts, policies, metrics)

**Baseline Assumptions:**  

The baseline must be reproducible.

---

## 6. Proposed Change

**Description of Change:**  

**Change Type:**  
- Prompt modification  
- Reasoning strategy adjustment  
- Critique logic refinement  
- Evaluation change  
- Other (specify)

**Expected Impact:**  

---

## 7. Evaluation Plan

**Evaluation Suite(s) to be Used:**  
(reference Suite ID and version)

**Primary Metrics:**  
**Secondary Metrics:**  

**Success Criteria:**  
**Failure Criteria:**  

Metrics must be defined prior to execution.

---

## 8. Risk Assessment

**Risk Classification:** (Low / Medium / High)

**Potential Failure Modes:**  

**Safety Considerations:**  

**Rollback Strategy:**  

---

## 9. Governance Requirements

**Governance Level Required:**  
- None  
- L4 Awareness  
- L4 Approval Required  

**Approval Authority:**  

---

## 10. Execution Plan

**Proposed Start Date:**  
**Proposed End Date:**  

**Resources Required:**  
(compute, data, personnel)

---

## 11. Expected Artifacts

Upon completion, the following artifacts will be produced:

- Results directory under `Experiments/Results/`
- Metrics outputs
- Logs and traces
- Summary README

---

## 12. Sign-off

**Proposer Signature:**  
**Reviewer Signature:**  
**Approval Date:**  

---

## Notes

- Incomplete proposals are invalid.
- Retrospective proposal is prohibited.
- Approved proposals must be registered in `Experiment_Registry.md` prior to execution.

---

## Status

- Proposal template defined: ✔
- Ready for first experiment proposal: ✔
