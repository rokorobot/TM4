# TM3-EXP-0003 — L3 Read-Only Trace Observer Results

## Hypothesis
L3 can inspect L1 artifacts without writing or mutating state, detecting schema versions and invariants correctly.

## Success Criteria
- Tool runs against valid traces without error.
- Tool correctly identifies "v0" legacy traces vs "v1" traces.
- Tool performs no writes to the run directory.
- Tool exit codes allow for CI/CD integration.

## Failure Criteria
- Tool crashes on valid inputs.
- Tool modifies artifacts.
- Tool provides false positives on valid legacy traces.
