import sys
import os
import logging

sys.path.append(os.getcwd())

from mvp.runtime.L4.tournament import TournamentEngine

def test_sandbox():
    print("=== Testing Sandbox Mode (No Network/Ollama) ===")
    
    # Enable Sandbox Mode
    engine = TournamentEngine(sandbox_mode=True)
    
    genome_baseline = {"l2_python_coder": "System A", "l2_tool_authority": "Trust"}
    genome_mutant = {"l2_python_coder": "System B", "l2_tool_authority": "Trust"}
    
    task_suite = [
        {"id": "SANDBOX-001", "prompt": "Calculate 50 + 50", "expected": "100"}
    ]
    
    print("\n[-] Running Match in Sandbox...")
    try:
        verdict = engine.run_match(genome_baseline, genome_mutant, task_suite)
        print(f"    Winner: {verdict['winner']}")
        # In Mock mode, both get same mock response ("The result is 100."), so likely Tie -> Baseline wins.
        print("[PASS] Sandbox execution completed without error.")
    except Exception as e:
        print(f"[FAIL] Sandbox execution crashed: {e}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    test_sandbox()
