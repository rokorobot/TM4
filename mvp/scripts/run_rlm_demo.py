import sys
import os
import unittest
from typing import List

sys.path.append(os.getcwd())

from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.types import RunSpec, Message
from mvp.runtime.L2.primitives import PlanStep

# Mock Planner to force a recursive step
class MockRecursivePlanner:
    def plan(self, user_prompt: str) -> List[PlanStep]:
        return [
            PlanStep(1, "Analyze the request"),
            PlanStep(2, "Delegate subtask: Calculate the 5th Fibonacci number"),
            PlanStep(3, "Synthesize final answer")
        ]

def run_demo():
    print("[-] Starting RLM Recursive Delegation Demo...")
    
    # Setup Spec
    spec = RunSpec(
        messages=[Message(role="user", content="Solve the Fibonacci problem recursively.")],
        model="test-model",
        adapter="mock", # Use mock to avoid real LLM costs/latency for demo
        tags={"max_depth": 3}
    )
    
    # Initialize Orchestrator
    orchestrator = L2Orchestrator(spec)
    
    # Inject Mock Planner to guarantee we hit the recursion logic
    orchestrator.planner = MockRecursivePlanner()
    
    # Run
    result = orchestrator.run()
    
    print(f"[-] Demo Completed. Status: {result.status}")
    print(f"[-] Output:\n{result.output_text}")
    print(f"[-] Meta Stats: {result.meta.get('stats')}")
    
    # Verify Recursion happened
    # We should see 'l2_recursion_start' in events
    recursion_events = [e for e in orchestrator.events if e['event'] == 'l2_recursion_start']
    if recursion_events:
        print(f"[SUCCESS] Recursion triggered {len(recursion_events)} times.")
    else:
        print("[FAIL] No recursion detected.")

if __name__ == "__main__":
    run_demo()
