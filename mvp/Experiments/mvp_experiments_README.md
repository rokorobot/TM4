# MVP Experiments — Reference Only

> **Authority Level:** Non-authoritative (reference layer)  
> **Applies to:** `mvp/experiments/`

---

## Purpose of This Directory

This directory exists to **document the relationship between the MVP and canonical experiments** defined at the repository root.

It is a **reference and compatibility layer only**.

The MVP **does not own, define, register, version, or validate experiments**.

---

## Canonical Rule

> **All experiments are registered exclusively in the root `Experiments/` directory.**

That directory is the sole authority for:
- experiment identifiers (e.g. `TM3-EXP-0001`)
- hypotheses and goals
- evaluation suites
- result governance
- experiment lifecycle status

Nothing under `mvp/` may override or bypass this authority.

---

## What This Directory MAY Contain

This directory may include:

- a list of canonical experiments that the MVP can execute or support
- notes describing how a given experiment is exercised by the MVP
- mappings between MVP services and experiment phases
- local fixtures or adapters derived from canonical experiment definitions
- symbolic links or references to root `Experiments/` artifacts (if supported)

All such content is **derivative and informational**.

---

## What This Directory MUST NOT Contain

This directory must not contain:

- new experiment definitions
- experiment IDs
- experiment hypotheses
- canonical evaluation criteria
- authoritative results
- experiment lifecycle decisions

If such content appears here, it is invalid by definition.

---

## Relationship to the MVP

The MVP is a **runner and probe**, not an experiment authority.

In practical terms, this means:

- the MVP may execute tasks defined by experiments
- the MVP may generate evidence consumed by experiments
- the MVP may surface telemetry for analysis

But:

- experiment meaning is defined upstream
- conclusions are drawn upstream
- governance decisions are made upstream

---

## Relationship to Other MVP Documentation

This directory must be interpreted together with:

- `TM3_Minimal_Runnable_MVP_Blueprint/README.md` (runtime behavior)
- `TM3_Minimal_Runnable_MVP_Blueprint/docs/ARCHITECTURE_MAPPING.md`
- `TM3_Minimal_Runnable_MVP_Blueprint/docs/MVP_LIMITATIONS.md`

In case of conflict, **those documents override this one**.

---

## Example (Illustrative Only)

An entry here might state:

> “The MVP supports execution of `TM3-EXP-0001` by running a bounded multi-strategy task and persisting evaluation evidence.”

Such statements are descriptive only and do not confer authority.

---

## Final Statement

This directory exists to prevent a common failure mode:

> **Confusing a runnable system with an experimental authority.**

By keeping experiment registration canonical and MVP usage referential,
TM 3.0 maintains auditability, safety, and conceptual integrity.
