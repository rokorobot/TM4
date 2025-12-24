# TM 3.0 — Minimal Runnable MVP Blueprint (Runtime)

> **Role:** Runtime / developer-facing documentation  
> **Authority Level:** Demonstration-only (non-authoritative)  
> **Scope:** How to run and inspect the MVP. Not a definition of TM 3.0.

If this document conflicts with:
- `docs/ARCHITECTURE_MAPPING.md`
- `docs/MVP_LIMITATIONS.md`
- Foundations / Architecture / Governance

→ **this document is wrong**.

---

## What You Get (Minimal but Real)

This is a **minimal, runnable** reference implementation skeleton for Thinking Machine 3.0.
It is intentionally small and boring — designed to prove **layer separation** and the **L3 observation loop**
without introducing uncontrolled autonomy, learning, or self-modification.

Included services:

- **gateway** (HTTP API) — orchestration surface only
- **l2_control** — *strategy selection and bounded planning* (not free reasoning)
- **l1_execution** — stateless execution (mock LLM + mock tool calls)
- **l3_observer** — telemetry collection and *descriptive* aggregation only
- **postgres** — evidence store (persistent, auditable)
- **adminer** — optional DB inspection UI

> This MVP does **not** implement L4. Governance is enforced externally through scope discipline,
> configuration immutability, and explicit prohibitions documented elsewhere.

---

## Quickstart

### 1) Run
```bash
docker compose up --build
```

### 2) Call the system
```bash
curl -s http://localhost:8080/run   -H 'Content-Type: application/json'   -d '{"task":"Summarize why TM3 separates L1 and L2 in one sentence."}' | jq
```

### 3) Inspect telemetry
- Gateway health: `http://localhost:8080/health`
- L3 summary (descriptive, non-controlling): `http://localhost:8083/summary`
- DB UI (Adminer): `http://localhost:8089`  
  - System: `PostgreSQL`  
  - Server: `postgres`  
  - User: `tm3`  
  - Password: `tm3`  
  - Database: `tm3`

---

## Architecture (MVP Runtime Topology)

```
Client
  -> gateway (8080)
      -> l2_control (8082)
          -> l1_execution (8081)
      -> l3_observer (8083)   (telemetry ingest + descriptive summaries)
      -> postgres
```

**Important:**  
- `gateway` orchestrates a single run lifecycle.
- `l3_observer` never issues commands to `l1_execution` or `l2_control`.
- Any influence from L3 to L2 must be **explicit, logged, and rule-based** (not automatic).

---

## Endpoints

### gateway (orchestration only)
- `POST /run` `{ "task": "..." }`
- `GET /health`

The gateway contains **no reasoning logic** and maintains **no cognitive state**.

---

### l2_control (strategy selection & bounded planning)
- `POST /reason` `{ "task": "...", "run_id": "..." }`

**Clarification:**  
`/reason` performs **selection among predefined strategies and bounded planning only**.
It does **not**:
- invent new strategies
- learn from outcomes
- persist behavioral preferences

---

### l1_execution (stateless execution)
- `POST /execute` `{ "prompt": "...", "run_id": "..." }`

L1:
- is stateless
- performs no evaluation
- stores no memory
- can be replaced without changing system meaning

---

### l3_observer (observation & evaluation)
- `POST /telemetry` `{ "run_id": "...", "signals": [...], "raw": {...} }`
- `GET /summary`

**Important constraints:**  
- Aggregation and clustering are **descriptive only**.
- L3 produces **reports**, not decisions.
- L3 provides **no silent feedback loops**.
- L3 never alters execution behavior directly.

---

## Notes / Constraints (TM3 Compliance)

- L1 is stateless and does not revise output.
- L2 is bounded and does not perform learning.
- L3 observes and summarizes only.
- No component self-modifies.
- No component initiates autonomous runs.
- Restarting the system does not create new behavior without new evidence.

If any of these appear violated, the MVP is invalid.

---

## Next Steps (Explicitly Out of Scope)

- Implement L4 governance plane (approval gates + immutable audit ledger).
- Replace mock LLM in L1 with real provider adapter.
- Replace descriptive L3 summaries with evaluation-suite–driven evidence.

These are **future steps**, not current capabilities.

---

## Final Reminder

This runtime exists to show **that the architecture can run**, not to prove intelligence.

For interpretation, correctness, and limits:
- see `docs/ARCHITECTURE_MAPPING.md`
- see `docs/MVP_LIMITATIONS.md`
