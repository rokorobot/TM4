# Investigation Report: Constraint Satisfaction Regression (EXP-0008)

## 1. Objective
Identify the cause of the 20% drop in the Constraint Satisfaction category (60% baseline -> 40% post-L3) and restore performance.

## 2. Root Cause Analysis
The investigation revealed that the regression was **not** caused by negative interference from the Metacognitive Observer (L3), but rather by **localized instability in the Reasoning Layer (L2)** that L3 was initially blind to.

### Findings:
- **Baseline Success was Fragile**: The original 60% CPR in Constraint Satisfaction was highly dependent on L2 getting the constraints right in a single pass.
- **L3 Structural Blindness**: The initial iteration of L3 only audited structural constraints (step counts, numbering). It did not verify semantic constraints like "must be uppercase" or "must not contain the letter 'e'".
- **L2 Stochasticity**: Without L3 reinforcement, L2 occasionally failed even simple constraints (e.g., `CONST-010` uppercase sentence containing lowercase, or `CONST-002` no-e sentence containing 'e').

## 3. Solution: Semantic Metacognition
To resolve the drop, the L3 Metacognitive Observer was upgraded with **Semantic Auditing** capabilities:
- **Case Sensitivity**: L3 now explicitly checks for uppercase/lowercase requirements.
- **Forbidden Character Detection**: L3 now identifies "negative constraints" in the prompt and audits the output for forbidden characters.
- **Robust Step Detection**: Improved regex to catch "List 3 things" and other varied step-count requests.

## 4. Results (Post-Upgrade)
Following the L3 upgrade, a full 50-case batch was re-run.

| Category | Baseline (TM3.0) | Post-L3 (Initial) | Post-L3 (Hardened) | Delta (Final vs Base) |
| :--- | :--- | :--- | :--- | :--- |
| **Constraint Satisfaction** | **60.0%** | **40.0%** | **60.0%** | **0% (Restored)** |
| Planning | 20.0% | 70.0% | 70.0% | +50.0% (Breakthrough) |
| Deductive Reasoning | 70.0% | 80.0% | 80.0% | +10.0% |
| Creative Constraints | 80.0% | 80.0% | 90.0% | +10.0% |
| Mathematical Logic | 70.0% | 70.0% | 70.0% | 0% |
| **OVERALL CPR** | **60.0%** | **68.0%** | **74.0%** | **+14.0%** |

## 5. Conclusion
The 20% drop was a symptom of L2's inherent limitations. By equipping L3 with the ability to "understand" and audit the semantic constraints of the prompt, we have not only restored the baseline performance in Constraint Satisfaction but also increased the overall robustness of the system to a record **74.0% CPR**.
