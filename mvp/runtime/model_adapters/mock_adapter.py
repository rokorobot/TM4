from typing import List, Dict, Any
from .base import ModelAdapter

class MockAdapter(ModelAdapter):
    """
    Simulates an LLM for testing/sandboxing.
    Returns deterministic responses based on input keywords.
    """
    def generate(self, model: str, messages: List[Any], timeout_s: float = 60.0) -> str:
        prompt = messages[-1].content.lower()
        
        # Simple Simulation Logic
        if "calculate" in prompt:
            if "50 + 50" in prompt:
                return "The result is 100."
            return "Calculation Result"
        
        if "python" in prompt:
            return "print('Hello World')"
            
        return "[Mock] Sandboxed Response"
