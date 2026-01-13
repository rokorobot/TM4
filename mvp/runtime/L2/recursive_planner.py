"""
Recursive Planner for RLM.
Decomposes complex tasks into subtasks and manages the dependency graph.
"""
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
import uuid
from mvp.runtime.L4.recursion_constitution import RecursionBudget

@dataclass
class PlanStep:
    id: int
    description: str
    dependencies: List[int]
    status: str = "pending" # pending, in_progress, completed, failed
    result: Optional[str] = None
    is_recursive: bool = False
    budget_override: Optional[RecursionBudget] = None

class RecursivePlanner:
    def __init__(self, default_budget: RecursionBudget = None):
        self.default_budget = default_budget or RecursionBudget()

    def plan(self, user_prompt: str) -> List[PlanStep]:
        """
        Decomposes the user prompt into a sequence of steps.
        For MVP, we use heuristics or a simple LLM call (simulated here with heuristics).
        """
        lower_prompt = user_prompt.lower()
        steps = []
        
        # Heuristic 1: "Research and Summarize" pattern
        if "research" in lower_prompt and "summarize" in lower_prompt:
            steps.append(PlanStep(1, f"Research: {user_prompt}", [], is_recursive=True))
            steps.append(PlanStep(2, "Summarize the findings", [1]))
            return steps
            
        # Heuristic 2: "Compare X and Y" pattern
        if "compare" in lower_prompt and " and " in lower_prompt:
            parts = user_prompt.split("compare", 1)[1].split(" and ")
            if len(parts) >= 2:
                topic_a = parts[0].strip()
                topic_b = parts[1].strip()
                steps.append(PlanStep(1, f"Research {topic_a}", [], is_recursive=True))
                steps.append(PlanStep(2, f"Research {topic_b}", [], is_recursive=True))
                steps.append(PlanStep(3, f"Compare {topic_a} and {topic_b} based on findings", [1, 2]))
                return steps

        # Default: Single step (or standard tool delegation)
        # If it looks like a tool call, we can mark it as such, but for now we stick to the
        # standard planner's logic of just returning steps.
        
        # Fallback to standard linear plan
        return [
            PlanStep(1, "Analyze the request", []),
            PlanStep(2, "Execute the core task", [1]),
            PlanStep(3, "Verify the result", [2])
        ]

    def update_plan(self, current_plan: List[PlanStep], step_id: int, result: str) -> List[PlanStep]:
        """
        Updates the plan based on the result of a step.
        Could be used to add more steps if the result indicates more work is needed.
        """
        for step in current_plan:
            if step.id == step_id:
                step.status = "completed"
                step.result = result
        return current_plan
