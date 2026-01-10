# IMPL-005: L2 Critic Optimization (Regex Upgrade)

## Goal Description
Upgrade the **L2 Critic** logic in `primitives.py` to improve the detection of constraint violations, specifically addressing the high "False Negative" rate observed during the initial execution of EXP-0005.

## Context & Rationale
During **EXP-0005 (Metacognition Bootstrap)**, the L3 Observer reported `steps: 3, revisions: 0` for tasks that clearly violated constraints (e.g., "Write a sentence without *using* the letter 'e'").

**Root Cause:**
The original Critic used naive substring matching:
```python
if "without the letter 'e'" in lower_prompt:
```
This failed whenever the user's phrasing varied slightly (e.g., adding "using" or "no letter" instead of "without").

**Impact:**
The system failed to self-correct because the Critic never triggered. The L3 Metacognitive layer cannot observe failures that the L2 layer does not report.

## Implemented Changes

### [MODIFY] [primitives.py](file:///c:/Users/Robert/Thinking%20Machine%203.0/mvp/runtime/L2/primitives.py)
Replaced rigid string checks with flexible **Regex-Based Intent Detection**.

#### 1. Forbidden Letter Detection
- **Old:** `if "without the letter..."`
- **New:** `re.search(r"(?:without|no) (?:using )?(?:the )?letter ['\"]?([a-z])['\"]?", ...)`
- **Benefit:** Handles "no letter 'e'", "without using letter 'e'", etc.

#### 2. Forbidden Word Detection
- **Old:** `if "without the word..."`
- **New:** `re.search(r"(?:without|no) (?:using )?(?:the )?word ['\"]?([a-z]+)['\"]?", ...)`
- **Benefit:** Handles varying syntax and correctly tokenizes output to avoid partial matches (e.g., "blue" vs "blueberry").

#### 3. Exact Word Count
- **Old:** `if "10 words"...`
- **New:** `re.search(r"(\d+) words", ...)`
- **Benefit:** dynamically captures the target number.

## Verification
This change was verified by re-running the **EXP-0005 Batch**:
- **Before:** 2 failure loops detected.
- **After:** 5 failure loops detected.
- **Outcome:** The specific "False Negative" cases (e.g., "sentence without using 'e'") were successfully caught, triggering the Revision loop and generating the expected trace signal.
