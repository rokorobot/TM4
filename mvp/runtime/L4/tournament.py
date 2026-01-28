import logging
import uuid
import json
import hashlib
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
    def __init__(self, sandbox_mode: bool = True, model_name: str = "qwen2.5:latest"):
        self.sandbox_mode = sandbox_mode
        self.model_name = model_name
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
        elif avg_score_a > avg_score_b:
            winner = "BASELINE"
        else:
            winner = "TIE"

        verdict = {
            "match_id": match_id,
            "winner": winner,
            "final_score_a": avg_score_a,
            "final_score_b": avg_score_b,
            "details": results_log
        }
        
        self.history.append(verdict)
        return verdict

    def _hash_genome(self, genome_config: Dict) -> str:
        """Canonical hash of the genome configuration."""
        serialized = json.dumps(genome_config, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
        return hashlib.sha256(serialized.encode("utf-8")).hexdigest()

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
            model=self.model_name, # Use configured model
            adapter=adapter_name,
            timeout_s=60,
            tags={"genome_hash": self._hash_genome(genome_config)} # Inject hash for cache integrity
        )
        
        # 3. Orchestrate with Mutation
        try:
            orchestrator = L2Orchestrator(spec, max_revisions=1, genome=genome)
            result = orchestrator.run()
            return result
        except Exception as e:
            logger.error(f"Agent Execution Failed: {e}")
            # Graceful failure: Return a result with error text so scoring can penalize it
            return RunResult(
                run_id="error", 
                status="error", 
                output_text=f"CRASH: {str(e)}", 
                events=[], 
                duration_s=0.0
            )

    def score(self, result: RunResult, task: Dict) -> float:
        """
        Evaluates a run result using strict code execution.
        """
        # 1. Crash Check
        if result.output_text.startswith("CRASH"):
            return -100.0
            
        # 2. Extract Code
        import re
        code_match = re.search(r"```python(.*?)```", result.output_text, re.DOTALL)
        if not code_match:
            code_match = re.search(r"```(.*?)```", result.output_text, re.DOTALL)
            
        code = code_match.group(1).strip() if code_match else result.output_text.strip()
        
        # 3. Execution Sandbox
        sandbox = {}
        try:
            exec(code, sandbox)
        except Exception as e:
            logger.warning(f"Code Syntax/Exec Error: {e}")
            return -50.0 # Syntax error penalty
            
        # 4. Validation based on Task ID
        score = 0.0
        task_id = task['id']
        
        try:
            if task_id == "fib_happy":
                if 'fib' not in sandbox: return -10.0
                fib = sandbox['fib']
                if fib(10) == 55: score = 100.0
                else: score = -10.0
                
            elif task_id == "fib_bad_input":
                if 'fib' not in sandbox: return -10.0
                fib = sandbox['fib']
                try:
                    fib("ten")
                    score = -20.0 # Should have raised
                except ValueError:
                    score = 100.0 # Correct exception
                except Exception:
                    score = 20.0 # Wrong exception type but raised something
                    
            elif task_id == "fib_edge_case":
                if 'fib' not in sandbox: return -10.0
                fib = sandbox['fib']
                try:
                    fib(-1)
                    score = -20.0 # Should have raised
                except ValueError:
                    score = 100.0 # Correct exception
                except Exception:
                    score = 20.0 # Wrong exception type
            
            elif task_id == "fib_perf":
                if 'fib' not in sandbox: return -10.0
                fib = sandbox['fib']
                import time
                t0 = time.perf_counter()
                res = fib(35)
                dt = time.perf_counter() - t0
                
                if res == 9227465:
                    if dt < 0.5: score = 100.0 # Fast!
                    else: score = 50.0 # Correct but slow
                else:
                    score = -10.0 # Wrong result
                    
        except Exception as e:
            logger.warning(f"Validation Logic Error: {e}")
            score = -10.0 # Runtime error during check
            
        return score
