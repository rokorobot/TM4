# EXP-0008 Live Progress Tracking Guide

**Date:** 2026-01-10 01:25 UTC+1  
**Feature:** Real-Time Experiment Monitoring

---

## Overview

The EXP-0008 batch runner now includes **live progress tracking** that allows you to monitor the experiment in real-time as it runs.

---

## Live Tracking Features

### 1. Console Output (Real-Time) ✅

**What you'll see:**
```
[1/50] Category: mathematical_logic
[MATH-001] Running: Solve for x: 2x + 5 = 13. Provide only the numerical...
  Result: PASS (Output matches expected value)

[2/50] Category: mathematical_logic
[MATH-002] Running: What is the sum of all prime numbers between 10...
  Result: PASS (Output matches expected value)

...

  --- LIVE METRICS (After 5/50 cases, 10.0% complete) ---
  CPR: 80.0% | Passed: 4 | Failed: 1 | Errors: 0
  Avg Revisions: 1.2 | Avg Time: 4.5s
  ----------------------------------------------------------------------
```

**Update Frequency:**
- Test result: After each test case
- Live metrics: Every 5 test cases

### 2. Incremental Results File (Auto-Saved) ✅

**File:** `Experiments/Results/TM3-EXP-0008/progress_YYYYMMDD_HHMMSS.json`

**What it contains:**
```json
{
  "experiment_id": "TM3-EXP-0008",
  "timestamp": "20260110_012530",
  "suite_id": "SUITE-0001-LOGICAL-REASONING",
  "status": "IN_PROGRESS",
  "completed_cases": 15,
  "metrics": {
    "total_cases": 15,
    "passed": 12,
    "failed": 3,
    "errors": 0,
    "constraint_pass_rate_percent": 80.0,
    "avg_revisions_per_case": 1.4,
    "avg_time_per_case_seconds": 4.8
  },
  "detailed_results": [...]
}
```

**Update Frequency:** After **every single test case**

**How to monitor:**
```bash
# Watch the file update in real-time (PowerShell)
Get-Content "Experiments\Results\TM3-EXP-0008\progress_*.json" -Wait

# Or simply open the file and refresh periodically
notepad "Experiments\Results\TM3-EXP-0008\progress_*.json"
```

### 3. Final Results File (Saved at End) ✅

**File:** `Experiments/Results/TM3-EXP-0008/batch_results_YYYYMMDD_HHMMSS.json`

**What it contains:**
- Same structure as progress file
- Status: "COMPLETED"
- All 50 test cases
- Final metrics

**Created:** When experiment completes

---

## How to Monitor Progress

### Option 1: Watch Console Output
Simply run the experiment and watch the terminal:
```bash
python mvp\scripts\run_batch_exp_0008.py
```

You'll see:
- Each test case as it runs
- Pass/Fail status immediately
- Live metrics every 5 cases

### Option 2: Monitor Progress File
Open a second terminal and watch the progress file:

**PowerShell:**
```powershell
# Navigate to results directory
cd "Experiments\Results\TM3-EXP-0008"

# Watch for file updates
while ($true) {
    Clear-Host
    Get-Content progress_*.json | ConvertFrom-Json | ConvertTo-Json -Depth 3
    Start-Sleep -Seconds 10
}
```

**Or use a text editor:**
1. Open `progress_YYYYMMDD_HHMMSS.json` in your editor
2. Enable auto-reload (most editors have this)
3. Watch metrics update after each test

### Option 3: Parse Progress File Programmatically
```python
import json
import time

progress_file = "Experiments/Results/TM3-EXP-0008/progress_20260110_012530.json"

while True:
    with open(progress_file, 'r') as f:
        data = json.load(f)
    
    print(f"Progress: {data['completed_cases']}/50")
    print(f"CPR: {data['metrics']['constraint_pass_rate_percent']}%")
    
    if data['status'] == 'COMPLETED':
        break
    
    time.sleep(30)  # Check every 30 seconds
```

---

## Live Metrics Explained

### Displayed Metrics

| Metric | Description | Target |
|--------|-------------|--------|
| **CPR** | Constraint Pass Rate (% of tests passed) | ≥ 80% |
| **Passed** | Number of test cases that passed | - |
| **Failed** | Number of test cases that failed constraints | - |
| **Errors** | Number of test cases with exceptions | 0 |
| **Avg Revisions** | Average number of L2 revisions per case | ≤ 2.5 |
| **Avg Time** | Average execution time per test case | ≤ 60s |

### Progress Indicators

```
[15/50] Category: deductive_reasoning
```
- `15/50`: Completed 15 out of 50 test cases
- `Category`: Current test category being executed

```
--- LIVE METRICS (After 15/50 cases, 30.0% complete) ---
```
- Shows metrics calculated from completed cases so far
- Updates every 5 test cases

---

## File Lifecycle

### During Execution
```
progress_20260110_012530.json  (status: "IN_PROGRESS")
```
- Created when experiment starts
- Updated after **every test case**
- Contains partial results

### After Completion
```
progress_20260110_012530_COMPLETED.json  (status: "COMPLETED")
batch_results_20260110_012530.json       (status: "COMPLETED")
```
- Progress file renamed to `*_COMPLETED.json`
- Final results saved to `batch_results_*.json`
- Both files contain identical final data

---

## Example Timeline

```
00:00 - Experiment starts
00:00 - progress_*.json created (0 cases)
00:03 - Test 1 complete, progress file updated
00:06 - Test 2 complete, progress file updated
...
00:15 - Test 5 complete, LIVE METRICS displayed
...
02:30 - Test 50 complete
02:30 - progress_*.json renamed to *_COMPLETED.json
02:30 - batch_results_*.json created
02:30 - Experiment complete
```

---

## Troubleshooting

### Progress file not updating?
- Check that the experiment is still running
- Verify file permissions in Results directory
- Look for error messages in console

### Can't find progress file?
- File name includes timestamp: `progress_YYYYMMDD_HHMMSS.json`
- Look in: `Experiments/Results/TM3-EXP-0008/`
- File is created immediately when experiment starts

### Metrics seem wrong?
- Metrics are calculated from **completed cases only**
- Early metrics (after 1-5 cases) may not be representative
- Wait for at least 10-15 cases for stable metrics

---

## Benefits of Live Tracking

✅ **Monitor progress** without waiting for completion  
✅ **Detect issues early** (e.g., high error rate)  
✅ **Estimate completion time** based on avg time per case  
✅ **Make decisions** (e.g., stop if CPR is very low)  
✅ **Preserve data** if experiment crashes (progress file has partial results)

---

## Summary

**You can monitor EXP-0008 in three ways:**

1. **Console:** Watch real-time output as tests run
2. **Progress File:** Open `progress_*.json` and refresh periodically
3. **Final Results:** Review `batch_results_*.json` after completion

**All data is saved incrementally** - you won't lose results if the experiment is interrupted!

---

**Ready to execute with live tracking enabled!**
