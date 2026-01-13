# EXP-0002 — L1 Replaceability via Second Deterministic Adapter

## Experiment Type
Architectural conformance experiment (replaceability)

---

## Objective
Demonstrate that the TM3 **L1 Execution Layer** supports interchangeable
execution engines (model adapters) without violating:

- statelessness
- determinism
- auditability
- prohibition on learning or self-modification

This experiment validates the architectural claim that L1 is *engine-agnostic*.

---

## Scope
- Layer under test: **L1 (Execution Layer)**
- Components:
  - `mvp/runtime/model_adapters/fixed_response.py`
  - `mvp/runtime/runner.py` (adapter registry)
  - `mvp/scripts/run_once.py` (adapter selection)
- Explicitly out of scope:
  - learning
  - memory persistence
  - strategy selection
  - autonomous behavior

---

## Hypothesis
If the L1 runtime is replaceable as designed, then:

1. Swapping adapters from `echo` to `fixed` will not alter control flow.
2. Execution will still complete successfully.
3. The trace schema and event ordering will remain unchanged.
4. Output will be deterministic and adapter-defined.
5. Artifacts will persist on the host filesystem.

---

## Methodology

### Execution Environment
- Python: 3.11
- Containerization: Docker (local)
- Adapter used: `fixed`
- External dependencies: none

### Execution Command (Windows PowerShell)
```powershell
docker build -t tm3-mvp -f mvp\Dockerfile mvp
docker run --rm -v "$($PWD.Path)\mvp\runs:/app/runs" tm3-mvp `
  python -m scripts.run_once --adapter fixed --prompt "Ignored by fixed adapter"
