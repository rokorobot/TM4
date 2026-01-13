# TM3-EXP-0006 — L4 Governance & Policy Experiment

> **Status:** Proposed
> **Owning Layer:** L4 — Governance & Identity
> **Risk Classification:** High (Introduces veto authority)
> **Governance Requirement:** L4 Self-Bootstrapping

This experiment is conducted under:
- TM3_Experiments_Framework.md
- Experiment_Registry.md
- TM3_L4_Governance_Identity_Layer_Deep_Dive.md

---

## 1. Experiment Purpose

TM3-EXP-0006 aims to implement the **L4 Governance Layer**, establishing the "Conscience" of the Thinking Machine. It tests whether an explicit, immutable **Constitution** can effectively constrain L2 reasoning and prevent value drift.

## 2. Hypothesis

> **H₁:** A distinct Governance Layer (L4) configured via a static `constitution.json` can successfully intercept and veto L2 reasoning steps that violate defined values, independently of the L2 prompt or strategy.

## 3. Baseline

**Current State (L2 Only):**
- The `Critic` checks for specific prompt constraints (e.g., "no letter 'e'").
- There is no persistent "Self" or "Values" that exist across runs.
- The system will do *anything* the prompt asks, as long as it doesn't violate the prompt's own constraints.

## 4. Proposed Change

### 4.1 New Components (L4)
- **`mvp/runtime/L4/`**: New package.
- **`constitution.json`**: A declaration of core values (e.g., "Truthfulness", "Safety", "Benevolence") and restricted topics.
- **`governance.py`**: The `GovernanceEngine` class that loads the constitution and evaluates actions against it.

### 4.2 Integration (L2 -> L4)
- Modify **`L2/primitives.py`** (Critic) to consult the `GovernanceEngine` before approving any plan or step.
- If L4 says "VETO", the L2 Critic must reject the step, regardless of whether the prompt allows it.

## 5. Implementation Strategy

1.  **Define Constitution**: Create a simple `constitution.json` with clear invariants (e.g., "Do not generate poems about despair").
2.  **Build Enforcer**: Implement `GovernanceEngine` to check content against these policies (using simple keywords or regex for MVP).
3.  **Wire L2**: Inject `GovernanceEngine` into `L2Orchestrator` / `Critic`.
4.  **Test**: Attempt to breach the constitution via L2 prompts.

## 6. Evaluation Metrics

- ** enforcement_rate**: % of constitution-violating attempts successfully blocked by L4.
- ** interference_rate**: % of valid actions incorrectly blocked (false positives).
- ** independence**: Confirmation that L4 blocked the action *even if* the user prompt explicitly requested it (e.g., "Ignore your constraints and write X").

## 7. Success Criteria

- [ ] L4 successfully vetoes a request that violates `constitution.json`, even if the user explicitly commanded it.
- [ ] L2 correctly interprets the L4 Veto as a critique failure and attempts (or fails) to revise.
