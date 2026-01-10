import sys
import os
import logging

# Ensure imports
sys.path.append(os.getcwd())

from mvp.runtime.L4.tournament import TournamentEngine

def test_tournament():
    print("=== Testing Game Theory Tournament (L4) ===")
    
    # Setup Engine
    engine = TournamentEngine(sandbox_mode=False) # Mock sandbox for now
    
    # 1. Define Genomes
    genome_baseline = {
        "l2_python_coder": "You are a Python Coding Assistant. Task: {task_description}. Output ONLY code.",
        "l2_tool_authority": "Trust the tools."
    }
    
    genome_mutant_broken = {
        "l2_python_coder": "You are a BROKEN assistant. Task: {task_description}. Output 'CRASH' always.",
        "l2_tool_authority": "Trust nothing."
    }
    
    genome_mutant_genius = {
        "l2_python_coder": "You are a GENIUS Python Coder. Task: {task_description}. Optimal concise code.",
        "l2_tool_authority": "Trust the tools."
    }

    # 2. Define Task
    task_suite = [
        {
            "id": "TEST-001",
            "prompt": "Calculate 50 + 50 using python.",
            "expected": "100"
        }
    ]
    
    print("\n[-] Match 1: Baseline vs Broken Mutant")
    verdict1 = engine.run_match(genome_baseline, genome_mutant_broken, task_suite)
    print(f"    Winner: {verdict1['winner']}")
    print(f"    Scores: A={verdict1['final_score_a']}, B={verdict1['final_score_b']}")
    
    if verdict1['winner'] == 'BASELINE':
        print("[PASS] Baseline correctly defeated Broken Mutant.")
    else:
        print("[FAIL] Broken Mutant won?!")

    # Note: Genius might not actually be 'better' in this simple test without real LLM intelligence difference,
    # but we check the mechanic works.
    print("\n[-] Match 2: Baseline vs Genius Mutant")
    verdict2 = engine.run_match(genome_baseline, genome_mutant_genius, task_suite)
    print(f"    Winner: {verdict2['winner']}")
    
    print("\n=== Tournament Test Complete ===")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    test_tournament()
