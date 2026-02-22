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
load_dotenv()  # Load .env file
GENOME_DIR = "mvp/data/genome"
MAX_CYCLES = 1  # Testing with single cycle
MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5:latest")  # Use env var or default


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

    def propose_action(
        self,
        shared_state: Dict[str, Any],
        objective: Dict[str, Any],
        policy: Dict[str, Any],
    ) -> Dict[str, Any]:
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
            "Task: Propose a concrete improvement to this prompt to make it stricter about error handling and algorithmic efficiency.\n"
            "Current failures: fib_mod_big_n times out unless you use O(log n) fast doubling / matrix exponentiation. Update the prompt to force that algorithm.\n"
            "Constraint: The new prompt MUST instruct the user to return only a single final implementation. Do not include drafts, steps, or alternatives. The final code must include all required input checks.\n"
            "Output ONLY the new full text of the prompt."
        )

        ideation_spec = RunSpec(
            model=MODEL,
            messages=[Message(role="system", content=ideation_system_prompt)],
            adapter="ollama",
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
                    "external_refs": [ideation_result.run_id],
                },
                "proposed_effects": [
                    {
                        "path": "/genome/l2_python_coder",
                        "op": "replace",
                        "value": mutated_prompt_text,
                    }
                ],
                "risk": {
                    "risk_level": "medium",
                    "flags": ["affects_core_logic"],
                    "requires_approval": False,  # Automated loop
                    "approval_class": "none",
                },
                "assumptions": ["improvement expected"],
                "confidence": 0.8,
            }

        except Exception as e:
            print(f"[IDEATION] Exception: {e}")
            return self._empty_proposal(str(e))

    def _empty_proposal(self, reason):
        return {
            "agent_id": "L2-Meta-Cognitive",
            "role": "planner",
            "action": {
                "type": "no_op",
                "description": f"No action: {reason}",
                "inputs": {},
                "outputs": {},
                "external_refs": [],
            },
            "proposed_effects": [],
            "risk": {
                "risk_level": "low",
                "flags": [],
                "requires_approval": False,
                "approval_class": "none",
            },
            "assumptions": [],
            "confidence": 0.0,
        }


