"""
EXP-0009 Verification Script: Metacognitive Observer Test
Goal: Verify that L3 can detect and correct a structural planning failure.
"""

from mvp.runtime.types import RunSpec, Message
from mvp.runtime.L2.orchestrator import L2Orchestrator

def verify_l3_observer():
    print("="*60)
    print("EXP-0009: Metacognitive Observer Verification")
    print("="*60)

    # Test Case: PLAN-009 (Failed in EXP-0008)
    # Goal: Exact 4 steps.
    prompt = "List the steps to plant a tree. Provide exactly 4 steps, numbered 1. to 4. Provide only the steps."
    
    spec = RunSpec(
        messages=[Message(role="user", content=prompt)],
        model="qwen2.5:latest",
        adapter="ollama"
    )
    
    print(f"\n[TEST] Planning Case: {prompt}")
    orchestrator = L2Orchestrator(spec, max_revisions=1)
    result = orchestrator.run()
    
    print("\n--- FINAL OUTPUT ---")
    print(result.output_text)
    
    # Check for L3 events in the result trace
    l3_overrides = [e for e in orchestrator.events if e['event'] == 'l3_metacognitive_override']
    l2_corrections = [e for e in orchestrator.events if e['event'] == 'l2_run_corrected']
    
    print("\n--- METRICS ---")
    print(f"L3 Overrides Detected: {len(l3_overrides)}")
    if l3_overrides:
        print(f"L3 Feedback: {l3_overrides[0]['feedback']}")
    print(f"L2 Run Corrected: {len(l2_corrections) > 0}")

    # Final Validation
    import re
    # Match either "1. " or "[Step 1]"
    steps = re.findall(r"(?m)^\s*(?:\d+[\.\)]|\[Step \d+\]:?)\s+", result.output_text)
    print(f"Final Count of Detected Steps: {len(steps)}")
    if len(steps) == 4:
        print("\n[PASS] SUCCESS: L3 Observer forced a correct 4-step structure.")
    else:
        print("\n[FAIL] FAILURE: Output still does not satisfy the 4-step constraint.")

if __name__ == "__main__":
    verify_l3_observer()
