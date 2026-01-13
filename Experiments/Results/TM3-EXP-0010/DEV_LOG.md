# EXP-0010 Development Log: From Bugs to Stability

This document records the iterative engineering process, bugs encountered, and fixes applied during the implementation of EXP-0010 (Tool Agency).

## Phase 1: The "Sandbox" Implementation (L1)

### Bug 1: The "Silent Print" Failure
*   **Symptom:** The customized L1 Sandbox failed with `NameError: name 'print' is not defined` inside the `exec()` scope.
*   **Root Cause:** The `__builtins__` replacement strategy passed `print` correctly in theory, but `exec` globals handling behaves differently across Python versions/environments. The restricted scope isolated the code too aggressively.
*   **Fix:** Updated `tool_sandbox.py` to robustly extract `builtins` as either a module or dictionary and verify keys before execution.

### Bug 2: Missing Libraries (`random`)
*   **Symptom:** Code utilizing `random` failed even though `random` was whitelisted.
*   **Root Cause:** The LLM-generated code assumed the environment had pre-imported libraries, whereas the Sandbox provides a clean slate for every execution.
*   **Fix:** Updated the L2->L1 prompt to explicitly require: **"ALWAYS import required modules (e.g. import math) at the start."**

### Bug 3: Windows Multiprocessing Recursive Spawn
*   **Symptom:** `verify_tm3_security.py` crashed with `RuntimeError` regarding standard protection.
*   **Root Cause:** Windows lacks `fork()`. Without `if __name__ == '__main__':` guards in the debugging scripts, the sandbox logic triggered an infinite process spawn loop.
*   **Fix:** Ensured all entry points use proper main guards.

---

## Phase 2: The "Cognitive Dissonance" Problem (L2)

### Bug 4: Hallucination Despite Tool Usage
*   **Symptom:** In `MATH-010`, the Tool correctly calculated `45155886`. The trace showed this result. However, the L2 model's final synthesis ignored the tool and output `45467086` (a hallucination derived from its internal Chain-of-Thought).
*   **Analysis:** The model trusted its own (flawed) internal reasoning over the external tool observation. This is a known LLM failure mode.
*   **Attempted Fix 1 (Prompting):** Added a "TOOL AUTHORITY" instruction to the prompt: *"You MUST accept the tool result as GROUND TRUTH."*
    *   **Result:** **FAILED**. The model continued to hallucinate in the final answer step.

---

## Phase 3: The "L3 Enforcer" (Architecture Upgrade)

### Bug 5: L3 False Negative (The "Log Reader" Bug)
*   **Symptom:** L3 Metacognitive Observer "Passed" the hallucinated result.
*   **Root Cause:** L3 scanned the *entire* output text for the tool result. Since the output text *included* the execution log (e.g., `[Step 2]: Output: 45155886`), L3 found the number and marked it as "Present", failing to notice the *Answer* (Step 4) contained a different number.
*   **Fix:** Implemented a **"Repetition Heuristic"** in `metacognitive_observer.py`.
    *   **Logic:** The tool result must appear at least **twice** in the output: once in the log (history) and once in the confirmation/answer.
    *   **Result:** **SUCCESS**. L3 correctly triggered `l3_metacognitive_override` for `MATH-010`.

## Final Status
The system now handles tool execution robustly:
1.  **L1** executes safely.
2.  **L4** blocks exploits.
3.  **L2** generates code (with imports).
4.  **L3** forces L2 to use the result if it tries to hallucinate.

## Phase 4: Polish & Resilience (Post-Experiment)

### Bug 6: Tool Under-Utilization
*   **Symptom:** In Batch Testing, many Logic cases (e.g. `MATH-009` "Area of Circle") fell back to standard LLM reasoning because they lacked the keyword "Calculate". This led to lower confidence (even if the LLM got it right).
*   **Root Cause:** The `Planner` heuristic was too conservative (`["calculate", "solve", "math"]`).
*   **Fix:** Expanded the keyword list to include domain-specific terms: `area`, `volume`, `sum`, `average`, `prime`, `gcd`, `factorial`.

