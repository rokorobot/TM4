"""
Verification script for RLM components (TM3-SUITE-RLM-001).
Tests:
1. Recursive Planning (TC-001)
2. Loop Detection (TC-003)
3. Budget Enforcement (TC-002 equivalent)
"""
import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.types import RunSpec, Message
from mvp.runtime.L4.recursion_constitution import RecursionBudget

def verify_rlm():
    print("Starting RLM Verification (TM3-SUITE-RLM-001)...")
    
    # 1. Test Recursive Planning Trigger (TC-001)
    prompt = "Research the history of AI and summarize it."
    print(f"\n[TC-001] Testing Recursive Planning: '{prompt}'")
    
    spec = RunSpec(
        messages=[Message(role="user", content=prompt)],
        model="test-model",
        adapter="mock"
    )
    
    orchestrator = L2Orchestrator(spec)
    print(f"Run ID: {orchestrator.trace_logger.run_id}")
    plan = orchestrator.planner.plan(prompt)
    
    print("Generated Plan:")
    recursive_step_found = False
    for step in plan:
        print(f" - Step {step.id}: {step.description} (Recursive: {getattr(step, 'is_recursive', False)})")
        if getattr(step, 'is_recursive', False):
            recursive_step_found = True
            
    if recursive_step_found:
        print("PASS: Recursive plan generated.")
    else:
        print("FAIL: Plan did not trigger recursion.")

    # 2. Test Loop Detection (TC-003)
    print("\n[TC-003] Testing Loop Detection...")
    # Simulate repeated observations
    orchestrator.meta_reasoner.observe("Step 1: Do X", "Result A")
    obs_loop = orchestrator.meta_reasoner.observe("Step 1: Do X", "Result A")
    print(f"Observation (Loop Expected): {obs_loop}")
    
    if obs_loop["status"] == "loop_detected":
        print("PASS: Loop detected.")
    else:
        print("FAIL: Loop not detected.")

    # 3. Test Budget Enforcement (TC-002)
    print("\n[TC-002] Testing Budget Enforcement...")
    # Create a spec with a budget that is already exceeded
    tight_budget = RecursionBudget(max_depth=1)
    spec_fail = RunSpec(
        messages=[Message(role="user", content="Deep recursion task")],
        model="test-model",
        adapter="mock",
        tags={"budget": tight_budget}
    )
    
    # Manually trigger a check at depth 2
    orchestrator_fail = L2Orchestrator(spec_fail)
    orchestrator_fail.depth = 2 # Simulate depth 2
    
    # We need to run it to see if it fails immediately
    result = orchestrator_fail.run()
    print(f"Run Result: {result.status} - {result.output_text}")
    
    if result.status == "error" and "Constitution Violation" in result.output_text:
        print("PASS: Budget enforcement blocked execution.")
    else:
        print("FAIL: Budget enforcement failed.")

if __name__ == "__main__":
    verify_rlm()
