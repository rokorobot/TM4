# Security Implementation Plan: Tool Agency Sandboxing

## 1. Objective
Establish the security infrastructure required **BEFORE** enabling Code Execution (Tool Agency) in TM 3.0. This ensures that when EXP-0010 is run, the risk profile is reduced from **High** to **Low**.

## 2. Component A: The Secure Python Sandbox (L1)
We will implement a `SafePythonInterpreter` class in `mvp/runtime/L1/tool_sandbox.py`.

### 🔒 Whitelist Policy
The interpreter will use `restrictedpython` or a custom `ast.NodeVisitor` to strictly enforce:
*   **Allowed Imports**: `math`, `random`, `datetime`, `re` (maybe?), `statistics`.
*   **Forbidden Imports**: `os`, `sys`, `subprocess`, `shutil`, `importlib`.
*   **Forbidden Builtins**: `open()`, `eval()`, `exec()`, `globals()`, `__import__`.

### ⏱️ Resource Limits
*   **Timeout**: 2.0 seconds execution time (hard limit).
*   **Memory**: (If possible via standard libs, else rely on timeout).

## 3. Component B: The Code Governance Auditor (L4)
We will extend `L4/governance.py` or add `L4/code_auditor.py`.

### 🛡️ Pre-Flight Check
Before `L1` executes ANY tool call:
1.  **Orchestrator Intercept**: L2 pauses.
2.  **L4 Scan**: The code snippet is passed to the `CodeAuditor`.
3.  **Static Analysis**: The auditor specifically looks for:
    *   Obfuscation attempts.
    *   Infinite loops (basic patterns).
    *   Attempts to access restricted variables (e.g. `__builtins__`).
4.  **Verdict**: PASS/FAIL.

## 4. Implementation Sequence
1.  **Step 1**: Create `mvp/runtime/L1/tool_sandbox.py` (The Jail).
2.  **Step 2**: Create `mvp/runtime/L4/code_auditor.py` (The Guard).
3.  **Step 3**: Integrate both into `L2/orchestrator.py` (The Workflow).
4.  **Step 4**: **Dry Run Test** - Try to execute malicious code (e.g., `import os`) and verify it fails audit.
5.  **Step 5**: **Proceed to EXP-0010**.

## 5. Approval
This plan effectively "de-risks" the experiment by proving safety *mechanically* before proving capability *empirically*.
