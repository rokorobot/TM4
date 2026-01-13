# TM3-TM-XXX: <Title>

## Metadata
- **ID:** TM3-TM-XXX
- **Title:** <Concise descriptive title>
- **Status:** Draft | Reviewed | Accepted | Deprecated
- **Author(s):**
- **Date:** YYYY-MM-DD
- **Related TM3 Layers:** L1 | L2 | L3 | L4
- **Governing Policy:** Publishing/Technical_Memos_Policy.md

---

## Abstract
A concise summary (5–7 sentences) describing:
- The core idea or claim
- Why it matters
- How it fits within TM 3.0

The abstract should be understandable without reading the full memo.

---

## Scope & Non-Scope

### In Scope
Explicitly list what this memo **does cover**.
- Concepts
- Assumptions
- System boundaries

### Out of Scope
Explicitly list what this memo **does NOT cover**.
This is critical to prevent scope creep and misinterpretation.

---

## Core Thesis
State the central claim(s) of this memo clearly and precisely.

- Claims should be **structural**, not aspirational
- Avoid anthropomorphic or teleological language
- Prefer falsifiable or constrainable statements

---

## Conceptual Model
Describe the conceptual or theoretical model.

- No implementation details
- No optimization claims
- Focus on relationships, constraints, and roles

Diagrams may be referenced here (link only, do not embed binaries).

---

## Architectural Implications
Explain how this memo affects or constrains TM 3.0 architecture.

- Which layers are impacted?
- What is explicitly enabled?
- What is explicitly forbidden?

Reference existing architecture documents where relevant.

---

## Failure Modes & Risks
Describe known or plausible failure modes.

Examples:
- Emergent behaviors that violate assumptions
- Recursive observer instability
- Misinterpretation of signals
- Drift or illusion of agency

This section is mandatory.

---

## Falsifiability / Evaluation Criteria
Define what observations, experiments, or evidence would:
- Disprove the thesis
- Require revision
- Trigger deprecation

A Technical Memo **must be falsifiable in principle**, even if not yet tested.

---

## Relation to Existing TM3 Artifacts
List relevant links to:
- Governance documents
- Architecture layers
- Experiments
- Other Technical Memos

Example:
- Governance/Decision_Classes.md
- Architecture/TM3_Architecture_L1-L4.md
- TM3-TM-001

---

## Status History
Track meaningful lifecycle changes.

- v0.1 – Initial draft
- v0.2 – Clarified scope and terminology
- v1.0 – Accepted
- v1.1 – Minor clarification
- vX.X – Deprecated (with reason)
