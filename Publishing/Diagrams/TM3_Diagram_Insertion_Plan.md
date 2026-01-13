# TM 3.0 — Whitepaper Diagram Insertion Plan

**Document Type:** Supporting Publishing Artifact  
**Authority Level:** Non-authoritative  
**Applies To:**  
- TM3_Whitepaper_v0.1.md  
- TM3_Whitepaper_v0.1_Grant.md  

**Purpose:**  
This document defines **which diagrams belong where** in the TM 3.0 whitepaper(s), what each diagram must communicate, and the constraints each diagram must respect.

Diagrams are explanatory aids only.  
They must never introduce new semantics.

---

## Diagram Design Rules (Global)

All diagrams must:

- reflect canonical Architecture and Governance documents
- introduce **no new concepts or authority**
- be consistent across all published materials
- prefer **Mermaid or SVG** for version control and diffability
- avoid agentic, anthropomorphic, or autonomous imagery

If a diagram conflicts with text, **canonical text wins**.

---

## Diagram Inventory Overview

| ID | Diagram Name | Section | Mandatory |
|----|--------------|---------|-----------|
| D1 | System Positioning Diagram | Executive Summary | Recommended |
| D2 | L1–L4 Architecture Stack | System Architecture | Mandatory |
| D3 | Metacognition Without Agency Flow | Metacognition Section | Mandatory |
| D4 | Governance & Change Control Loop | Governance Section | Mandatory |
| D5 | Experiment Lifecycle | Experimental Framework | Mandatory |
| D6 | Evidence Flow & Auditability | Results / Evidence | Optional |
| D7 | Scope Boundary Diagram | Limitations & Boundaries | Recommended |

---

## D1 — System Positioning Diagram

**Placement:** Executive Summary  

**Purpose:**  
Show where TM 3.0 sits relative to:
- foundation models
- applications
- users and operators

**Must Show:**
- TM 3.0 as a meta-layer
- no direct execution authority
- no model ownership

**Must NOT Show:**
- autonomous loops
- direct control arrows into models

**Style:** Simple layered block diagram

---

## D2 — L1–L4 Architecture Stack (Mandatory)

**Placement:** Section 4 — System Architecture (L1–L4)  

**Purpose:**  
Communicate strict separation of responsibilities.

**Must Show:**
- clear vertical layering (L1 → L4)
- authority boundaries
- one-way constraints where applicable

**Must NOT Show:**
- feedback loops implying self-modification
- shared memory across layers

**Style:** Vertical stack diagram

---

## D3 — Metacognition Without Agency Flow (Mandatory)

**Placement:** Section 5 — Metacognition Without Agency  

**Purpose:**  
Explain how observation and comparison occur without agency.

**Must Show:**
- reasoning execution
- observation
- comparison across runs
- governance gate

**Must NOT Show:**
- goal formation
- intent symbols
- self-directed loops

**Style:** Linear flow with gated feedback

---

## D4 — Governance & Change Control Loop (Mandatory)

**Placement:** Section 6 — Governance and Safety Model  

**Purpose:**  
Demonstrate how changes are proposed, reviewed, approved, or rejected.

**Must Show:**
- change request
- review thresholds
- approval / rejection
- rollback path

**Must NOT Show:**
- automatic deployment
- silent changes

**Style:** Controlled loop with decision nodes

---

## D5 — Experiment Lifecycle (Mandatory)

**Placement:** Section 7 — Experimental Framework  

**Purpose:**  
Explain how learning occurs through experiments only.

**Must Show:**
- hypothesis
- experiment registration
- execution
- evaluation
- evidence storage

**Must NOT Show:**
- direct system modification
- learning without evaluation

**Style:** Pipeline diagram

---

## D6 — Evidence Flow & Auditability (Optional)

**Placement:** Section 8 — Results and Evidence  

**Purpose:**  
Highlight traceability and audit readiness.

**Must Show:**
- logs
- metrics
- experiment IDs
- review artifacts

**Must NOT Show:**
- opaque data sinks

**Style:** Data flow diagram

---

## D7 — Scope Boundary Diagram (Recommended)

**Placement:** Section 8 or 9 — Limitations & Boundaries  

**Purpose:**  
Visually reinforce what TM 3.0 explicitly excludes.

**Must Show:**
- clear boundary line
- excluded areas (AGI, agents, training)

**Must NOT Show:**
- roadmap arrows crossing boundary

**Style:** Boundary / exclusion diagram

---

## Diagram Count Guidance

- Minimum viable whitepaper: **4 diagrams (D2–D5)**
- Recommended full whitepaper: **6–7 diagrams**
- Grant variant may reuse identical diagrams

---

## Reuse and Consistency Rules

- Diagrams must be reused across:
  - whitepaper
  - grant submissions
  - presentations
- Visual consistency > artistic variety
- Any diagram change requires review against canonical documents

---

## Final Principle

> **If a diagram makes the system look more powerful than it is, it is wrong.**

Diagrams must reduce misunderstanding — never amplify hype.