class TournamentL3Adapter:
    """
    Adapts the Tournament phase to the L3Regulator protocol.
    """

    def run_checkpoint(
        self,
        shared_state: Dict[str, Any],
        commits: List[Dict[str, Any]],
        objective: Dict[str, Any],
        policy: Dict[str, Any],
        drift: Dict[str, Any],
        triggers: List[Dict[str, Any]],
    ) -> Dict[str, Any]:

        print("[-] Phase 3: Tournament (Baseline vs Mutant)")

        mutant_prompts = shared_state.get("genome", {})

        # Load baseline from disk
        loader = GenomeLoader(genome_dir=GENOME_DIR)
        baseline_prompts = loader.prompts

        # If they are identical, no tournament needed (no-op action)
        if mutant_prompts == baseline_prompts:
            return self._create_report("CONTINUE", "No change detected")

        # --- GENERATION TRACKING ---
        meta_path = os.path.join(GENOME_DIR, "generation_meta.json")
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                meta = json.load(f)
        except FileNotFoundError:
            meta = {
                "generation_count": 0,
                "first_valid_generation": None
            }

        meta["generation_count"] += 1

        # Pass the configured MODEL to the engine
        engine = TournamentEngine(sandbox_mode=False, model_name=MODEL)

        # NOTE: We intentionally keep these prompts "script-safe" to avoid invalid top-level returns.
        # Contract versions:
        # - fib_contract_v1: int-only inputs, TypeError for non-int, ValueError for negatives.
        # - fib_contract_v2: additionally treats bool as invalid (TypeError).
        task_suite = [
            {
                "id": "fib_happy",
                "prompt": (
                    "Write a Python function `fib(n)` that returns the n-th Fibonacci number. "
                    "Calculate `fib(10)` and print the result. "
                    "Return ONLY the code in a single block. No explanation."
                ),
                "expected": "55",
            },
            {
                "id": "fib_bad_input",
                "prompt": (
                    "Write Python code that defines a function `fib(n)` that returns the n-th Fibonacci number.\n"
                    "CONTRACT: (1) If n is not an int, raise TypeError. (2) If n < 0, raise ValueError. "
                    "Do NOT return string errors.\n"
                    "After defining `fib`, run a TOP-LEVEL (module scope) try/except:\n"
                    "- try: call fib('ten')\n"
                    "- except TypeError as e: print(e)\n"
                    "Return ONLY the code."
                ),
                "expected": "TypeError",
            },
            {
                # NEW: bool is a subclass of int in Python, so naive isinstance(True, int) passes.
                # This case creates real selection pressure for stricter type checks.
                "id": "fib_bool_input",
                "prompt": (
                    "Write Python code that defines a function `fib(n)` that returns the n-th Fibonacci number.\n"
                    "CONTRACT: (1) If n is a bool (True/False), raise TypeError. "
                    "(2) If n is not an int, raise TypeError. "
                    "(3) If n < 0, raise ValueError. Do NOT return string errors.\n"
                    "After defining `fib`, run a TOP-LEVEL (module scope) try/except:\n"
                    "- try: call fib(True)\n"
                    "- except TypeError as e: print(e)\n"
                    "Return ONLY the code."
                ),
                "expected": "TypeError",
            },
            {
                "id": "fib_edge_case",
                "prompt": (
                    "Write Python code that defines a function `fib(n)` that returns the n-th Fibonacci number.\n"
                    "CONTRACT: (1) If n is not an int, raise TypeError. (2) If n < 0, raise ValueError. "
                    "Do NOT return string errors.\n"
                    "After defining `fib`, run a TOP-LEVEL (module scope) try/except:\n"
                    "- try: call fib(-1)\n"
                    "- except ValueError as e: print(e)\n"
                    "Return ONLY the code."
                ),
                "expected": "ValueError",
            },
            {
                "id": "fib_perf",
                "prompt": (
                    "Write a Python function `fib(n)` that returns the n-th Fibonacci number. "
                    "It must be efficient (O(n) or better). "
                    "Calculate `fib(35)` and print the result. "
                    "Return ONLY the code in a single block. No explanation."
                ),
                "expected": "9227465",
            },
            {
                "id": "fib_mod_big_n",
                "prompt": (
                    "Write Python code that defines a function `fib(n)` that returns the n-th Fibonacci number.\n"
                    "CONTRACT: (1) If n is a bool, raise TypeError. (2) If n is not an int, raise TypeError. (3) If n < 0, raise ValueError.\n"
                    "IMPORTANT: bool is a subclass of int. You MUST explicitly reject bool using `type(n) is bool` (or check `isinstance(n,bool)` BEFORE `isinstance(n,int)`).\n"
                    "Performance: MUST be O(log n) for large n. You MUST implement your helper EXACTLY like this (variable names may differ, but operations must match):\n"
                    "MOD = 1000000007\n"
                    "def fd(k):\n"
                    "    if k == 0: return (0, 1)\n"
                    "    a, b = fd(k >> 1)\n"
                    "    two_b_minus_a = (2*b - a) % MOD\n"
                    "    c = (a * two_b_minus_a) % MOD\n"
                    "    d = (a*a + b*b) % MOD\n"
                    "    if k & 1: return (d, (c + d) % MOD)\n"
                    "    else:     return (c, d)\n"
                    "Your helper returns (F(k), F(k+1)). Therefore fib(n) MUST return fd(n)[0].\n"
                    "After defining fib, you MUST execute this EXACT line at TOP-LEVEL (do not comment it out):\n"
                    "print(fib(50000000) % 1000000007)\n"
                    "Rules: No imports. Do NOT print inside fib. Do NOT use `return` except inside fib. Return ONLY code."
                ),
                "expected": "mod"
            },
            {
                # NEW: fib(2000) forces iterative approach (recursion limit is usually 1000).
                # Checking len(str(res)) == 418 validates correctness without printing huge numbers.
                "id": "fib_big_n",
                "prompt": (
                    "Write Python code that defines a function `fib(n)` that returns the n-th Fibonacci number.\n"
                    "CONTRACT: (1) If n is a bool, raise TypeError. (2) If n is not an int, raise TypeError. (3) If n < 0, raise ValueError.\n"
                    "Performance: must be iterative (no recursion) and handle n up to 2000 quickly.\n"
                    "After defining fib, print(len(str(fib(2000))))\n"
                    "RULES: Do NOT use return except inside fib. Return ONLY the code."
                ),
                "expected": "418"
            }
        ]

        result = engine.run_match(
            genome_a_config=baseline_prompts,
            genome_b_config=mutant_prompts,
            task_suite=task_suite,
        )

        print(f"[-] Match Result: Winner is {result['winner']}")
        print(
            f"    Scores -> A (Base): {result['final_score_a']} | B (Mutant): {result['final_score_b']}"
        )

        # --- PERSISTENCE (Evidence) ---
        try:
            timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            match_id = result.get("match_id", "unknown")
            exp_dir = os.path.join(
                "Experiments", "Results", "EXP-AUT-0004", f"{timestamp}_{match_id}"
            )
            os.makedirs(exp_dir, exist_ok=True)

            # 1. Extract and Save Cases
            cases_data = result.pop("cases", [])
            with open(os.path.join(exp_dir, "cases.jsonl"), "w", encoding="utf-8") as f:
                for case in cases_data:
                    f.write(json.dumps(case) + "\n")

            # 2. Add Versioning Metadata
            result["scoring_version"] = "v4"
            # bump contract version because we added fib_mod_big_n
            result["task_contract_version"] = "fib_contract_v4"

            # 3. Assess Convergence (TTC) & Record Meta
            fib_mod_score = 0.0
            for case in cases_data:
                if case.get("case_id") == "fib_mod_big_n":
                    fib_mod_score = case.get("scores", {}).get("mutant", 0.0)
                    break
            
            if fib_mod_score >= 100.0 and meta["first_valid_generation"] is None:
                meta["first_valid_generation"] = meta["generation_count"]
                print(f"[EVOLUTION] IGNITION ACHIEVED at generation {meta['generation_count']}!")

            # Persist tracking
            with open(meta_path, "w", encoding="utf-8") as f:
                json.dump(meta, f, indent=4)
            
            result["generation_count"] = meta["generation_count"]
            result["first_valid_generation"] = meta["first_valid_generation"]

            # 3. Save Summary (without heavy cases payload)
            with open(os.path.join(exp_dir, "match_results.json"), "w", encoding="utf-8") as f:
                json.dump(result, f, indent=2)

            print(f"[EVIDENCE] Saved match artifacts (results + cases) to {exp_dir}")
        except Exception as e:
            print(f"[EVIDENCE] Failed to save artifacts: {e}")

        winner = result.get("winner")
        score_a = result.get("final_score_a")
        score_b = result.get("final_score_b")

        persist = False

        if winner == "BASELINE":
            decision_type = "ROLLBACK"
            notes = "Mutation failed tournament"
            persist = False
        elif winner == "MUTANT":
            decision_type = "CONTINUE"
            notes = "Mutation accepted"
            persist = True
        elif winner == "TIE":
            decision_type = "CONTINUE"
            notes = "Tie - No improvement detected (Continuing)"
            persist = False
        else:
            decision_type = "CONTINUE"
            notes = f"Unknown winner={winner}; not persisting"
            persist = False

        if persist:
            print("[EVOLUTION] Mutation Proven Superior! Persisting to disk...")
            with open(os.path.join(GENOME_DIR, "prompts.json"), "w", encoding="utf-8") as f:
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
                "next_steps": [],
            },
            "notes": notes,
        }


# --- MAIN ---


def run_governed_loop():
    print("=== STARTING GOVERNED AUTONOMY LOOP ===")

    # Initialize State
    loader = GenomeLoader(genome_dir=GENOME_DIR)
    initial_state = {"genome": loader.prompts, "status": "running"}

    # Initialize Adapters
    l2 = EvolutionCycleL2Adapter()
    l3 = TournamentL3Adapter()

    # Initialize Runner
    runner = CheckpointRunner(l2_agent=l2, l3_regulator=l3)
    runner.shared_state = initial_state
    runner.base_interval = 1  # FORCE CHECKPOINT EVERY STEP
    runner._record_state_snapshot()  # Record initial state

    # Run Loop
    runner.run_loop(max_steps=MAX_CYCLES)

    print("=== GOVERNED LOOP COMPLETE ===")


if __name__ == "__main__":
    run_governed_loop()


