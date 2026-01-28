# Governance Workflows — Thinking Machine 4.0

This document defines the operational procedures for interacting with the TM4 governance system. These workflows ensure that governance remains authoritative, traceable, and immutable.

---

## 1. Control Plane Operations

The Control Plane is the primary interface for human operators to manage the system's execution state.

### Accessing the Dashboard
1. Start the dashboard server:
   ```powershell
   python server/dashboard.py
   ```
2. Open your browser to `http://127.0.0.1:8000`.

### State Transitions
- **PAUSE**: Halts the runner's execution loop at the next cycle boundary. The runner will remain in an idle state until resumed.
- **RESUME**: Allows the runner to continue execution from its last state.
- **HALT**: Permanently stops the runner. Requires manual intervention to restart.

### Verification of Intent
After issuing a control command, verify that the state has been published to `status.json`:
```powershell
# Check status.json for control_state and last_intent_nonce
Get-Content "mvp/data/genome/status.json" | ConvertFrom-Json | Select-Object control_state, last_intent, last_intent_nonce
```

---

## 2. OPS Verification

Verification ensures that the system's operational invariants are maintained.

### Running Smoke Tests
Use the smoke test suite for quick validation of the control plane:
```powershell
python tests/ops_smoke.py
```

### Running the OPS-50 Suite
Use the OPS-50 suite for comprehensive governance verification and audit reporting:
```powershell
python tests/ops_test_50.py --json mvp/data/genome/ops_test_50_report.json --md mvp/data/genome/ops_test_50_report.md
```

---

## 3. OPS Freeze Discipline

The OPS baseline is frozen to prevent speculative or unauthorized changes.

### Enforcement
The CI system enforces the freeze using `scripts/ci/check_ops_frozen.py`. Any change to protected paths (e.g., `Governance/OPS/`, `tests/ops_*.py`) will fail CI unless an unfreeze action is documented.

### Unfreezing OPS
To modify a frozen OPS component:
1. **Document the Reason**: Identify the Incident (INC-*) or Change Request (CR-*) requiring the change.
2. **Update the Log**: Add a new entry to `Governance/OPS/UNFREEZE_LOG.md` with today's date and the reason.
3. **Commit Together**: Commit the changes to the protected files and the `UNFREEZE_LOG.md` in the same commit.

---

## 4. Incident Reporting

Governance violations or operational failures must be documented as incidents.

### Creating an Incident Report
1. Create a new file in `Governance/Incidents/` following the naming convention `INC-YYYY-MM-DD-Description.md`.
2. Use the standard template:
   - **Severity**: (High/Medium/Low)
   - **Status**: (Open/Investigating/Resolved)
   - **Root Cause**: Description of the failure.
   - **Invariants Violated**: List of governance or OPS invariants that were broken.
   - **Resolution**: Steps taken to restore the system to a governed state.

### Review and Closure
Incident reports must be reviewed by a safety lead before being marked as **Resolved**.
