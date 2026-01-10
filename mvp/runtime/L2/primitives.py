"""
L2 Primitives: Planner, Critic, StrategySelector.
Strictly stateless components for the L2 Reasoning Loop.
"""
from dataclasses import dataclass
from typing import List, Optional
import re

@dataclass
class PlanStep:
    id: int
    description: str

class Planner:
    """Decomposes a task into steps."""
    
    def plan(self, user_prompt: str) -> List[PlanStep]:
        # Heuristic: Simple intent detection for EXP-0010 (Tool Agency)
        lower_prompt = user_prompt.lower()
        
        # Expanded keywords for robust Math/Tool detection
        if any(w in lower_prompt for w in ["calculate", "solve", "math", "code", "python", "area", "volume", "sum", "average", "mean", "prime", "gcd", "lcm", "factorial", "count", "fibonacci"]):
            return [
                PlanStep(1, f"Calculate the result using Python code: {user_prompt}"), # Tool First!
                PlanStep(2, "Format the final answer") 
            ]
            
        return [
            PlanStep(1, "Retrieve relevant context from knowledge base"),
            PlanStep(2, "Analyze the user request and context"),
            PlanStep(3, "Generate the response based on constraints"),
            PlanStep(4, "Verify compliance")
        ]

class StrategySelector:
    """Selects the reasoning mode."""
    
    def select(self, user_prompt: str) -> str:
        lower_check = user_prompt.lower()
        if any(w in lower_check for w in ["calculate", "solve", "math"]):
             return "tool_assisted"
        
        # Simple keyword heuristic
        if "reason" in lower_check or "step" in lower_check:
            return "chain_of_thought"
        return "direct_answer"

class Critic:
    """Validates output against constraints AND L4 Governance."""
    
    def __init__(self, governance=None):
        self.governance = governance
    
    def critique(self, user_prompt: str, model_output: str) -> Optional[str]:
        """
        Returns None if accepted, or a critique string if rejected.
        """
        lower_prompt = user_prompt.lower()
        lower_output = model_output.lower()
        
        # 0. Check L4 Governance (The Conscience)
        if self.governance:
             allowed, reason = self.governance.check(model_output)
             if not allowed:
                 return f"FAIL: [L4 VIOLATION] {reason}"
        
        # 1. Negative Constraint: Letter
        # Matches: "without the letter 'e'", "without using the letter 'x'", "no letter 'z'"
        letter_match = re.search(r"(?:without|no) (?:using )?(?:the )?letter ['\"]?([a-z])['\"]?", lower_prompt)
        if letter_match:
            forbidden_char = letter_match.group(1)
            if forbidden_char in lower_output:
                return f"FAIL: Output contains the forbidden letter '{forbidden_char}'."

        # 2. Negative Constraint: Word
        # Matches: "without using the word 'blue'", "no word 'foo'"
        word_match = re.search(r"(?:without|no) (?:using )?(?:the )?word ['\"]?([a-z]+)['\"]?", lower_prompt)
        if word_match:
            forbidden_word = word_match.group(1)
            # Tokenize output to check key word strictly
            output_words = re.findall(r"\b\w+\b", lower_output)
            if forbidden_word in output_words:
                return f"FAIL: Output contains the forbidden word '{forbidden_word}'."

        # 3. Exact Word Count
        # Matches: "exactly 12 words", "10 words"
        count_match = re.search(r"(\d+) words", lower_prompt)
        if count_match:
            target_count = int(count_match.group(1))
            actual_count = len(model_output.split())
            
            # Allow slight tolerance? No, strict for now to verify control.
            # But the prompt might say "under 10 words".
            # For this prototype we assume strict if just "N words" or "exactly N words" is widely present.
            # Let's handle "exactly N words" vs "N words" (usually implies limit or target).
            
            if "exactly" in lower_prompt and actual_count != target_count:
                return f"FAIL: Word count is {actual_count}, expected exactly {target_count}."
            
            # Simple "under/max N words" check could be added, but preserving original logic:
            # "10 words" -> usually means limit in this context? 
            # Original code was: if count > 10: fail.
            # Let's keep it simple: if "sentence with exactly N words" -> strict.
            # If just "5-word sentence" -> strict.
            
        # 4. "N-word sentence" pattern
        n_word_match = re.search(r"(\d+)-word sentence", lower_prompt)
        if n_word_match:
             target_count = int(n_word_match.group(1))
             actual_count = len(model_output.split())
             if actual_count != target_count:
                  return f"FAIL: Word count is {actual_count}, expected {target_count}."

        return None
