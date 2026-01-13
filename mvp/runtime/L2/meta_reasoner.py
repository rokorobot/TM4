"""
Meta-Reasoner for RLM.
Provides high-level cognitive control, loop detection, and strategy shifting.
"""
from typing import List, Dict, Any
import hashlib

class MetaReasoner:
    def __init__(self):
        self.thought_history = []
        self.state_hashes = set()

    def observe(self, step_description: str, result: str, current_depth: int = 0) -> Dict[str, Any]:
        """
        Observes the execution of a step and returns a meta-cognitive assessment.
        Acts as the 'Stopper' for RLM.
        """
        # 1. Loop Detection (Exact Match)
        state_hash = hashlib.md5((step_description + result).encode()).hexdigest()
        if state_hash in self.state_hashes:
            return {
                "status": "loop_detected",
                "action": "stop",
                "reason": "Identical step and result observed previously (Exact Loop)."
            }
        self.state_hashes.add(state_hash)
        
        # 2. Thrash Detection (Repeated Failure)
        if "error" in result.lower() or "fail" in result.lower():
             # Simple counter for consecutive failures could be added here
             return {
                "status": "failure_detected",
                "action": "retry_with_correction",
                "reason": "Step execution failed."
            }

        # 3. Depth/Progress Check (Heuristic)
        # If depth is high but result is short/empty, might be thrashing
        if current_depth > 2 and len(result) < 20:
             return {
                "status": "thrash_detected",
                "action": "stop",
                "reason": "Deep recursion yielding minimal results (Thrashing)."
             }

        self.thought_history.append({"step": step_description, "result": result})
        
        return {
            "status": "nominal",
            "action": "continue",
            "reason": "Progress looks good."
        }

    def suggest_strategy(self, task_description: str) -> str:
        """
        Suggests a high-level strategy based on the task type.
        """
        if "research" in task_description.lower():
            return "depth_first_search"
        if "creative" in task_description.lower() or "write" in task_description.lower():
            return "iterative_refinement"
        return "linear_execution"
