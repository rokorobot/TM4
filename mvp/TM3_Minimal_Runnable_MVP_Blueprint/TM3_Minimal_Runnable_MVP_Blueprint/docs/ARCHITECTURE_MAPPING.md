# ARCHITECTURE_MAPPING.md  
## TM 3.0 MVP — Service ↔ Layer Mapping (L1–L3)

> **Authority Level:** Informative (non-authoritative)  
> **Applies to:** `mvp/TM3_Minimal_Runnable_MVP_Blueprint/`  
> **Purpose:** Make the MVP’s runnable topology explicitly traceable to TM 3.0’s canonical layer model and constraints.  
> **Canonical reference:** `Foundations/TM3_Core_Definition.md` (TM 3.0 is a metacognitive metasystem; no self-training; no autonomous goals; strict separation of roles).

---

## 1. Mapping Summary

The MVP implements **physical separation** of concerns by mapping each service directory to a TM 3.0 layer role.

| MVP Component | TM Layer Role | Primary Responsibility | Explicit Non-Responsibilities |
|---|---|---|---|
| `services/gateway/` | Orchestration surface (not a cognitive layer) | Request routing, run lifecycle coordination, API façade | No reasoning, no memory, no scoring, no strategy invention |
| `services/l1_execution/` | **L1 — Execution Layer** | Stateless model invocation, prompt dispatch, output return | No memory, no strategy selection, no evaluation, no persistence |
| `services/l2_control/` | **L2 — Cognitive Control** | Strategy selection, run plan assembly, deterministic coordination | No telemetry authority, no score fabrication, no persistence outside run metadata |
| `services/l3_observer/` | **L3 — Observation / Metacognition-lite** | Logging, evaluation, aggregation, reports for experiments | No direct control of L1 execution, no strategy selection, no silent feedback loops |
| `sql/init.sql` | Experiment store bootstrap | Create tables required for persistence of evidence | No triggers that change behavior; no hidden decision logic |
| `docs/` | Safety + clarity | Limits, mappings, operational notes | No normative architecture definitions |

---

## 2. Layer Contracts (What Each Layer *May* and *Must Not* Do)

### 2.1 L1 — Execution (`services/l1_execution/`)

**Allowed**
- Call the configured LLM provider with bounded parameters (e.g., temperature, max tokens).
- Return raw model outputs.
- Emit execution telemetry strictly as *facts* (duration, token counts, request IDs).

**Forbidden**
- Persisting state that influences future runs.
- Selecting or mutating strategies.
- Evaluating correctness or “quality.”
- Writing to experiment results tables directly (except via defined interfaces/events).

**Invariant**
> L1 must remain replaceable without changing system meaning.

---

### 2.2 L2 — Cognitive Control (`services/l2_control/`)

**Allowed**
- Select among **predefined** strategies.
- Assemble the run plan (task + strategy + bounded config).
- Request L1 execution.
- Consume L3 reports as input to selection rules (explicit and auditable).

**Forbidden**
- Inventing new strategies at runtime.
- Editing canonical prompts/strategies without an experiment change boundary.
- Performing scoring itself (L2 is not the judge).
- Applying persistent behavior changes outside experiment protocols.

**Invariant**
> L2 may *choose*, but it must not *learn*.

---

### 2.3 L3 — Observation / Metacognition-lite (`services/l3_observer/`)

**Allowed**
- Record run traces and outcomes.
- Compute explicit metrics (heuristic or manual hooks).
- Aggregate results across runs.
- Produce reports that inform experiments (e.g., strategy ranking summaries).

**Forbidden**
- Issuing commands that alter L1 behavior directly.
- Overriding L2 strategy selection.
- Running continuously without explicit invocation.
- Any form of ungated optimization loop (no “auto-improve”).

**Invariant**
> L3 observes and evaluates; it does not decide.

---

### 2.4 Gateway — Orchestration (`services/gateway/`)

