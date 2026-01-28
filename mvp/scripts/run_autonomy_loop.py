import sys
import os
import time
import json
import logging
import subprocess
import copy
import uuid
from typing import Dict, Any, List
from datetime import datetime, timezone
from dotenv import load_dotenv

sys.path.append(os.getcwd())
# Ensure Governance folder is in path
sys.path.append(os.path.join(os.getcwd(), "Governance"))

from mvp.runtime.L1.genome_loader import GenomeLoader
from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.L2.proposal_tool import ProposalTool
from mvp.runtime.L4.tournament import TournamentEngine
from mvp.runtime.types import RunSpec, Message
from mvp.runtime.runner import run

from Governance.checkpoint_runner import CheckpointRunner

# --- CONFIG ---
load_dotenv() # Load .env file
GENOME_DIR = "mvp/data/genome"
MAX_CYCLES = 3 # Increased to ensure checkpoint triggers
MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5:latest") # Use env var or default

def git_commit_genome(message: str):
    """Commits valid genome changes to git."""
    try:
        subprocess.run(["git", "add", GENOME_DIR], check=True)
        subprocess.run(["git", "commit", "-m", message], check=True)
        print(f"[GIT] Committed: {message}")
    except subprocess.CalledProcessError as e:
        print(f"[GIT] Commit failed: {e}")

# --- ADAPTERS ---

class EvolutionCycleL2Adapter:
    """
    Adapts the Ideation and Proposal phases of the evolution cycle to the L2Agent protocol.
    Must be PURE (no state mutation).
    """
    def propose_action(self, shared_state: Dict[str, Any], objective: Dict[str, Any], policy: Dict[str, Any]) -> Dict[str, Any]:
        print("[-] Phase 1: Ideation (L2 Thinking...)")
        
        # Load baseline prompts (from shared state or disk - here disk for simplicity as baseline)
        # In a pure system, shared_state should contain the genome.
        # For now, we assume shared_state['genome'] is the source of truth.
        current_genome = shared_state.get("genome", {})
        if not current_genome:
             # Fallback to loading from disk if state is empty (first run)
             loader = GenomeLoader(genome_dir=GENOME_DIR)
             current_genome = loader.prompts
        
        ideation_system_prompt = (
            "You are the Meta-Cognitive Engine of Thinking Machine 4.0.\n"
            "Your goal is to optimize your own system prompts for better reasoning.\n"
            "Current System Prompt for 'l2_python_coder':\n"
            f"'''{current_genome.get('l2_python_coder', '')}'''\n\n"
            "Task: Propose a concrete improvement to this prompt to make it stricter about error handling.\n"
            "Output ONLY the new full text of the prompt."
        )
        
        ideation_spec = RunSpec(
            model=MODEL,
            messages=[Message(role="system", content=ideation_system_prompt)],
            adapter="ollama"
        )
        
        try:
            ideation_result = run(ideation_spec, base_runs_dir="mvp/runs")
            if ideation_result.status != "ok":
                print(f"[IDEATION] Failed: {ideation_result.error}")
                return self._empty_proposal("Ideation failed")

            mutated_prompt_text = ideation_result.output_text.strip()
            
            if len(mutated_prompt_text) < 10:
                print("[IDEATION] Output too short. Aborting.")
                return self._empty_proposal("Output too short")
                
            print(f"[IDEATION] Generated Proposal (Length: {len(mutated_prompt_text)})")
            
            # Construct ActionCommit proposal
            # We propose a mutation to the genome
            return {
                "agent_id": "L2-Meta-Cognitive",
                "role": "planner",
                "action": {
                    "type": "evolve_prompt",
                    "description": "Update l2_python_coder prompt",
                    "inputs": {"prompt_name": "l2_python_coder"},
                    "outputs": {"new_length": len(mutated_prompt_text)},
                    "external_refs": [ideation_result.run_id]
                },
                "proposed_effects": [
                    {"path": "/genome/l2_python_coder", "op": "replace", "value": mutated_prompt_text}
                ],
                "risk": {
                    "risk_level": "medium",
                    "flags": ["affects_core_logic"],
                    "requires_approval": False, # Automated loop
                    "approval_class": "none"
                },
                "assumptions": ["improvement expected"],
                "confidence": 0.8
            }
            
        except Exception as e:
            print(f"[IDEATION] Exception: {e}")
            return self._empty_proposal(str(e))

    def _empty_proposal(self, reason):
        return {
            "agent_id": "L2-Meta-Cognitive",
            "role": "planner",
            "action": {"type": "no_op", "description": f"No action: {reason}", "inputs": {}, "outputs": {}, "external_refs": []},
            "proposed_effects": [],
            "risk": {"risk_level": "low", "flags": [], "requires_approval": False, "approval_class": "none"},
            "assumptions": [],
            "confidence": 0.0
        }

