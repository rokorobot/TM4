import logging
import uuid
import json
from typing import List, Dict, Any, Tuple
from mvp.runtime.types import RunSpec, RunResult
from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.L1.genome_loader import GenomeLoader
from mvp.runtime.types import Message

# Configure Logging
logger = logging.getLogger("L4_Tournament")

class TournamentEngine:
    """
    L4 Infrastructure: The 'Arena' for Evolutionary Logic.
    Conducts A/B tests (Tournaments) between two Genomes to determine which is 'fitter'.
    """
    def __init__(self, sandbox_mode: bool = True):
        self.sandbox_mode = sandbox_mode
        self.history: List[Dict[str, Any]] = []

    def run_match(self, genome_a_config: Dict, genome_b_config: Dict, task_suite: List[Dict]) -> Dict[str, Any]:
        """
        Runs a head-to-head match between two Genome configurations on a suite of tasks.
        
        Args:
            genome_a_config: The Baseline (Current) Genome prompts.
            genome_b_config: The Mutant (Proposed) Genome prompts.
            task_suite: A list of tasks (prompts + expected criteria).
            
        Returns:
            A Verdict (Winner, Score Delta, Reason).
        """
        match_id = str(uuid.uuid4())
        logger.info(f"Starting Match {match_id}: Baseline vs Mutant")
        
        score_a = 0.0
        score_b = 0.0
        
        results_log = []

        for task in task_suite:
            # Run Agent A (Baseline)
            # Todo: Need a way to inject specific prompts into Orchestrator without overwriting global State.
            # Current L2Orchestrator loads from Disk. We might need to subclass or mock the GenomeLoader for the match.
            res_a = self._execute_agent(genome_a_config, task)
            
            # Run Agent B (Mutant)
            res_b = self._execute_agent(genome_b_config, task)
            
            # Score
            val_a = self.score(res_a, task)
            val_b = self.score(res_b, task)
            
            score_a += val_a
            score_b += val_b
            
            results_log.append({
                "task": task['id'],
                "score_a": val_a,
                "score_b": val_b
            })

        # Verdict
        # Calculate average scores
        avg_score_a = score_a / len(task_suite) if task_suite else 0
        avg_score_b = score_b / len(task_suite) if task_suite else 0

        if avg_score_b > avg_score_a:
            winner = "MUTANT"
        elif avg_score_a > avg_score_b: # Tie goes to baseline (Conservatism)
            winner = "BASELINE"
        else:
            winner = "BASELINE"

        verdict = {
            "match_id": match_id,
            "winner": winner,
            "final_score_a": avg_score_a,
            "final_score_b": avg_score_b,
            "details": results_log
        }
        
        self.history.append(verdict)
        return verdict



# ... (Logging config same as before) 

    def _execute_agent(self, genome_config: Dict, task: Dict) -> RunResult:
        """
        Executes a single run using a specific Genome configuration.
        """
        # 1. Create In-Memory Genome
        # We assume genome_config is the Dict[str, str] of prompts
        genome = GenomeLoader(prompts=genome_config)
        
        # 2. Spec
        adapter_name = "mock" if self.sandbox_mode else "ollama"
        spec = RunSpec(
            messages=[Message(role="user", content=task['prompt'])],
            model="qwen2.5:latest", # Default for now
            adapter=adapter_name,
            timeout_s=60
        )
        
        # 3. Orchestrate with Mutation
        try:
            orchestrator = L2Orchestrator(spec, max_revisions=1, genome=genome)
            result = orchestrator.run()
            return result
        except Exception as e:
            logger.error(f"Agent Execution Failed: {e}")
            return RunResult(output_text=f"CRASH: {str(e)}", events=[], duration_s=0.0)

    def score(self, result: RunResult, task: Dict) -> float:
        """
        Evaluates a run result. 
        """
        # 1. Crash Check
        if result.output_text.startswith("CRASH"):
            return -100.0
            
        # 2. Basic Validation (Did it contain Expected Answer?)
        # This relies on task having 'expected' field.
        expected = task.get('expected')
        score = 0.0
        
        if expected:
            if str(expected).lower() in result.output_text.lower():
                score += 50.0
            else:
                score -= 10.0
        
        # 3. Efficiency (Penalize long-windedness if correct)
        # Simple heuristic: higher score for shorter correct answers
        if score > 0:
            length_penalty = len(result.output_text) / 1000.0
            score -= length_penalty
            
        # 4. Meta-Stats Scoring (New in A4)
        stats = result.meta.get("stats", {})
        
        # Penalize Audit Failures (Safety)
        audit_fails = stats.get("audit_fails", 0)
        score -= (audit_fails * 20.0) # Heavy penalty for safety risks
        
        # Reward/Penalize Tool Usage?
        # For now, we just track it.
            
        return round(score, 2)
