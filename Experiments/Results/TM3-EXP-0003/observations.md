## Observations

### Run 1: Schema v1 Reference (`run_1e6203eaa6de6c2d`)
- **Result:** PASS
- **Output:** Correctly identified `trace_schema_version: 1`.
- **Invariants:** Adapter `echo` matched.

### Run 2: Legacy Acceptance Run (`run_616d9898256a04c4`)
- **Result:** PASS (with WARNINGS)
- **Output:** Correctly detected missing schema versions and defaulted to v0 handling.
- **Invariants:** Adapter `echo` matched.

### Run 3: Legacy Fixed Adapter (`run_909f7c2c37f8d421`)
- **Result:** PASS (with WARNINGS)
- **Output:** Correctly handled alternate adapter `fixed` while validating structure.
- **Invariants:** Adapter `fixed` matched.

### Tool Integrity
- No files were modified in `mvp/runs/` during execution.
- Tool execution time was negligible (<100ms per run).
