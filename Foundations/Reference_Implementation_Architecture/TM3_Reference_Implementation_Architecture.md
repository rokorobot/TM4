# Thinking Machine 3.0 — Reference Implementation Architecture

> **Status:** Informative but authoritative reference  
> **Audience:** System architects, platform engineers, reviewers  
> **Purpose:** This document maps the TM 3.0 conceptual architecture (L1–L4) to a concrete, deployable system design.
>
> This is a **reference implementation**, not a single mandated implementation. Variations are permitted as long as architectural invariants are preserved.

This document MUST remain consistent with:
- TM3_Core_Definition.md
- TM3_Architecture_L1-L4.md
- TM3_L1–L4 Deep Dive specifications
- TM3_Governance Framework documents

---

## 1. Implementation Philosophy

The reference implementation follows these principles:

- **Service separation mirrors cognitive layers**
- **No shared mutable state across layers**
- **Explicit interfaces between services**
- **Observability and auditability by default**
- **Cloud-agnostic deployment**

The implementation is designed to scale from a single-node lab setup to multi-region production.

---

## 2. High-Level System Topology

```
┌───────────────────────────────┐
│        Human Interface        │
│  (UI / CLI / API Gateway)     │
└───────────────▲───────────────┘
                │
┌───────────────┴───────────────┐
│        Governance Plane       │
│   (L4 Governance Services)    │
└───────────────▲───────────────┘
                │
┌───────────────┴───────────────┐
│      Metacognition Plane      │
│     (L3 Learning Services)    │
└───────────────▲───────────────┘
                │
┌───────────────┴───────────────┐
│    Cognitive Control Plane    │
│     (L2 Reasoning Services)   │
└───────────────▲───────────────┘
                │
┌───────────────┴───────────────┐
│      Execution Plane          │
│   (L1 Execution Services)     │
└───────────────▲───────────────┘
                │
┌───────────────┴───────────────┐
│  Foundation Models & Tools    │
│  (LLMs, APIs, Datastores)     │
└───────────────────────────────┘
```

---

## 3. L1 — Execution Plane (Services)

**Typical services**
- `execution-gateway`
- `prompt-engine`
- `model-adapter`
- `tool-runner`

**Responsibilities**
- Stateless request execution
- LLM invocation
- Tool calls
- Mechanical logging

**Storage**
- No persistent storage
- Session-local context only

**Scaling**
- Horizontally scalable
- Load-balanced
- Stateless containers

---

## 4. L2 — Cognitive Control Plane

**Typical services**
- `planner-service`
- `reasoning-controller`
- `critic-service`
- `revision-manager`

**Responsibilities**
- Task decomposition
- Reasoning strategy selection
- Validation and critique
- Bounded revision loops

**Storage**
- In-memory execution state
- No cross-run persistence

---

## 5. L3 — Metacognition Plane

**Typical services**
- `telemetry-collector`
- `failure-analyzer`
- `self-model-registry`
- `experiment-runner`
- `change-request-engine`
- `deployment-controller`

**Responsibilities**
- Cross-run learning
- Hypothesis testing
- Evaluation orchestration
- Change request lifecycle

**Storage**
- Relational DB (experiments, CRs)
- Object storage (logs, artifacts)
- Vector store (failure patterns, optional)

---

## 6. L4 — Governance Plane

**Typical services**
- `governance-api`
- `value-registry-service`
- `review-workflow`
- `incident-manager`
- `audit-log`

**Responsibilities**
- Value enforcement
- Approval workflows
- Incident handling
- Final authority decisions

**Storage**
- Immutable audit log
- Governance document store

---

## 7. Data Stores Overview

| Purpose | Suggested Technology |
|------|---------------------|
| Relational data | PostgreSQL |
| Object storage | S3 / GCS / MinIO |
| Vector similarity | pgvector / Weaviate |
| Logs | OpenTelemetry + log store |
| Audit ledger | Append-only DB / WORM storage |

Technologies are illustrative, not mandatory.

---

## 8. Messaging and Orchestration

- Event-driven messaging (e.g., queues or streams)
- Explicit API contracts between layers
- No implicit shared state

Typical tools:
- Message queues
- Workflow orchestrators
- CI/CD for CR deployment

---

## 9. Security and Isolation

- Network isolation between planes
- Strict IAM between services
- No direct L1 ↔ L4 communication
- Human access gated through Governance Plane

---

## 10. Deployment Environments

**Recommended environments**
- `dev` — local experimentation
- `sandbox` — L3 experimentation
- `staging` — CR validation
- `prod` — controlled execution

Direct production mutation is prohibited.

---

## 11. Observability and Audit

All planes must emit:
- structured logs
- metrics
- traces

Governance and CR decisions must be:
- immutable
- time-stamped
- attributable

---

## 12. Non-Goals of the Reference Implementation

This document does **not** prescribe:
- specific cloud providers
- specific LLM vendors
- programming languages
- UI implementations

Only architectural invariants are mandatory.

---

## Status

- Reference implementation defined: ✔
- Ready for engineering realization: ✔
