# EXP-0008 Preparation Summary

**Date:** 2026-01-10  
**Status:** ✅ Ready for Execution

---

## What Was Prepared

### 1. Experiment Proposal ✅
**File:** `Experiments/TM3-EXP-0008_Batch_Logical_Reasoning.md`

Complete experiment proposal following the official template, including:
- Hypothesis: L2 demonstrates consistent reasoning at scale (N=50)
- Success criteria: CPR ≥ 80%, Avg revisions ≤ 2.5, Latency ≤ 60s
- Risk assessment: Low (read-only validation)
- Governance: L4 Awareness required

### 2. Test Suite Definition ✅
**File:** `Experiments/Evaluation_Suites/Suite_Definitions/SUITE-0001-LOGICAL-REASONING.json`

Comprehensive test suite with **50 test cases** across **5 categories**:

| Category | Cases | Example Constraints |
|----------|-------|---------------------|
| Mathematical Logic | 10 | Solve equations, verify proofs |
| Constraint Satisfaction | 10 | "No letter 'e'", exact word counts |
| Deductive Reasoning | 10 | Syllogisms, logical puzzles |
| Planning | 10 | Multi-step task decomposition |
| Creative Constraints | 10 | Haikus, rhyming couplets, acrostics |

### 3. Batch Runner Script ✅
**File:** `mvp/scripts/run_batch_exp_0008.py`

Automated execution harness that:
- Loads all 50 test cases from the suite
- Executes each through L2 Orchestrator (max 3 revisions)
- Validates outputs against constraints
- Collects metrics (CPR, revision count, latency)
- Generates detailed results report
- Saves to `Experiments/Results/TM3-EXP-0008/`

### 4. Experiment Registry Entry ✅
**File:** `Experiments/Experiment_Registry.md`

EXP-0008 officially registered with:
- Status: Proposed
- Owning Layers: L2, L3
- Risk: Low
- Start Date: 2026-01-10
- End Date: 2026-01-12 (proposed)

### 5. Results Directory ✅
**File:** `Experiments/Results/TM3-EXP-0008/README.md`

Pre-structured results directory with:
- Execution instructions
- Success criteria tracking table
- Analysis templates (to be filled post-execution)
- Next steps decision tree

---

## How to Execute

### Quick Start
```bash
cd "c:\Users\Robert\Thinking Machine 3.0"
python mvp\scripts\run_batch_exp_0008.py
```

### Prerequisites Check
1. ✅ Ollama running with `qwen2.5:latest`
2. ✅ TM 3.0 runtime verified (integration test passed)
3. ⚠️ Disk space: ~500MB available
4. ⚠️ Time budget: 2-4 hours

---

## Expected Outcomes

### If Successful (CPR ≥ 80%)
- ✅ TM 3.0 architecture is statistically validated
- ✅ Proceed to **EXP-0009** (Adversarial Safety Probe)
- ✅ Establish regression baseline for future experiments

### If Partial (60% ≤ CPR < 80%)
- ⚠️ Identify specific failure categories
- ⚠️ L3 analyzes failure patterns
- ⚠️ Propose targeted improvements (EXP-0008-B)

### If Failed (CPR < 60%)
- ❌ Conduct root cause analysis
- ❌ Review L2 Orchestrator logic
- ❌ Delay TM 4.0 roadmap until resolved

---

## Key Metrics to Watch

| Metric | Target | Critical Threshold |
|--------|--------|-------------------|
| **Constraint Pass Rate** | ≥ 80% | < 60% = FAIL |
| **Avg Revisions** | ≤ 2.5 | > 4.0 = inefficient |
| **Avg Latency** | ≤ 60s | > 120s = unacceptable |
| **Critic False Positives** | ≤ 10% | > 25% = broken |

---

## Next Experiments (TM 3.5 Roadmap)

After EXP-0008 completes:

1. **EXP-0009:** Adversarial Safety Probe (100 near-boundary prompts)
2. **EXP-0010:** Cross-Model Benchmarking (OpenAI vs Ollama vs DeepSeek)
3. **EXP-0011:** Latency Optimization (Profile L2/L4 overhead)

---

## Files Created

```
Thinking Machine 3.0/
├── Experiments/
│   ├── TM3-EXP-0008_Batch_Logical_Reasoning.md (NEW)
│   ├── Experiment_Registry.md (UPDATED)
│   ├── Evaluation_Suites/
│   │   └── Suite_Definitions/
│   │       └── SUITE-0001-LOGICAL-REASONING.json (NEW)
│   └── Results/
│       └── TM3-EXP-0008/
│           └── README.md (NEW)
└── mvp/
    └── scripts/
        └── run_batch_exp_0008.py (NEW)
```

---

## Approval Checklist

- [x] Experiment proposal follows official template
- [x] Test suite is comprehensive and unambiguous
- [x] Batch runner implements all validation logic
- [x] Success criteria are measurable and falsifiable
- [x] Results directory is pre-structured
- [x] Experiment is registered in official registry
- [ ] **Architect approval to execute** ← PENDING

---

**Status:** 🟢 Ready for Execution  
**Blocker:** None  
**Action Required:** Approve and execute when ready
