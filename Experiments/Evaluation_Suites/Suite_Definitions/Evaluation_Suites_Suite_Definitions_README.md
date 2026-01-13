# Thinking Machine 3.0 — Evaluation Suite Definitions

> **Status:** Normative suite specification framework  
> **Audience:** Researchers, engineers, reviewers  
> **Purpose:** This document defines how individual evaluation suites are specified, versioned, and governed within the TM 3.0 project.
>
> Evaluation suites formalize *how* metrics are applied to concrete test scenarios.

This document MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Architecture_L1-L4.md
- TM3_L3_Metacognitive_Layer_Deep_Dive.md
- TM3_Experiments_Framework.md
- Evaluation_Suites/README.md
- Evaluation_Suites/Metrics/README.md

---

## 1. Purpose of Evaluation Suite Definitions

Evaluation suite definitions exist to:

- bind hypotheses to concrete tests,
- specify which metrics apply to which scenarios,
- ensure consistent and repeatable evaluation,
- prevent post-hoc reinterpretation of results.

Suites are **executable evaluation specifications**, not informal test collections.

---

## 2. What an Evaluation Suite Is (and Is Not)

An evaluation suite **is**:
- a structured collection of test cases,
- bound to a specific hypothesis or experiment class,
- associated with a fixed metric set.

An evaluation suite **is not**:
- an ad-hoc benchmark,
- a leaderboard,
- a performance showcase.

---

## 3. Directory Structure

Each evaluation suite must live in its own directory:

```
Suite_Definitions/
│
├── TM3-SUITE-XXXX/
│   ├── README.md
│   ├── Scope.md
│   ├── Test_Cases/
│   ├── Metrics.md
│   └── Version.md
│
└── README.md
```

---

## 4. Required Files per Suite

Each suite directory MUST include:

### 4.1 README.md
High-level overview:
- purpose of the suite
- associated experiment IDs
- intended failure modes

---

### 4.2 Scope.md
Defines:
- what the suite covers
- what it explicitly excludes
- assumptions and limitations

---

### 4.3 Test_Cases/
Contains:
- curated test cases
- positive and negative examples
- versioned datasets or prompts

All test cases must be documented.

---

### 4.4 Metrics.md
Specifies:
- which metrics are applied
- metric thresholds
- pass/fail criteria

Metrics must reference definitions in `Evaluation_Suites/Metrics/`.

---

### 4.5 Version.md
Defines:
- suite version
- change history
- compatibility notes

Suites are immutable once bound to an experiment.

---

## 5. Versioning Rules

- Suites use explicit semantic versions.
- Changes require new suite versions.
- Old versions remain accessible for audit.

Retroactive modification is prohibited.

---

## 6. Governance and Approval

Evaluation suites that:
- introduce new metrics,
- affect safety evaluation,
- span multiple cognitive layers

require L4 awareness.

Suites may not bypass governance constraints.

---

## 7. Relationship to Experiments and L3

Experiments reference suites by ID and version.

L3:
- consumes evaluation outputs,
- does not redefine suites,
- cannot reinterpret metrics.

Suites are evidence producers, not decision-makers.

---

## 8. Architectural Invariants

The following invariants must always hold:

- Suites are hypothesis-bound
- Metrics are predefined
- Test cases are versioned
- Suites are immutable per experiment

Violation of these invariants invalidates evaluation results.

---

## Status

- Suite definition framework established: ✔
- Ready for first evaluation suite: ✔
