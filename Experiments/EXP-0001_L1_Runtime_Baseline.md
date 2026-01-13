# EXP-0001 — L1 Runtime Baseline Execution

## Experiment Type
Baseline validation experiment

---

## Objective
To validate that the TM3 **L1 Execution Runtime** operates in a manner that is:

- stateless
- deterministic
- auditable
- free of learning or self-modification
- compliant with L1 architectural constraints

This experiment establishes the **baseline behavior** against which all future executions and higher-layer experiments will be compared.

---

## Scope
- Layer under test: **L1 (Execution Layer)**
- Components:
  - `mvp/runtime/`
  - `mvp/scripts/`
  - Docker-based execution environment
- Explicitly out of scope:
  - learning
  - memory across runs
  - strategy selection
  - autonomous decision-making

---

## Hypothesis
If the L1 runtime is implemented correctly, then:

1. A single execution will complete successfully.
2. Execution will produce an immutable, append-only trace.
3. The trace will contain exactly three events, in strict order:
   - `run_started`
   - `model_called`
   - `run_completed`
4. No additional events or adaptive behavior will occur.
5. Artifacts will persist on the host filesystem.

---

## Methodology

### Execution Environment
- Python: 3.11
- Containerization: Docker (local)
- Adapter: `echo` (deterministic stub)
- External dependencies: none

### Execution Command
```bash
docker run --rm -v "<host>/mvp/runs:/app/runs" tm3-mvp \
  python -m scripts.run_once --prompt "First governed TM3 run"
