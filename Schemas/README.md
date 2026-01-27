# TM4 Schemas

This folder contains **canonical, versioned data contracts** used across the TM4 system.

Schemas define **structure and invariants**, not behavior.
They are treated as **law**: every producer and consumer in TM4 must validate against them.

---

## Purpose

The `Schemas/` layer exists to:

* Provide **shared contracts** across Governance (L3), Execution (L2), Server, Dashboards, and Experiments
* Make governance decisions **machine-checkable, auditable, and replayable**
* Prevent silent schema drift across agents, tools, and implementations
* Enable long-horizon autonomy without relying on implicit or narrative state

Schemas are intentionally **framework-agnostic** and **implementation-neutral**.

---

## What Belongs Here

✅ **Allowed**

* Canonical JSON Schemas (JSON Schema draft 2020-12)
* Stable data structures emitted or consumed across system layers
* Contracts that must remain valid across runs, replays, and audits

Current schemas:

* `ActionCommit.json` — append-only record of externally observable agent actions
* `CheckpointReport.json` — output of governance checkpoint evaluation

❌ **Not Allowed**

* Business or governance logic
* Policy text or decision rules
* Experimental artifacts or results
* Runtime code
* Free-form or narrative data

If it *executes*, *decides*, or *reasons*, it does **not** belong here.

---

## Design Principles

1. **Schema-first discipline**
   Code adapts to schemas, not the other way around.

2. **Explicit over implicit**
   All required fields and invariants must be declared.

3. **Append-only semantics where possible**
   Historical integrity is preferred over mutation.

4. **Determinism-friendly**
   Schemas must support replay, diffing, and audit.

5. **Minimal surface area**
   Schemas should be small, stable, and hard to change.

---

## Versioning Rules

Each schema includes a `schema_version` field.

* **Backward-compatible changes** (optional fields, relaxed constraints):

  * Keep the same file
  * Increment `schema_version` if useful for clarity

* **Backward-incompatible changes** (removed fields, changed semantics):

  * Create a **new schema file** or
  * Introduce a new major `schema_version`

Silent breaking changes are **not allowed**.

---

## Validation Requirement

All TM4 components that:

* emit `ActionCommit`
* emit `CheckpointReport`
* consume or persist these artifacts

**MUST validate** against the schemas in this folder.

Schema validation failures are treated as **system faults**, not warnings.

---

## Governance Relationship

* Schemas are **below** Governance in the architecture
* Governance logic (e.g. `Checkpoint_Policy.md`, `checkpoint_runner.py`) consumes schemas
* Schemas themselves contain **no governance decisions**

This separation preserves auditability and replaceability.

---

## Future Extensions (Expected)

This folder may later include:

* `Objective.json`
* `Plan.json`
* `AgentState.json`
* `PolicySnapshot.json`

Only after they are required by **multiple layers** of TM4.

---

**Rule of thumb:**
If two independent components need to agree on the shape of something, it belongs in `Schemas/`.

**End of file**
