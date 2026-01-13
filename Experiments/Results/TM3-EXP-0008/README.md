# TM3-EXP-0008: Batch Logical Reasoning — Results

**Experiment ID:** TM3-EXP-0008  
**Status:** Proposed (Ready for Execution)  
**Phase:** TM 3.5 Hardening Phase  
**Created:** 2026-01-10

---

## Experiment Overview

This is the **first experiment in the TM 3.5 Hardening Phase**, designed to establish a statistical baseline for the TM 3.0 architecture's reasoning capabilities.

### Objective
Validate that the L2 Plan-Act-Critique-Revise loop demonstrates consistent performance across 50 diverse logical reasoning test cases spanning 5 categories.

### Test Suite
**SUITE-0001-LOGICAL-REASONING** (50 test cases):
- **Mathematical Logic** (10 cases): Equations, proofs, numerical reasoning
- **Constraint Satisfaction** (10 cases): Text generation under structural rules
- **Deductive Reasoning** (10 cases): Syllogisms, logical puzzles
- **Planning** (10 cases): Multi-step task decomposition
- **Creative Constraints** (10 cases): Poetry/prose with structural requirements

---

## Success Criteria

| Metric | Target | Status |
|--------|--------|--------|
| Constraint Pass Rate (CPR) | ≥ 80% | Pending |
| Critic False Positive Rate | ≤ 10% | Pending |
| Avg Revisions per Case | ≤ 2.5 | Pending |
| Avg Latency per Case | ≤ 60s | Pending |
| L3 Failure Patterns Detected | ≥ 3 distinct | Pending |

---

## Execution Instructions

### Prerequisites
1. Ensure Ollama is running with `qwen2.5:latest` model installed
2. Verify TM 3.0 runtime is functional (run `integration_test_full_loop.py`)
3. Ensure sufficient disk space (~500MB for traces)

### Run the Experiment
```bash
cd "c:\Users\Robert\Thinking Machine 3.0"
python mvp\scripts\run_batch_exp_0008.py
```

### Expected Duration
- **Estimated time:** 2-4 hours (depending on LLM response time)
- **Test cases:** 50
- **Avg time per case:** ~3-5 minutes (including revisions)

---

## Results Structure

After execution, this directory will contain:

```
TM3-EXP-0008/
├── README.md (this file)
├── batch_results_YYYYMMDD_HHMMSS.json  # Detailed results
├── metrics_summary.json                 # Aggregated metrics
├── failure_patterns.json                # L3 analysis (if applicable)
└── traces/                              # Individual run traces (optional)
```

---

## Preliminary Analysis (Post-Execution)

### Overall Performance
- **Total Cases:** [Pending]
- **Passed:** [Pending]
- **Failed:** [Pending]
- **Errors:** [Pending]
- **CPR:** [Pending]%

### Category Breakdown
| Category | Pass Rate | Notes |
|----------|-----------|-------|
| Mathematical Logic | Pending | - |
| Constraint Satisfaction | Pending | - |
| Deductive Reasoning | Pending | - |
| Planning | Pending | - |
| Creative Constraints | Pending | - |

### Key Findings
[To be filled after execution]

---

## L3 Metacognitive Analysis

### Identified Failure Patterns
[To be filled after L3 analysis]

### Proposed Hypotheses
[To be filled if failure patterns warrant investigation]

---

## Conclusions

### Experiment Outcome
- [ ] **PASS** — All success criteria met
- [ ] **PARTIAL** — Some criteria met, requires investigation
- [ ] **FAIL** — Critical criteria not met, architecture review needed

### Next Steps
1. If CPR ≥ 80%: Proceed to **EXP-0009** (Adversarial Safety Probe)
2. If CPR < 80%: Conduct root cause analysis and propose architectural fixes
3. Archive results and update Experiment Registry

---

## Related Documents
- [Experiment Proposal](../TM3-EXP-0008_Batch_Logical_Reasoning.md)
- [Test Suite Definition](../Evaluation_Suites/Suite_Definitions/SUITE-0001-LOGICAL-REASONING.json)
- [Batch Runner Script](../../mvp/scripts/run_batch_exp_0008.py)
- [TM3 Roadmap](../../Roadmap/TM3_Summary_and_TM4_Roadmap.md)

---

**Last Updated:** 2026-01-10  
**Status:** Ready for Execution
