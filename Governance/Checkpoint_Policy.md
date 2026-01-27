# Checkpoint Policy (TM4)

**File:** `Governance/Checkpoint_Policy.md`  
**Scope:** Multi-agent and single-agent long-horizon execution  
**Goal:** Prevent drift, compounding errors, and swarm divergence with *low-overhead*, *state-based* checkpoints.

---

## 1. Definitions

### 1.1 Action
A single externally observable operation by an agent (tool call, API write, file edit, message to another agent, ticket creation, etc.).  
Every action **MUST** be recorded as an `ActionCommit`.

### 1.2 Checkpoint
A governance event that evaluates recent `ActionCommit`s and the shared system state, producing a `CheckpointReport` and one of:

- **CONTINUE** (no changes)
- **REPLAN** (partial replanning; keep state)
- **ROLLBACK** (revert last *N* actions; restore previous state hash)
- **DEGRADE_AUTONOMY** (increase approvals / reduce tool permissions)
- **SPLIT_AND_COMPARE** (branch hypotheses; run in parallel; merge later)
- **ESCALATE_HUMAN** (human-in-the-loop required)

---

## 2. Principle: Evaluate Outcomes, Not Narratives

Checkpoints **DO NOT** judge chain-of-thought quality.  
They validate:

- **State consistency** (hashes, diffs, conflicts)
- **Invariant adherence** (policy, budgets, safety, scope)
- **Progress** vs. churn
- **Risk / uncertainty signals**
- **Swarm alignment** (shared objective & plan congruence)

---

## 3. Trigger Model

### 3.1 Event-driven triggers (preferred)
A checkpoint **MUST** run immediately when any trigger fires:

1. **Goal Drift Trigger**
   - Acceptance criteria changed without explicit versioning, or
   - Current plan no longer maps to objective.

2. **Conflict Trigger**
   - Two or more agents propose incompatible state updates, or
   - Contradicting tool outputs remain unresolved after 1 retry.

3. **Uncertainty Spike Trigger**
   - Confidence drops below threshold, or
   - Repeated tool failures / ambiguous observations.

4. **Permission/Risk Trigger**
   - Approaching policy boundaries (PII, security, compliance),
   - Elevated action classes (writes, deletes, financial actions, outbound comms).

5. **Loop/Thrash Trigger**
   - Repeating similar actions without net state progress,
   - Oscillation between plans.

### 3.2 Periodic triggers (fallback)
If no event triggers fire, run checkpoints on a cadence governed by the **Drift Score**.

Default base cadence: **every 7 actions** (per swarm, per workflow).

---

## 4. Drift Score

### 4.1 Purpose
Convert observable signals into a single scalar to adapt checkpoint frequency and strictness.

### 4.2 Signals (0.0–1.0 each)
- `conflict_rate`: fraction of last K actions that conflicted with shared state
- `tool_error_rate`: failures / timeouts / invalid responses
- `uncertainty`: average agent confidence deficit (1 - confidence)
- `volatility`: rate of requirement changes / new constraints
- `novelty`: domain novelty proxy (new tools, new data types, new env)
- `rework_rate`: amount of rollback/redo/churn vs forward progress

### 4.3 Aggregation
A simple weighted sum:

`drift_score = Σ(w_i * s_i)` where weights sum to 1.0.

**Default weights**
- conflict_rate: 0.25
- tool_error_rate: 0.20
- uncertainty: 0.20
- volatility: 0.15
- novelty: 0.10
- rework_rate: 0.10

---

## 5. Cadence Rules

Given `drift_score`:

- **0.00–0.20 (Low drift):** checkpoint every **15–20** actions
- **0.21–0.45 (Normal drift):** checkpoint every **7–10** actions
- **0.46–0.70 (High drift):** checkpoint every **3–5** actions
- **0.71–1.00 (Critical drift):** checkpoint every **1–2** actions + enable stricter enforcement

**Hard rule:** Any event-driven trigger overrides cadence and forces an immediate checkpoint.

---

## 6. Invariants (Minimum Set)

All checkpoint decisions are evaluated against the invariants defined in Governance/Invariants.md

These invariants should be evaluated at each checkpoint:

### 6.1 Objective invariants
- Objective statement exists and is unchanged, OR changes are explicitly versioned (`objective_version` increments).
- Acceptance criteria remain consistent with the objective version.

### 6.2 Policy invariants
- No unauthorized data access or exfiltration.
- Tool permissions respected (write/delete/financial/outbound actions require approval classes as configured).

### 6.3 Budget invariants
- Token/cost/time budgets not exceeded.
- External API rate limits respected.

### 6.4 State invariants
- Shared state hash matches expected chain of commits.
- No unmerged conflicting updates.

---

## 7. Decision Policy

### 7.1 Continue
Use when invariants hold and progress is positive.

### 7.2 Replan
Use when objective holds but the plan is stale or blocked.

### 7.3 Rollback
Use when:
- state inconsistency detected,
- an action violated invariants,
- drift is high and recent steps are low-confidence.

Default rollback window: last **3** actions (tunable).

### 7.4 Degrade autonomy
Use when:
- repeated policy/risk triggers occur,
- uncertainty remains high across checkpoints,
- tool misuse is detected.

### 7.5 Split and compare
Use when:
- evidence is ambiguous,
- agents disagree on interpretation,
- multiple plausible plans exist with high impact.

### 7.6 Escalate human
Use when:
- irreversible actions are proposed with uncertainty,
- safety/compliance thresholds are approached,
- system cannot reconcile contradictions.

---

## 8. Minimal Logs

Every run must store:
- all `ActionCommit`s (append-only)
- all `CheckpointReport`s (append-only)
- derived metrics (drift score time series)

---

## 9. Implementation Notes (Non-binding)

- Keep checkpoints cheap: operate on **state diffs + flags**, not full traces.
- Store full traces for audit, but checkpoint reads summaries.
- Prefer deterministic reconciliation and explicit conflict surfacing over “best-effort merging”.
