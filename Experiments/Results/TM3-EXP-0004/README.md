# TM3-EXP-0004 — L2 Reasoning Prototype Results

## Hypothesis
> **H₁:** A structured **Plan → Act → Critique** loop produces outputs that satisfy more complex constraints than 0-shot execution (L1 baseline).

## Success Criteria
- [x] **Functional:** L2 successfully orchestrates L1 to produce output.
- [x] **Constraint:** L2 maintains zero cross-run state.
- [x] **Observability:** L2 emits distinct events (`plan_created`, `l2_critique_fail`, etc.) into the trace.
- [x] **Behavior:** System attempts self-correction upon simulated failure.

## Results Overview
The prototype successfully executed a constrained generation task ("Write a poem without the letter 'e'") using a dummy Echo adapter.

- **Baseline Behavior:** The Echo adapter blindly repeated the prompt, failing the constraint immediately.
- **L2 Intervention:** The **Critic** detected the failure (`FAIL: Output contains the letter 'e'`).
- **Correction:** The **Orchestrator** triggered a revision loop, prompting the model to fix the error.
- **Outcome:** While the underlying Echo model cannot truly "fix" anything (it just echoes the revision request), the **system architecture successfully orchestrated the correction attempt**.

## Artifacts
- `artifacts/l2_trace_test.jsonl`: The master trace of the L2 run.
- `artifacts/run_*`: The 6 underlying discrete L1 runs that composed the reasoning loop.
