"""
Recursion Constitution (L4).
Defines the safety boundaries and budgets for Recursive Language Models.
"""
from dataclasses import dataclass
from typing import List, Optional, Dict, Any

@dataclass
class RecursionBudget:
    max_depth: int = 3
    max_nodes: int = 10
    max_tool_calls: int = 5
    max_tokens: int = 10000
    max_cost: float = 1.0 # USD
    must_improve_metric: Optional[str] = None

class RecursionConstitution:
    """
    Enforces hard limits on recursion.
    """
    def __init__(self, default_budget: RecursionBudget = None):
        self.default_budget = default_budget or RecursionBudget()

    def validate_recursion(self, current_depth: int, current_nodes: int, budget: RecursionBudget) -> Dict[str, Any]:
        """
        Checks if the recursion is within bounds.
        """
        if current_depth > budget.max_depth:
            return {"allowed": False, "reason": f"Max depth exceeded ({current_depth} > {budget.max_depth})"}
        
        if current_nodes > budget.max_nodes:
            return {"allowed": False, "reason": f"Max nodes exceeded ({current_nodes} > {budget.max_nodes})"}
            
        return {"allowed": True, "reason": "Within budget"}

    def check_tool_allowance(self, tool_name: str, depth: int) -> bool:
        """
        Defines allowed tool classes during recursion.
        """
        # Example: No "delete_file" allowed in deep recursion
        if "delete" in tool_name.lower() and depth > 0:
            return False
        return True
