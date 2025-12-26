# Tools (Operator / Observer)

This folder contains read-only operator tooling.

## trace_observer.py
Read-only validator for MVP run artifacts.

Example:
```powershell
python .\tools\trace_observer.py --run-dir .\mvp\runs\run_616d9898256a04c4
python .\tools\trace_observer.py --run-dir .\mvp\runs\run_909f7c2c37f8d421 --json

---

## Standard Regression Check

The canonical way to validate that a TM3 MVP run still conforms to the accepted
baseline (EXP-0001 / EXP-0002) is to run the L3 trace observer and check its exit code.

### Windows PowerShell
```powershell
python .\tools\trace_observer.py --run-dir .\mvp\runs\<RUN_ID>
$LASTEXITCODE

