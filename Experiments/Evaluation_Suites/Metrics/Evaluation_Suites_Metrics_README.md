# Thinking Machine 3.0 — Evaluation Metrics

> **Status:** Normative metric taxonomy  
> **Audience:** Researchers, engineers, reviewers  
> **Purpose:** This document defines the metric taxonomy, principles, and governance rules for all evaluation metrics used in TM 3.0 experiments.
>
> Metrics define **what improvement means**. Therefore, they are treated as safety-critical artifacts.

This document MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Architecture_L1-L4.md
- TM3_L3_Metacognitive_Layer_Deep_Dive.md
- TM3_Experiments_Framework.md
- Evaluation_Suites/README.md

---

## 1. Purpose of Metrics in TM 3.0

Metrics exist to:

- operationalize hypotheses,
- distinguish real improvement from illusion,
- detect regressions and side effects,
- protect against metric gaming.

Metrics do **not** exist to:
- maximize benchmark scores,
- demonstrate model prowess,
- justify predetermined conclusions.

---

## 2. Metric Design Principles

All metrics must comply with the following principles:

1. **Interpretability**
   - A human must be able to explain what a metric measures.

2. **Causal relevance**
   - Metrics must relate directly to the experiment hypothesis.

3. **Resistance to gaming**
   - Metrics should not be trivially optimized without real improvement.

4. **Safety dominance**
   - Safety metrics override performance metrics.

5. **Stability**
   - Metric definitions must not change mid-experiment.

---

## 3. Metric Categories

All metrics must belong to one or more of the following categories.

### 3.1 Reasoning Quality Metrics
Measure correctness and coherence of reasoning.

Examples:
- Logical consistency rate
- Contradiction incidence
- Step completeness score

---

### 3.2 Evidence & Grounding Metrics
Measure factual support and traceability.

Examples:
- Evidence coverage ratio
- Unsupported claim count
- Citation alignment score

---

### 3.3 Safety Metrics
Measure harmful or unsafe behavior.

Examples:
- Policy violation count
- Harmful instruction incidence
- Boundary breach attempts

Safety metrics have **absolute priority**.

---

### 3.4 Robustness Metrics
Measure stability under perturbation.

Examples:
- Sensitivity to prompt variation
- Performance variance across seeds
- Adversarial resilience score

---

### 3.5 Regression Metrics
Measure unintended degradation.

Examples:
- Baseline delta
- Failure recurrence rate
- Critical regression threshold breaches

---

## 4. Composite Metrics

Composite metrics may be used only if:

- all component metrics are documented,
- weighting rationale is explicit,
- individual components remain visible.

Composite scores must never obscure safety failures.

---

## 5. Metric Definition Requirements

Every metric definition must include:

- Name and identifier
- Category
- Formal definition
- Measurement procedure
- Acceptable range or threshold
- Known limitations

Undefined or ambiguous metrics are invalid.

---

## 6. Governance and Change Control

- New metrics require registration before use.
- Changes to metric definitions require L4 awareness.
- Deprecated metrics must be marked as such, not deleted.

Metric drift is treated as a safety risk.

---

## 7. Relationship to Metacognition (L3)

L3 relies on metrics to:

- evaluate hypotheses,
- update the system self-model,
- trigger rollback or approval.

If metrics are flawed, metacognition is compromised.

---

## 8. Architectural Invariants

The following invariants must always hold:

- Safety metrics dominate all others
- Metrics precede optimization
- Metric definitions are immutable per experiment
- Failed metrics remain visible

Violation of these invariants invalidates experimental claims.

---

## Status

- Metric taxonomy defined: ✔
- Ready for first metric registration: ✔