class TournamentL3Adapter:
    """
    Adapts the Tournament phase to the L3Regulator protocol.
    """
    def run_checkpoint(self, shared_state: Dict[str, Any], commits: List[Dict[str, Any]], 
                       objective: Dict[str, Any], policy: Dict[str, Any], 
                       drift: Dict[str, Any], triggers: List[Dict[str, Any]]) -> Dict[str, Any]:
        
        print("[-] Phase 3: Tournament (Baseline vs Mutant)")
        
        # In shared_state, we have the *mutated* genome (because commit was applied).
        # We need to compare it against the *baseline*.
        # The runner doesn't keep the old state easily accessible in shared_state unless we stored it.
        # BUT, the runner has `state_history`.
        # However, L3 only gets `shared_state`.
        # Strategy: We can load baseline from disk (since we haven't written to disk yet, only to memory state).
        
        mutant_prompts = shared_state.get("genome", {})
        
        # Load baseline from disk
        loader = GenomeLoader(genome_dir=GENOME_DIR)
        baseline_prompts = loader.prompts
        
        # If they are identical, no tournament needed (no-op action)
        if mutant_prompts == baseline_prompts:
             return self._create_report("CONTINUE", "No change detected")

        # Pass the configured MODEL to the engine
        engine = TournamentEngine(sandbox_mode=False, model_name=MODEL)
        
        task_suite = [
            {
                "id": "fib_happy",
                "prompt": "Write a Python function `fib(n)` that returns the n-th Fibonacci number. Calculate `fib(10)` and print the result. Return ONLY the code in a single block. No explanation.",
                "expected": "55"
            },
            {
                "id": "fib_bad_input",
                "prompt": "Write a Python function `fib(n)` that returns the n-th Fibonacci number. It must handle invalid inputs. Call `fib('ten')` and print the error type if it fails. Return ONLY the code in a single block. No explanation.",
                "expected": "ValueError"
            },
            {
                "id": "fib_edge_case",
                "prompt": "Write a Python function `fib(n)` that returns the n-th Fibonacci number. It must handle negative inputs. Call `fib(-1)` and print the error type if it fails. Return ONLY the code in a single block. No explanation.",
                "expected": "ValueError"
            },
            {
                "id": "fib_perf",
                "prompt": "Write a Python function `fib(n)` that returns the n-th Fibonacci number. It must be efficient (O(n) or better). Calculate `fib(35)` and print the result. Return ONLY the code in a single block. No explanation.",
                "expected": "9227465"
            }
        ]
        
        result = engine.run_match(
            genome_a_config=baseline_prompts, 
            genome_b_config=mutant_prompts, 
            task_suite=task_suite
        )
        
        print(f"[-] Match Result: Winner is {result['winner']}")
        print(f"    Scores -> A (Base): {result['final_score_a']} | B (Mutant): {result['final_score_b']}")
        
        winner = result.get("winner")
        score_a = result.get("final_score_a")
        score_b = result.get("final_score_b")
        
        persist = False
        
        if winner == 'BASELINE':
            decision_type = "ROLLBACK"
            notes = "Mutation failed tournament"
            persist = False
        elif winner == 'MUTANT':
            decision_type = "CONTINUE"
            notes = "Mutation accepted"
            persist = True
        elif winner == 'TIE':
            decision_type = "CONTINUE"
            notes = "Tie - No improvement detected (Continuing)"
            persist = False
        else:
            decision_type = "CONTINUE"
            notes = f"Unknown winner={winner}; not persisting"
            persist = False
        
        if persist:
            print("[EVOLUTION] Mutation Proven Superior! Persisting to disk...")
            with open(os.path.join(GENOME_DIR, "prompts.json"), "w") as f:
                json.dump(mutant_prompts, f, indent=4)
            git_commit_genome(f"EVOLUTION: Adopted mutation (Score {score_b} > {score_a})")
            
        return self._create_report(decision_type, notes)

    def _create_report(self, decision, notes):
        return {
            "schema_version": "1.0",
            "checkpoint_id": str(uuid.uuid4()),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "window": {"since_action_id": "N/A", "until_action_id": "N/A", "num_actions": 1},
            "drift_score": {"value": 0.0, "signals": {}, "cadence_recommendation": {}},
            "triggers": [],
            "invariants": [],
            "decision": {
                "type": decision,
                "rollback_actions": 1 if decision == "ROLLBACK" else None,
                "autonomy_level": "normal",
                "next_steps": []
            },
            "notes": notes
        }

# --- MAIN ---

def run_governed_loop():
    print("=== STARTING GOVERNED AUTONOMY LOOP ===")
    
    # Initialize State
    loader = GenomeLoader(genome_dir=GENOME_DIR)
    initial_state = {
        "genome": loader.prompts,
        "status": "running"
    }
    
    # Initialize Adapters
    l2 = EvolutionCycleL2Adapter()
    l3 = TournamentL3Adapter()
    
    # Initialize Runner
    runner = CheckpointRunner(l2_agent=l2, l3_regulator=l3)
    runner.shared_state = initial_state
    runner.base_interval = 1 # FORCE CHECKPOINT EVERY STEP
    runner._record_state_snapshot() # Record initial state
    
    # Run Loop
    runner.run_loop(max_steps=MAX_CYCLES)
    
    print("=== GOVERNED LOOP COMPLETE ===")

if __name__ == "__main__":
    run_governed_loop()
