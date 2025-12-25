# runtime/ — L1 Execution Spine (Stateless + Auditable)

This module implements the minimal L1 runtime:
- Stateless execution (no memory)
- No learning, no self-revision
- Replaceable model adapter
- Append-only JSONL traces per run

Artifacts:
- runs/<run_id>/trace.jsonl  (line-delimited JSON events)
- runs/<run_id>/result.json  (final result summary)

Public API:
- runtime.runner.run(spec) -> RunResult