**Allowed**
- Provide the runnable entrypoint (API/CLI façade).
- Coordinate a single run lifecycle:
  1) accept task request  
  2) call L2 to select strategy  
  3) call L1 to execute  
  4) call L3 to evaluate/log  
  5) return results  

**Forbidden**
- Holding “the brain” (no central reasoning).
- Maintaining hidden state that biases future runs.
- Implementing policy logic that belongs to Architecture/Governance.

**Invariant**
> Gateway is plumbing. If it “thinks,” the MVP is compromised.

---

## 3. Data Flow (Evidence, Not Control)

### 3.1 Intended Flow (One Closed, Governed Loop)

1. **Gateway → L2:** task input + run configuration  
2. **L2 → L1:** chosen strategy + prompt + bounded params  
3. **L1 → Gateway:** raw output + execution telemetry  
4. **Gateway → L3:** run artifact (input, strategy, output, telemetry)  
5. **L3 → Store:** run record + metrics  
6. **L3 → L2 (optional, explicit):** report summary for future selection rules

### 3.2 Prohibited Flow (Silent Feedback)

- **L3 → L1** direct modification commands  
- **L3 → L2** hidden control signals (must be explicit, logged, and reproducible)  
- **Any service → self-modifying prompts/strategies** without experiment boundary

---

## 4. Persistence Boundaries (What May Be Stored Where)

### 4.1 What Must Be Persisted (Minimum Evidence)
- Task IDs and inputs (or references)
- Strategy ID used
- Raw model output
- Execution telemetry (timestamps, token counts, durations)
- Evaluation metrics and notes
- Version identifiers (MVP version, strategy set version)

### 4.2 What Must NOT Be Persisted (Anti-Drift)
- Unreviewed prompt edits
- “Learned” preferences that bypass experiment registration
- Hidden embeddings or caches that bias future outputs (unless explicitly governed and documented)

---

## 5. Strategy Definitions (Where They Live and How They Change)

**Rule:** Strategies are **predefined artifacts**; the MVP only selects among them.

Recommended locations inside the blueprint (implementation choice):
- `services/l2_control/strategies/` (static files)
- versioned by commit hash or explicit `STRATEGY_SET_VERSION` env var

**Change discipline**
- Strategy changes should be tied to an experiment run and documented (even if CR-free inside MVP).
- Never infer canonical architecture from strategy behavior.

---

## 6. L4 Status (Explicit Non-Implementation)

The MVP does **not** implement **L4 (Governance Enforcement / Self-Constraint)**.

L4 constraints are enforced externally by:
- the repo’s canonical documents,
- scope boundaries,
- immutability discipline,
- human-in-the-loop oversight.

This is consistent with the TM 3.0 stance that the MVP demonstrates feasibility without redefining truth.

---

## 7. Operational Checklist (Reviewer-Friendly)

Use this checklist to validate the MVP remains aligned:

- [ ] L1 can be swapped without changing meaning.  
- [ ] L2 only selects among predefined strategies.  
- [ ] L3 evaluates and logs but cannot override execution.  
- [ ] Gateway contains no “smart” policy logic.  
- [ ] All feedback from L3 to L2 is explicit, logged, and reproducible.  
- [ ] No component performs ungated learning or self-modification.  
- [ ] Persistent data is evidence-only (no hidden behavioral state).  

---

## 8. Failure Modes This Mapping Prevents

- “MVP becomes the architecture” (authority inversion)  
- “Observer starts controlling” (silent feedback loops)  
- “Execution starts storing preferences” (identity drift)  
- “Gateway turns into an agent” (centralized cognition)  
- “Strategy creep” (untracked cognitive changes)  

---

## 9. Closing Note

This mapping exists to maintain the central TM 3.0 premise:

> **Models think. TM 3.0 thinks about how models think.**

The MVP is a constrained, auditable instrument for producing evidence — not a claim of autonomy, learning, or intelligence.
