# TM3_Minimal_Runnable_MVP_Blueprint  
## Minimal Runnable MVP — Execution Guide & Success Criteria

> **Authority Level:** Demonstration-only (non-authoritative)  
> **Applies to:** `mvp/TM3_Minimal_Runnable_MVP_Blueprint/`  
> **Purpose:** Provide concrete run instructions and explicit success criteria for the TM 3.0 Minimal Runnable MVP.

If any behavior described here conflicts with canonical documents in **Foundations/**, **Architecture/**, **Governance/**, or **Experiments/**, this document is wrong.

---

## 1. What This MVP Is For

This MVP exists to demonstrate **one complete, governed metacognitive loop**:

1. Execute a task using a predefined reasoning strategy  
2. Observe and evaluate the result  
3. Persist evidence across runs  
4. Bias the next run based on explicit evaluation data  

Nothing more.

---

## 2. What This MVP Is NOT

This MVP is **not**:

- a production system  
- an autonomous agent  
- a learning system  
- a self-modifying system  
- a claim of intelligence  

Any appearance of autonomy or learning indicates a violation of scope.

---

## 3. Prerequisites

### Required
- Docker (v24+ recommended)
- Docker Compose (v2+)
- Access to at least one external LLM API (OpenAI, Gemini, Claude, etc.)

### Not Required
- GPUs
- Kubernetes
- Model training infrastructure

---

## 4. Configuration

1. Copy the environment template:
   ```bash
   cp .env.example .env
   ```

2. Populate required variables in `.env`:
   - `LLM_PROVIDER`
   - `LLM_API_KEY`
   - `MODEL_NAME`

3. Review (do not modify lightly):
   - temperature limits
   - max token bounds
   - experiment identifiers

> Configuration must never encode decisions or learning logic.

---

## 5. Running the MVP

From the root of `TM3_Minimal_Runnable_MVP_Blueprint/`:

```bash
docker compose up --build
```

This starts the following services:
- `gateway`
- `l1_execution`
- `l2_control`
- `l3_observer`
- local persistence (database)

---

## 6. Executing a Run

Trigger a run via the gateway (exact interface may vary):

### Example (HTTP)
```bash
curl -X POST http://localhost:8080/run   -H "Content-Type: application/json"   -d '{
    "task_id": "TASK-001"
  }'
```

### Example (CLI wrapper, if provided)
```bash
./run.sh TASK-001
```

Each invocation constitutes **one bounded experiment run**.

---

## 7. What Happens During a Run

1. **Gateway**
   - receives task request
   - initiates a single run lifecycle

2. **L2 — Cognitive Control**
   - selects one predefined strategy
   - assembles execution plan

3. **L1 — Execution**
   - calls the configured LLM
   - returns raw output and telemetry

4. **L3 — Observer**
   - logs run artifacts
   - evaluates outputs using explicit metrics
   - stores results

5. **Gateway**
   - returns run result summary

All steps must be logged and traceable.

---

## 8. Inspecting Results

Evidence is persisted locally:

- run metadata
- strategy ID
- raw model output
- evaluation metrics
- timestamps and versions

Inspect via:
- database queries
- service logs
- L3-generated summaries

> If results are not inspectable after restart, the MVP has failed.

---

## 9. Success Criteria (Strict)

The MVP is considered **successful** if and only if:

### Execution
- [ ] The same task can be executed multiple times.
- [ ] Different predefined strategies are used across runs.
- [ ] L1 remains stateless between runs.

### Observation
- [ ] Each run produces persisted evidence.
- [ ] Evaluation metrics are explicit and reproducible.
- [ ] No silent feedback paths exist.

### Metacognitive Loop
- [ ] L3 produces comparative summaries across runs.
- [ ] L2 can bias strategy selection using those summaries.
- [ ] Biasing is explicit, logged, and reversible.

### Governance Alignment
- [ ] No component performs ungated learning.
- [ ] No component modifies strategies or prompts at runtime.
- [ ] Restarting the system does not create new behavior without new evidence.

If any box cannot be checked, the MVP does **not** meet its objective.

---

## 10. Common Failure Modes

The following indicate a broken MVP:

- The system appears to "decide" without logged rules.
- Strategy behavior changes without experiment boundaries.
- Results cannot be reproduced after restart.
- L3 influences execution directly.
- Gateway accumulates hidden state.

Stop and correct immediately.

---

## 11. Relationship to Experiments

This MVP is intended to support **TM3-EXP-0001 (Bootstrap Metacognition Experiment)**.

It:
- generates evidence
- does not validate conclusions
- does not register experiments itself

Experiment registration remains external.

---

## 12. Shutdown

Stop the MVP cleanly:

```bash
docker compose down
```

Persisted data remains unless explicitly removed.

---

## Final Statement

This MVP succeeds if it demonstrates:

> **Metacognitive improvement through governed comparison,  
> without autonomy, learning, or scope leakage.**

Anything more is out of scope.
