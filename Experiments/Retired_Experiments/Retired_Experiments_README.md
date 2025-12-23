# Thinking Machine 3.0 — Retired Experiments

> **Status:** Normative archival policy  
> **Audience:** Researchers, engineers, reviewers, auditors  
> **Purpose:** This document defines how experiments are retired, archived, and preserved within the TM 3.0 project.
>
> Retired experiments remain part of the system’s epistemic record.

This document MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Architecture_L1-L4.md
- TM3_L3_Metacognitive_Layer_Deep_Dive.md
- TM3_Experiments_Framework.md
- Experiment_Registry.md

---

## 1. Purpose of the Retired Experiments Directory

The `Retired_Experiments/` directory exists to:

- preserve superseded or abandoned experiments,
- prevent repetition of invalidated approaches,
- maintain a complete historical record,
- support audit and governance review.

Retirement does **not** imply deletion, concealment, or failure.

---

## 2. Criteria for Retirement

An experiment may be retired when:

- the hypothesis has been conclusively resolved,
- the approach has been rejected or invalidated,
- a superior experiment supersedes it,
- the experiment is no longer relevant to current architecture.

Retirement must be explicit and documented.

---

## 3. Retirement Procedure

To retire an experiment:

1. Update the experiment status in `Experiment_Registry.md` to **Retired**
2. Move the full experiment results directory to `Retired_Experiments/`
3. Add a short **Retirement Note** explaining:
   - reason for retirement,
   - reference to successor experiment (if any),
   - confirmation that results remain valid historically

Silent retirement is prohibited.

---

## 4. Structure of Retired Experiments

Each retired experiment must retain its original structure:

```
Retired_Experiments/
│
├── TM3-EXP-XXXX/
│   ├── README.md
│   ├── Metrics/
│   ├── Logs/
│   └── Artifacts/
│
└── README.md
```

No files may be removed during retirement.

---

## 5. Immutability and Preservation

Once retired:

- experiment contents become immutable,
- no reinterpretation or re-labeling is permitted,
- annotations may be added only as addenda.

Historical accuracy overrides present convenience.

---

## 6. Relationship to Metacognition (L3)

L3 may:

- reference retired experiments,
- use them to avoid repeated failures,
- incorporate lessons into the self-model.

L3 may not:

- erase or rewrite retired evidence,
- treat retirement as invalidation of results.

---

## 7. Governance and Audit

Retired experiments are subject to:

- periodic governance review,
- external audit where applicable,
- compliance and safety evaluation.

Their presence is mandatory for TM 3.0 compliance.

---

## 8. Architectural Invariants

The following invariants must always hold:

- Retired experiments remain accessible
- No historical evidence is deleted
- Retirement is explicit and documented
- Governance visibility is preserved

Violation of these invariants invalidates metacognitive claims.

---

## Status

- Retirement policy defined: ✔
- Ready to archive first experiment: ✔
