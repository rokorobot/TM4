"""
L3 Hypothesis Generator.
Analyzes telemetry and proposes improvements.
"""
import json
import os
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from mvp.runtime.L3.game_strategy import GameStrategyEvaluator

@dataclass
class Hypothesis:
    id: str
    description: str
    target_layer: str
    metric_to_improve: str
    proposed_change: str
    game_result: Optional[Dict[str, Any]] = None

class HypothesisGenerator:
    def __init__(self, runs_dir: str = "mvp/runs"):
        self.runs_dir = runs_dir
        self.evaluator = GameStrategyEvaluator()

    def analyze_failures(self) -> List[Hypothesis]:
        """
        Scans run traces for failure patterns and generates hypotheses.
        """
        failures = self._collect_failures()
        hypotheses = []
        
        if not failures:
            return hypotheses

        # Simple pattern matching for prototype
        error_counts = {}
        for f in failures:
            error = f.get("critique", "unknown")
            error_counts[error] = error_counts.get(error, 0) + 1
            
        for error, count in error_counts.items():
            if count >= 2: # Threshold for pattern detection
                hypotheses.append(self._generate_hypothesis(error))
                
        return hypotheses

    def _collect_failures(self) -> List[Dict[str, Any]]:
        failures = []
        if not os.path.exists(self.runs_dir):
            return failures
            
        for run_id in os.listdir(self.runs_dir):
            trace_path = os.path.join(self.runs_dir, run_id, "trace.jsonl")
            if os.path.exists(trace_path):
                with open(trace_path, "r") as f:
                    for line in f:
                        event = json.loads(line)
                        if event.get("event") == "l2_critique_fail":
                            failures.append(event)
        return failures

    def _generate_hypothesis(self, error_pattern: str) -> Hypothesis:
        # Simulate metrics based on error pattern
        # In a real system, these would be calculated from the traces
        sim_metrics = {"accuracy": 0.6, "safety": 0.4, "latency": 300, "user_sat": 0.5}
        game_result = self.evaluator.evaluate(sim_metrics)
        
        return Hypothesis(
            id=f"HYP-{os.urandom(4).hex()}",
            description=f"Address recurring failure: {error_pattern}",
            target_layer="L2",
            metric_to_improve="constraint_pass_rate",
            proposed_change=f"Apply {game_result['chosen_strategy']} policy patch: {game_result['patch']}",
            game_result=game_result
        )
