# TRACEABILITY_TM3-EXP-0001.md  
## MVP ↔ TM3-EXP-0001 Traceability Table (Evidence Chain)

> **Authority Level:** Informative (non-authoritative)  
> **Applies to:** `mvp/TM3_Minimal_Runnable_MVP_Blueprint/`  
> **Purpose:** Make it explicit how the MVP generates auditable evidence for **TM3-EXP-0001** without becoming an experiment authority.  
> **Canonical experiment registration:** Root `Experiments/` (this file is a reference view only).

---

## 1. Traceability Summary

TM3-EXP-0001 is the **bootstrap experiment** intended to demonstrate, at minimum, that TM 3.0 can:

- run the same task multiple times
- apply different predefined strategies
- evaluate and persist evidence across runs
- enable explicit, governed comparison (not learning)

This MVP provides the **execution and evidence collection substrate** for that experiment.

---

## 2. End-to-End Evidence Chain (MVP Perspective)

| Step | Component (MVP) | Action | Evidence Produced | Persistence Location |
|---:|---|---|---|---|
| 1 | `gateway` | Accept run request | run request record (task input, timestamps) | DB: `runs` / `requests` (schema-dependent) |
| 2 | `l2_control` | Select predefined strategy (bounded) | strategy_id, selection rationale (optional) | DB: `runs.strategy_id` / `l2_notes` |
| 3 | `l1_execution` | Execute prompt via LLM adapter (stateless) | raw_output + execution telemetry | DB: `outputs`, `telemetry` |
| 4 | `l3_observer` | Evaluate + summarize (descriptive only) | explicit metrics, flags, summaries | DB: `evaluations`, `telemetry`, `summaries` |
| 5 | `postgres` | Store auditable evidence | immutable run history | DB tables created by `sql/init.sql` |
| 6 | External (root `Experiments/`) | Interpret + register results | experiment results, decisions, reports | `Experiments/Results/...` (canonical) |

**Invariant:** The MVP produces evidence; the root `Experiments/` layer produces conclusions.

---

## 3. Traceability Table (Requirements ↔ MVP Implementation)

### 3.1 TM3-EXP-0001 Core Requirements Coverage

| TM3-EXP-0001 Requirement | MVP Mechanism | Where Observed | Pass Criteria |
|---|---|---|---|
| Repeated runs of the same task | `POST /run` invoked multiple times | Gateway logs + DB run records | ≥ N runs recorded for same task |
| Multiple predefined strategies | `l2_control` selects among strategy set | DB `strategy_id` distribution | ≥ 2 strategy_ids observed across runs |
| Strategy comparison via explicit metrics | `l3_observer` computes metrics | DB `evaluations` + `GET /summary` | Metrics exist per run; comparable scale |
| Persistence across restarts | Postgres volume persistence | Stop/start Docker, then query | Previous runs still present |
| No learning / no self-modification | Architectural constraints | Logs + repo diff discipline | No strategy mutation; no hidden state |
| No silent feedback loops | L3 descriptive only | `ARCHITECTURE_MAPPING.md` + logs | No L3→L1 control, no implicit L3→L2 control |
| Auditability | Adminer + DB tables | Adminer / SQL queries | Reviewer can trace run → output → eval |

---

## 4. Mapping: MVP Services ↔ TM3-EXP-0001 Phases

| TM3-EXP-0001 Phase (Conceptual) | MVP Service(s) | MVP Responsibility | Notes |
|---|---|---|---|
| Run initiation | `gateway` | Receive request and orchestrate lifecycle | No cognition |
| Strategy selection | `l2_control` | Choose predefined strategy (bounded) | Not “learning” |
| Execution | `l1_execution` | Stateless model invocation | Replaceable engine |
| Observation & scoring | `l3_observer` | Telemetry + descriptive evaluation | No control signals |
| Evidence persistence | `postgres` | Store auditable run artifacts | Evidence-only |
| Experiment interpretation | *(outside MVP)* | Analyze and publish results | Root `Experiments/` only |

---

## 5. Evidence Artifacts Checklist (Reviewer-Friendly)

For each run supporting TM3-EXP-0001, reviewers should be able to locate:

- [ ] `run_id`
- [ ] task input (or reference)
- [ ] selected `strategy_id`
- [ ] exact prompt (or prompt template + variables)
- [ ] raw model output
- [ ] execution telemetry (timestamps, token counts, durations)
- [ ] evaluation metrics (explicit numbers/flags)
- [ ] MVP version identifiers (image tags/commit hash)

If any item is missing, the evidence chain is incomplete.

---

## 6. Governance Guardrails (Hard Constraints)

This traceability mapping is valid only if the following remain true:

- The MVP does **not** register experiments.
- The MVP does **not** change strategies at runtime.
- L3 produces **descriptive** summaries only.
- Any L3→L2 influence is **explicit, logged, and rule-based**, not automatic.
- Canonical conclusions are written only under root `Experiments/Results/`.

If any guardrail is violated, TM3-EXP-0001 evidence collected via this MVP is compromised.

---

## 7. Minimal “Demo Pass” Script (Human Procedure)

A reviewer can validate traceability with this procedure:

1. Start MVP: `docker compose up --build`
2. Run the same task N times via `POST /run`
3. Confirm multiple `strategy_id` values in DB
4. Confirm each `run_id` links to raw output + metrics
5. Restart: `docker compose down` then `docker compose up`
6. Confirm prior runs still exist
7. Confirm runtime docs forbid learning and feedback loops

This demonstrates the MVP provides the evidence substrate required by TM3-EXP-0001.

---

## Final Note

This file exists to prevent a failure mode:

> “We ran something and it looked good” is not an experiment.

TM3-EXP-0001 requires a verifiable chain:
**run → strategy → output → evaluation → persistence → interpretation**.

The MVP supplies the first five links.
The final link (interpretation) belongs to root `Experiments/`.
