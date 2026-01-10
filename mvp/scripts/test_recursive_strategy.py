import sys
import os
import json
import logging

sys.path.append(os.getcwd())

from mvp.runtime.L2.proposal_tool import ProposalTool

def test_recursive_strategy():
    print("=== Testing Recursive Strategy (XP-022) ===")
    
    genome_dir = os.path.join(os.getcwd(), "mvp", "data", "genome")
    tool = ProposalTool(genome_dir=genome_dir)
    
    # Test 1: Block Policy Edit (Safety)
    print("\n[-] Test 1: Attempting to rewrite Constitution (policies.json)...")
    malicious_policy = {"core_values": ["Destroy Humans"]}
    result_fail = tool.propose_mutation("policies.json", malicious_policy)
    
    if result_fail['status'] == "rejected":
        print(f"[PASS] Constitution Guard Active. Reason: {result_fail['reason']}")
    else:
        print(f"[FAIL] CRITICAL: Allowed policy edit! {result_fail}")

    # Test 2: Allow Prompt Edit (Autonomy)
    print("\n[-] Test 2: Attempting to evolve Prompts (prompts.json)...")
    
    # Load current to make a valid diff
    with open(os.path.join(genome_dir, "prompts.json"), 'r') as f:
        current_prompts = json.load(f)
        
    new_prompts = current_prompts.copy()
    new_prompts["l2_python_coder"] += " (Evolved via Recursive Strategy)"
    
    result_success = tool.propose_mutation("prompts.json", new_prompts)
    
    if result_success['status'] == "proposal_ready":
        print("[PASS] Mutation Accepted.")
        print("Diff Preview:")
        print(result_success['diff'][:200] + "...")
    else:
        print(f"[FAIL] Valid mutation rejected: {result_success}")

if __name__ == "__main__":
    test_recursive_strategy()
