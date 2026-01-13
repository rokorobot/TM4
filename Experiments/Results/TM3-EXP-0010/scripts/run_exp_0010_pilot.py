"""
EXP-0010: Tool Agency Pilot Run
Targeting known Mathematical Logic failures from EXP-0008 to verify Python REPL integration.
"""

import sys
import logging
# Ensure project root is in path
sys.path.append(r"c:\Users\Robert\Thinking Machine 3.0")

from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.types import RunSpec, Message

# Setup Logging
logging.basicConfig(level=logging.INFO, format='[%(levelname)s] %(message)s')

def run_pilot():
    print("=== EXP-0010: Tool Agency Pilot (Math) ===")
    
    test_cases = [
        {
            "id": "MATH-002",
            "prompt": "A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. How much does the ball cost? Calculate explicitly.",
            "expected": "0.05"
        },
        {
            "id": "MATH-009",
            "prompt": "Calculate the volume of a cylinder with radius 5 and height 10. Use pi = 3.14.",
            "expected": "785" 
        },
        {
            "id": "MATH-010-Basic",
            "prompt": "What is 23482 times 1923? Calculate exactly.",
            "expected": "45155886"
        }
    ]

    for case in test_cases:
        print(f"\n[Running Case {case['id']}]")
        print(f"Prompt: {case['prompt']}")
        
        spec = RunSpec(
            messages=[Message(role="user", content=case['prompt'])],
            model="qwen2.5:latest",
            adapter="ollama",
            timeout_s=120
        )
        
        orchestrator = L2Orchestrator(spec, max_revisions=1)
        result = orchestrator.run()
        
        print("\n--- Execution Logic Trace ---")
        tool_used = False
        code_generated = False
        
        # Analyze events
        for event in orchestrator.events:
            if event["event"] == "l2_tool_code_gen_started":
                print(f"[TRACE] Generating Code for Step {event.get('step_id')}")
                code_generated = True
            elif event["event"] == "l2_tool_exec_success":
                 print(f"[TRACE] Tool Execution Success. Output:\n{event.get('output')}")
                 tool_used = True
            elif event["event"] == "l4_audit_fail":
                 print(f"[TRACE] ALERT: L4 Blocked Code! reason={event.get('reason')}")
        
        print(f"\nFinal Output: {result.output_text}")
        
        if tool_used:
             print("STATUS: Tool Used successfully.")
        else:
             print("STATUS: TOOL NOT USED (Failure in detection or planning).")
        
        if case['expected'] in result.output_text or str(float(case['expected'])) in result.output_text:
             print("VERDICT: PASS")
        else:
             print(f"VERDICT: FAIL (Expected {case['expected']})")

if __name__ == "__main__":
    run_pilot()
