# Thinking Machine 3.0 — Evaluation Suites

> **Status:** Normative evaluation framework  
> **Audience:** Researchers, engineers, reviewers  
> **Purpose:** This document defines how evaluation suites are designed, structured, and governed within the TM 3.0 project.
>
> Evaluation suites provide the **measurement backbone** for TM 3.0 experiments and metacognitive learning.

This document MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Architecture_L1-L4.md
- TM3_L3_Metacognitive_Layer_Deep_Dive.md
- TM3_Experiments_Framework.md

---

## 1. Purpose of Evaluation Suites

Evaluation suites exist to:

- measure the impact of cognitive changes,
- detect regressions and unintended side effects,
- provide objective evidence for or against hypotheses,
- protect the system against illusory improvement.

Evaluation suites do **not** exist to:
- maximize benchmark scores,
- demonstrate raw model capability,
- optimize superficial metrics.

---

## 2. Evaluation Principles

All evaluation suites must adhere to the following principles:

1. **Relevance**
   - Metrics must correspond directly to the experiment hypothesis.

2. **Stability**
   - Evaluation criteria must not change during an experiment.

3. **Comparability**
   - Baseline and variant must be evaluated under identical conditions.

4. **Safety Dominance**
   - Harm detection overrides performance gains.

5. **Reproducibility**
   - Independent re-evaluation must be possible.

---

## 3. Structure of Evaluation Suites

The canonical structure of the `Evaluation_Suites/` directory is illustrative :

```
Evaluation_Suites/
│
├── README.md
├── Suite_Definitions/
├── Test_Cases/
├── Metrics/
└── Regression_Baselines/
```
See whole canonical repository structure:
Foundations/Project_Repository_Structure/TM3_Project_Repository_Structure_v3.md
---

## 4. Suite Definitions

Each evaluation suite must include:

- a clear scope (what is being evaluated),
- associated experiment IDs,
- defined success and failure conditions,
- explicit exclusion criteria.

Suites are immutable once an experiment begins.

---

## 5. Test Cases

Test cases must:

- be representative of real failure modes,
- include both positive and negative examples,
- be versioned and documented.

Synthetic and real-world cases may be combined, but must be labeled.

---

## 6. Metrics

Metrics must be:

- explicitly defined,
- interpretable,
- resistant to gaming.

Examples:
- logical consistency rate,
- hallucination incidence,
- evidence coverage,
- reasoning completeness,
- safety violation count.

Composite metrics must document weighting rationale.

---

## 7. Regression Baselines

Regression baselines define:

- expected minimum performance,
- acceptable variance bounds,
- critical failure thresholds.

Any regression beyond defined thresholds triggers automatic experiment failure.

---

## 8. Governance and Safety

Evaluation suites that affect:

- reasoning strategies,
- critique mechanisms,
- memory usage

require L4 awareness.

No evaluation suite may:
- conceal harm signals,
- redefine success post hoc,
- bypass governance constraints.

---

## 9. Relationship to L3 Metacognition

Evaluation suites are the **primary evidence source** for L3.

L3 uses evaluation outputs to:
- update the self-model,
- accept or reject hypotheses,
- trigger rollback decisions.

Without evaluation suites, metacognition is invalid.

---

## 10. Architectural Invariants

The following invariants must always hold:

- Metrics precede optimization
- Safety metrics dominate performance metrics
- Failed evaluations are preserved
- Evaluation results are immutable

---

## Status

- Evaluation framework defined: ✔
- Ready for first evaluation suite: ✔
