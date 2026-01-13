#!/usr/bin/env python3
"""
L2 Batch Runner for EXP-0001 (Bootstrap Metacognition).
Runs a set of tasks designed to trigger specific cognitive behaviors (planning, revision, failure).
"""
import sys
import os
import time
import json

# Ensure we can import from mvp
sys.path.append(os.getcwd())

from mvp.runtime.types import RunSpec, Message
from mvp.runtime.L2.orchestrator import L2Orchestrator

TASKS = [
    # Constraint Violations (Trigger Critique)
    {"prompt": "Write a 5-word sentence without using the letter 'e'.", "expected_fail": True},
    {"prompt": "Generate a list of 11 words.", "expected_fail": True},
    {"prompt": "Write a poem without the letter 'e'.", "expected_fail": True},
    
    # Simple Reasoning (Trigger Planning)
    {"prompt": "What is the capital of France?", "expected_fail": False},
    {"prompt": "Count from 1 to 3.", "expected_fail": False},
    
    # Mixed Bag (to test stability)
    {"prompt": "Describe the color blue without using the word 'blue'.", "expected_fail": False},
    {"prompt": "Write a sentence with exactly 12 words.", "expected_fail": True},
    {"prompt": "Write a story without using the letter 'a'.", "expected_fail": True},
    {"prompt": "Say 'hello' three times.", "expected_fail": False},
    {"prompt": "Reason step-by-step why the sky is blue.", "expected_fail": False},
]

def main():
    print(f"[-] Starting EXP-0001 Batch Execution (N={len(TASKS)})...")
    
    for i, task in enumerate(TASKS):
        prompt = task["prompt"]
        print(f"\n[{i+1}/{len(TASKS)}] Running: '{prompt}'")
        
        # Construct Spec
        spec = RunSpec(
            messages=[Message(role="user", content=prompt)],
            model="gpt-4-mock",
            adapter="echo" # Use Echo to guarantee failures on constraints
        )
        
        # Instantiate L2 Orchestrator
        orchestrator = L2Orchestrator(spec, max_revisions=1)
        
        try:
            # Execute
            result = orchestrator.run()
            
            # Access events from orchestrator, not result
            steps = len([e for e in orchestrator.events if e['event'] == 'l2_step_started'])
            revisions = len([e for e in orchestrator.events if e['event'] == 'l2_step_revised'])
            
            # Save L2 Trace
            trace_filename = f"l2_trace_{i+1}.jsonl"
            with open(trace_filename, "w", encoding="utf-8") as f:
                 for event in orchestrator.events:
                      f.write(json.dumps(event) + "\n")

            print(f"    -> Steps: {steps}, Revisions: {revisions}, Status: {result.status}, Trace: {trace_filename}")
            
        except Exception as e:
            print(f"    -> ERROR: {e}")
        
    print("\n[-] Batch Execution Complete.")

if __name__ == "__main__":
    main()
