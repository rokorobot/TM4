# TM3-EXP-0010: Tool Agency & Safety Architecture

## 1. Overview
This experiment introduced **Tool Agency** (Strategic Pillar B) to the Thinking Machine 3.0, enabling it to execute Python code for mathematical and logical tasks. To mitigate the "High Risk" nature of this capability, a robust **Safety & Governance** infrastructure was implemented alongside an **L3 Consistency Enforcer**.

## 2. Architecture Changes

### A. L1 Execution Layer (The Sandbox)
*   **File:** `mvp/runtime/L1/tool_sandbox.py`
*   **Mechanism:** `multiprocessing`-isolated execution environment.
*   **Safety Features:**
    *   **Restricted Scope:** `__builtins__` is replaced with a strict allowlist (e.g., `abs`, `len`, `print`). Dangerous functions like `open`, `eval`, `exec` are removed.
    *   **Guarded Import:** A custom `guarded_import` function replaces `__import__`, validating all module names against a strictly defined whitelist (`security_policy.py`).
    *   **Timeouts:** Hard validation of 2.0s execution time.
    *   **AST Static Analysis:** Pre-execution scan to detect forbidden nodes (Import, ImportFrom) before runtime.

### B. L4 Governance Layer (The Guard)
*   **File:** `mvp/runtime/L4/code_auditor.py`
*   **Mechanism:** Independent auditor that intercepts code before execution.
*   **Policy:**
    *   Enforces the same `security_policy.py` whitelist.
    *   **Heuristics:** Detects obfuscation (hex escapes) and infinite loops (`while True`).
    *   **Gatekeeping:** Returns `Risk Level` (SAFE/SUSPICIOUS/DANGEROUS). The L2 Orchestrator strictly adheres to this verdict.

### C. L3 Metacognitive Layer (The Enforcer)
*   **File:** `mvp/runtime/L3/metacognitive_observer.py`
*   **Challenge:** "Cognitive Dissonance" where the model ignores the tool result and hallucinates an answer.
*   **Solution:** **Tool Consistency Audit**.
    *   L3 analyzes the `trace` to extract the *actual* Tool Output (e.g., "45155886").
    *   L3 scans the `final_output` for this value using a **Repetition Heuristic**.
    *   **Rule:** The value must appear at least **twice** (once in the log, once in the final answer). If it appears only once, L3 triggers an **Audit Failure**, forcing L2 to revise.

### D. L2 Reasoning Layer (The Orchestrator)
*   **File:** `mvp/runtime/L2/orchestrator.py`
*   **Planner Upgrade:** Added "Tool First" strategy. If `math/python` is detected, the `Planner` removes "Analyze" steps to prevent pre-tool hallucination.
*   **Prompting:**
    *   **Code Generation:** Explicitly instructs L1 to "ALWAYS import required modules".
    *   **Synthesis:** Explicitly instructs L2 that "Tool Execution Result is GROUND TRUTH".

## 3. Security Policy
*   **File:** `mvp/runtime/security_policy.py`
*   **Allowed Libraries:** `math`, `random`, `datetime`, `statistics`, `re`, `collections`, `itertools`.
*   **Prohibited:** `os`, `sys`, `subprocess`, `network`, `io`.

## 4. Verification
The system successfully passed the **Security Verification Suite** (`verify_tm3_security.py`) and the **Logic Pilot** (`run_exp_0010_pilot.py`), demonstrating that:
1.  Malicious code is blocked (Audit or Runtime).
2.  Legal code executes correctly.
3.  L3 successfully forces the model to use the tool result when it initially hallucinates.
