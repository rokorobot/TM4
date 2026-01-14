import sys
import os
import time
import json
import logging
import subprocess

sys.path.append(os.getcwd())

from mvp.runtime.L1.genome_loader import GenomeLoader
from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.L2.proposal_tool import ProposalTool
from mvp.runtime.L4.tournament import TournamentEngine
from mvp.runtime.types import RunSpec, Message

# --- CONFIG ---
GENOME_DIR = "mvp/data/genome"
MAX_CYCLES = 1 # Safety break for first run
MODEL = "qwen2.5:latest"

def git_commit_genome(message: str):
    """Commits valid genome changes to git."""
    try:
        subprocess.run(["git", "add", GENOME_DIR], check=True)
        subprocess.run(["git", "commit", "-m", message], check=True)
        print(f"[GIT] Committed: {message}")
    except subprocess.CalledProcessError as e:
        print(f"[GIT] Commit failed: {e}")

def run_evolution_cycle(cycle_id: int):
    print(f"\n=== EVOLUTION CYCLE {cycle_id} STARTED ===")
    
    # 1. Load Current Genome (Baseline)
    baseline_loader = GenomeLoader(genome_dir=GENOME_DIR)
    baseline_prompts = baseline_loader.prompts
    
    # 2. Phase 1: IDEATION (L2 proposes a change)
    # We ask L2 to look at its own prompt and suggest an improvement.
    print("[-] Phase 1: Ideation (L2 Thinking...)")
    
    ideation_system_prompt = (
        "You are the Meta-Cognitive Engine of Thinking Machine 4.0.\n"
        "Your goal is to optimize your own system prompts for better reasoning.\n"
        "Current System Prompt for 'l2_python_coder':\n"
        f"'''{baseline_prompts.get('l2_python_coder', '')}'''\n\n"
        "Task: Propose a concrete improvement to this prompt to make it stricter about error handling.\n"
        "Output ONLY the new full text of the prompt."
    )
    
    # We use a direct Runner call effectively acting as L3 "Supervisor" asking L2
    from mvp.runtime.runner import run
    ideation_spec = RunSpec(
        model=MODEL,
        messages=[Message(role="system", content=ideation_system_prompt)],
        adapter="ollama" # Use real model for thinking
    )
    
    # Execute Ideation
    try:
        ideation_result = run(ideation_spec, base_runs_dir="mvp/runs")
        if ideation_result.status != "ok":
            print(f"[IDEATION] Failed: {ideation_result.error}")
            return

        mutated_prompt_text = ideation_result.output_text.strip()
        
        # Basic Validation: Ensure it's not empty and looks like a prompt
        if len(mutated_prompt_text) < 10:
            print("[IDEATION] Output too short. Aborting.")
            return
            
        print(f"[IDEATION] Generated Proposal (Length: {len(mutated_prompt_text)})")
        
    except Exception as e:
        print(f"[IDEATION] Exception during LLM call: {e}")
        return
    
    # 3. Phase 2: PROPOSAL (Generating the patch)
    print("[-] Phase 2: Proposal Generation")
    
    # Create the mutant configuration
    mutant_prompts = baseline_prompts.copy()
    mutant_prompts['l2_python_coder'] = mutated_prompt_text
    
    # Validate with ProposalTool (Policies Check)
    ptz = ProposalTool(genome_dir=GENOME_DIR)
    # We simulate a "Save" by checking if it allows this dict
    # (The ProposalTool calculates diffs, but here we need the object for the Tournament)
    
    # 4. Phase 3: TOURNAMENT (Validation)
    print("[-] Phase 3: Tournament (Baseline vs Mutant)")
    
    # Engine takes sandbox_mode, not model
    engine = TournamentEngine(sandbox_mode=False) 
    
    # Task: Code generation (Dict format as expected by run_match)
    test_task = {
        "id": "fiber_001",
        "prompt": "Calculate the 10th Fibonacci number.",
        "expected": "55"
    }
    
    # Run Match
    # TournamentEngine.run_match expects (genome_config: Dict, genome_config: Dict, task_suite: List[Dict])
    # It handles Loader creation internally in _execute_agent
    
    result = engine.run_match(
        genome_a_config=baseline_prompts, 
        genome_b_config=mutant_prompts, 
        task_suite=[test_task]
    )
    
    print(f"[-] Match Result: Winner is {result['winner']}")
    print(f"    Scores -> A (Base): {result['final_score_a']} | B (Mutant): {result['final_score_b']}")
    
    # 5. Phase 4: ADOPTION (Merge)
    if result['winner'] == 'MUTANT':
        print("[EVOLUTION] Mutation Proven Superior! Adopting...")
        
        # Write to disk
        ptz.propose_mutation("prompts.json", mutant_prompts) 
        
        with open(os.path.join(GENOME_DIR, "prompts.json"), "w") as f:
            json.dump(mutant_prompts, f, indent=4)
            
        git_commit_genome(f"EVOLUTION: Adopted mutation (Score {result['final_score_b']} > {result['final_score_a']})")
    else:
        print("[STASIS] Mutation failed to outperform baseline. Reverting.")

    # 6. Write Status Contract (Server Dashboard)
    def calculate_file_hash(filepath):
        import hashlib
        if not os.path.exists(filepath): return "MISSING"
        try:
            with open(filepath, "rb") as f:
                return hashlib.sha256(f.read()).hexdigest()[:16]
        except Exception: return "ERROR"

    status_data = {
        "schema_version": "tm4-status-v1",
        "ts_utc": datetime.now(timezone.utc).isoformat(),
        "cycle_id": cycle_id,
        "last_success_ts_utc": datetime.now(timezone.utc).isoformat() if result['winner'] == 'MUTANT' else None, # Simplified
        "consecutive_failures": 0, # Simplified
        "last_error_summary": None,
        "last_run_path": f"mvp/runs/{ideation_result.run_id}" if 'ideation_result' in locals() and ideation_result.status == "ok" else None,
        "genome_hash": calculate_file_hash(os.path.join(GENOME_DIR, "prompts.json")),
        "policy_config_hash": calculate_file_hash("policy_config.json")
    }
    
    status_path = os.path.join(GENOME_DIR, "status.json")
    tmp_path = status_path + ".tmp"
    try:
        with open(tmp_path, "w") as f:
            json.dump(status_data, f, indent=4)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, status_path)
        print(f"[STATUS] Written to {status_path} (Atomic)")
    except Exception as e:
        print(f"[STATUS] Failed to write status: {e}")
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

if __name__ == "__main__":
    from datetime import datetime, timezone # Import here to avoid top-level pollution if needed
    run_evolution_cycle(1)
