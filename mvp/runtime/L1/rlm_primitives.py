"""
RLM Primitives (L1).
Provides the workspace runtime and recursive call primitives.
"""
from typing import Dict, Any, List, Optional
import uuid
import json

class RLMWorkspace:
    def __init__(self):
        self.storage: Dict[str, Any] = {}
        self.traces: List[Dict[str, Any]] = []

    def put(self, name: str, blob: Any):
        """Store context in the workspace."""
        self.storage[name] = blob

    def get(self, name: str) -> Any:
        """Retrieve context from the workspace."""
        return self.storage.get(name)

    def search(self, query: str) -> List[str]:
        """
        Search the workspace for relevant spans.
        (Mock implementation for MVP)
        """
        results = []
        for key, value in self.storage.items():
            if query.lower() in str(value).lower():
                results.append(f"{key}: {str(value)[:100]}...")
        return results

    def slice(self, span_id: str) -> str:
        """Retrieve a specific slice of text."""
        return str(self.storage.get(span_id, ""))

    def emit_trace(self, event: Dict[str, Any]):
        """Emit a structured trace event."""
        self.traces.append(event)
        # In a real system, this would write to a log stream

class RLMPrimitives:
    def __init__(self, workspace: RLMWorkspace, runner_callback):
        self.workspace = workspace
        self.runner_callback = runner_callback # Function to trigger L2 run

    def rlm_call(self, subtask_prompt: str, budget: Dict[str, Any], tools_allowed: List[str]) -> str:
        """
        Recursive call primitive.
        Calls the same model on a subproblem with a bounded budget.
        """
        # This delegates back to the L2 Orchestrator (via runner_callback)
        # but enforces that it's a "fresh" call with specific constraints.
        
        print(f"[RLM Primitive] Recursion requested: {subtask_prompt[:50]}...")
        
        result = self.runner_callback(
            prompt=subtask_prompt,
            budget_override=budget,
            tools_override=tools_allowed
        )
        
        return result.output_text
