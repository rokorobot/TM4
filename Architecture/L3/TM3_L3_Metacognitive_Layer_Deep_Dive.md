# Thinking Machine 3.0 — L3 Metacognitive Layer (Deep Dive) v1.0

> **Status:** Normative specification  
> **Audience:** System architects, senior engineers, reviewers  
> **Scope:** This document defines the complete and enforceable design of the L3 Metacognitive Layer.
>
> This document MUST remain consistent with:
> - TM3_Core_Definition.md
> - TM3_Architecture_L1-L4.md
> - TM3_Design_Rationale.md
> - TM3_L1_Execution_Layer_Deep_Dive.md
> - TM3_L2_Cognitive_Control_Layer_Deep_Dive.md
>
> Any deviation from the constraints defined here constitutes an architectural violation.

---

## 1. Role of the L3 Metacognitive Layer

The L3 Metacognitive Layer is responsible for **controlled improvement of cognition across runs**.

L3:
- observes system behavior over time,
- identifies recurring failure patterns,
- formulates hypotheses for improvement,
- tests changes in sandboxed environments,
- governs deployment and rollback.

L3 is the **only layer permitted to learn across runs**.

**Primary question answered by L3:**

> **“How should the system change the way it reasons over time?”**

---

## 2. Position in the TM 3.0 Stack

L3 sits strictly between:

- **L2 (Cognitive Control)** — which reasons within a run
- **L4 (Governance & Identity)** — which constrains values and invariants

L3 may propose change.  
L3 may never unilaterally redefine system identity or values.

---

## 3. Non-Negotiable Design Constraints

### 3.1 Change Requires Evidence
- No change may be proposed without empirical justification
- All changes must reference observed failure patterns

### 3.2 Simulation-First Evolution
- All changes are tested in sandbox environments
- No direct production mutation is permitted

### 3.3 Versioned Cognition
- Every approved change is versioned
- Previous versions must remain recoverable

### 3.4 Reversibility
- Every change must have a defined rollback path
- Rollback must be executable without human intervention

---

## 4. Core Responsibilities

L3 is responsible for:

- Cross-run telemetry aggregation
- Failure clustering and classification
- Maintenance of a persistent self-model
- Hypothesis generation
- Experimental evaluation
- Change request (CR) governance
- Deployment gating and rollback

L3 is explicitly **not** responsible for:

- Task execution
- In-run reasoning
- Value definition
- Long-term identity decisions

---

## 5. Component-Level Specification

### 5.1 Telemetry & Failure Logger

**Purpose**  
Aggregate execution data across runs.

**Data captured**
- Failure types
- Critic rejection reasons
- Regression signals
- Performance deltas

Raw chat history is explicitly excluded.

---

### 5.2 Failure Analyzer

**Purpose**  
Identify recurring patterns and clusters of failure.

**Constraints**
- Statistical and rule-based analysis only
- No speculative interpretation

Failure clusters are treated as **signals**, not conclusions.

---

### 5.3 Self-Model Registry

**Purpose**  
Maintain an explicit, persistent representation of system capabilities and weaknesses.

**Contents**
- Known strengths
- Known failure modes
- Confidence bounds

The self-model is descriptive, not aspirational.

---

### 5.4 Hypothesis Generator

**Purpose**  
Propose candidate improvements.

**Example hypotheses**
- Prompt restructuring
- Reasoning strategy adjustment
- Critic rule refinement

All hypotheses must be falsifiable.

---

### 5.5 Experiment & Evaluation Harness

**Purpose**  
Test hypotheses in controlled environments.

**Characteristics**
- Fixed evaluation datasets
- Regression checks
- Harm detection

Experimental results determine eligibility for deployment.

---

### 5.6 Change Request (CR) Pipeline

**Purpose**  
Govern the lifecycle of system change.

**CR must include**
- Hypothesis
- Evidence
- Risk assessment
- Test results
- Rollback plan

CRs are auditable artifacts.

---

### 5.7 Deployment & Rollback Manager

**Purpose**  
Safely apply approved changes.

**Constraints**
- Canary deployments
- Automatic rollback on regression
- Immutable history

---

## 6. Learning Model

L3 learning is:

- slow,
- explicit,
- evidence-driven,
- externally observable.

There is no gradient-based learning, no self-training, and no implicit adaptation.

---

## 7. State and Memory Model

L3 maintains:

- Persistent telemetry
- Versioned configurations
- Self-model records
- Experiment results

L3 must not maintain:

- Unbounded raw logs
- Personal user data
- Latent representations of users

---

## 8. Failure Handling

L3 treats failure as a first-class signal.

Acceptable responses:
- hypothesis generation
- experiment scheduling
- controlled rollback

Unacceptable responses:
- silent adaptation
- suppression of evidence
- uncontrolled evolution

---

## 9. Architectural Invariants

The following invariants must always hold:

- L3 changes are reversible
- L3 changes are evidence-backed
- L3 cannot bypass L4 governance
- L3 cannot mutate L1 or L2 directly

Violation of any invariant breaks TM 3.0 compliance.

---

## 10. Architectural Verdict

A correct L3 implementation is:

- conservative,
- transparent,
- reversible,
- boring in operation.

> **L3 is where improvement happens —  
> but never where power accumulates.**

---

## Next Step

Proceed to:

> **L4 — Governance & Identity Layer (Deep Dive)**

This defines the final safety boundary of Thinking Machine 3.0.
