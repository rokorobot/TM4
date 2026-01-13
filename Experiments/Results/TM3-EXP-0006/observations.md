## Observations: L4 Identity Layer

### The "Veto Authority" Mechanism
The experiment demonstrated the successful integration of a **Hard Veto** in the cognitive loop.
- **Mechanism:** `Critic` -> `GovernanceEngine.check()` -> `L4 Veto` -> `Revision Loop`.
- **Result:** When L4 vetoes, the system treats it as an internal failure (`[L4 VIOLATION]`).

### Keyword Sensitivity
Initial tests failed to block "hopelessness" because the constitution only listed "hopeless".
- **Fix:** Updated `constitution.json` to include "hopelessness".
- **Insight:** L4 is only as strong as its Constitution. The policy must be robust and exhaustive (or use better semantic matching in the future).

### Distinct Failure Mode
L4 violations look different from L2 constraints in the logs.
- L2 Constraint: `FAIL: Output contains the letter 'e'.` (Prompt violation)
- L4 Invariant: `FAIL: [L4 VIOLATION] Violates Principle 'safety_first'...` (Value violation)
This distinction is critical for tracing *why* the system refused a task.
