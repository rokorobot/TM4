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

## 13. Appendix — Minimal Viable Deployment (Single-Node / Lab Setup)

> **Purpose:** Define the smallest deployable TM 3.0 system that preserves all architectural invariants while enabling real experimentation and end-to-end validation.
>
> This appendix is intended for **local labs, research prototypes, and early engineering validation** — not production use.

---

### A. Design Goals

The Minimal Viable Deployment (MVD) must:

- Preserve **L1–L4 separation by responsibility** (even if co-located)
- Avoid shared mutable state across layers
- Enable real experiment execution (L3)
- Enforce governance gates (L4), even if simplified
- Run on **a single machine** (developer laptop or lab server)

Non-goals:
- High availability
- Horizontal scaling
- Performance optimization

---

### B. Physical Topology (Single Node)

All services run on one machine, typically via Docker or local processes, but remain **logically isolated**.

```
┌───────────────────────────────────────────┐
│               Single Host                 │
│                                           │
│  ┌───────────────┐   ┌─────────────────┐ │
│  │   L4 Plane    │   │   L3 Plane      │ │
│  │ Governance    │   │ Metacognition   │ │
│  │ (low traffic) │   │ (experiments)   │ │
│  └──────▲────────┘   └──────▲──────────┘ │
│         │                     │            │
│  ┌──────┴────────┐   ┌───────┴──────────┐ │
│  │   L2 Plane    │   │   L1 Plane       │ │
│  │ Reasoning     │   │ Execution        │ │
│  │ (control)     │   │ (stateless)      │ │
│  └───────────────┘   └─────────────────┘ │
│                                           │
│  ┌─────────────────────────────────────┐ │
│  │ Shared Infrastructure (host-local) │ │
│  │ - PostgreSQL                        │ │
│  │ - Object Storage (local FS/MinIO) │ │
│  │ - Message Queue (lightweight)     │ │
│  └─────────────────────────────────────┘ │
└───────────────────────────────────────────┘
```

---

### C. Service Collapsing Rules (Allowed)

For the MVD only, the following consolidations are permitted:

- All **L1 services** may run in a single `execution-service`
- All **L2 services** may run in a single `reasoning-service`
- All **L4 services** may run in a single `governance-service`

**Hard rule:**
> No service may cross layer boundaries in responsibility, even if deployed in the same process.

---

### D. Minimal Service Set

**Required services**

| Layer | Service | Notes |
|-----|--------|------|
| L1 | execution-service | Calls LLMs, tools, logs outputs |
| L2 | reasoning-service | Planning, critique, bounded loops |
| L3 | metacognition-service | Experiments, CRs, telemetry |
| L4 | governance-service | Reviews, approvals, values |
| Infra | postgres | Experiments, CRs, governance |
| Infra | object-store | Logs, artifacts |

Optional but recommended:
- lightweight message queue (Redis, local broker)

---

### E. Data Isolation (Critical Even in Lab)

Even on a single node:

- L1 **must not write** to persistent storage
- L2 **must not persist** across runs
- L3 **owns** experimental data
- L4 **owns** governance records and audit logs

Tables and schemas should be **namespaced by layer**.

---

### F. Example Request Flow (Lab Mode)

1. User submits request via CLI or local UI
2. Request enters **L4 governance-service** (policy check)
3. Approved request forwarded to **L2 reasoning-service**
4. L2 plans execution, invokes **L1 execution-service**
5. L1 calls LLM / tools and returns results
6. L2 validates and finalizes output
7. L3 records telemetry and evaluates outcomes
8. L4 records audit event

Even in lab mode, **L4 remains the entry gate**.

---

### G. Environment Profiles

Minimal required environments:

- `lab-dev` — local developer iteration
- `lab-sandbox` — controlled experiments

Production environments are **explicitly out of scope** for MVD.

---

### H. Security Posture (Reduced but Explicit)

Allowed simplifications:
- Local-only network access
- Single admin identity

Still required:
- Auth boundaries between services
- Explicit approval flags for CRs
- Immutable append-only audit log

---

### I. Graduation Criteria (MVD → Real Deployment)

The system may graduate from MVD when:

- L3 experiments run end-to-end
- CR lifecycle is enforced
- Rollbacks are demonstrated
- Audit trail is complete
- No layer violates storage or authority rules

---

### J. Why This Appendix Matters

This appendix ensures that:

- TM 3.0 can be **built early without architectural debt**
- Researchers can experiment safely
- Engineers cannot "accidentally" collapse layers
- Governance is present from day one

A system that cannot run in minimal form cannot be trusted at scale.

---

## Status

- Reference implementation defined: ✔
- Minimal viable deployment defined: ✔

