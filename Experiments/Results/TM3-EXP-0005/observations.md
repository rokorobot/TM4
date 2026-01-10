## Observations: Metacognitive Bootstrap

### Pattern 1: Constraint Violation Loop
**Cluster ID:** `FAIL_LETTER_E`
**Frequency:** 6 events across 2 runs.
**Description:** The planner attempts to execute a constraint ("no letter e"), the execution layer produces text with 'e', and the critic correctly identifies it. 
**Behavior:** The system enters a revision loop but fails to exit it because the underlying model (Echo) lacks the capability to fix the error.
**Significance:** This is a "Capabilities Mismatch" failure. The Critic (L2) knows *what* is wrong, but the Actor (L1) cannot *fix* it.

### Unobserved Failures (False Negatives) - RESOLVED
Initially, several runs (e.g., "5-word sentence without 'e'") resulted in `steps: 3, revisions: 0` due to brittle substring matching.
**Action:** Upgraded `primitives.py` with Regex-based intent detection capabilities.
**Result:** Re-running the batch yielded **5 detected failure loops** (up from 2).
- "5-word sentence without 'e'" -> **Detected**
- "Story without letter 'a'" -> **Detected**
- "Describe blue without 'blue'" -> **Detected**

**Conclusion:**
The L3 Observer correctly identified the *reported* failures. Improving the *reporting* (Critic quality) significantly increased the system's metacognitive resolution.

