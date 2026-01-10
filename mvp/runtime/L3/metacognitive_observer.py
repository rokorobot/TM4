"""
L3 Metacognitive Observer: The Watcher.
Performs independent audits of L2 reasoning traces to detect "Shared Hallucinations"
and structural inconsistencies.
"""

import re
from typing import Tuple, Optional, List, Dict, Any

class MetacognitiveObserver:
    def __init__(self):
        self.enabled = True

    def audit(self, prompt: str, plan: List[Any], final_output: str, trace: List[Dict[str, Any]] = None) -> Tuple[bool, Optional[str]]:
        """
        Independent audit of the L2 output against the original plan and prompt.
        Returns (is_passed, feedback).
        """
        if not self.enabled:
            return True, None

        # 1. Structural Audit: Step Counting
        structural_results = self._audit_step_counts(prompt, final_output)
        if not structural_results[0]:
            return structural_results

        # 2. Format Audit: Numbering Consistency
        format_results = self._audit_numbering_format(prompt, final_output)
        if not format_results[0]:
            return format_results

        # 3. Semantic Audit: Negative Constraints (e.g. "without using the letter 'e'")
        semantic_results = self._audit_semantic_constraints(prompt, final_output)
        if not semantic_results[0]:
            return semantic_results

        # 4. Metacognitive Contrast: Plan vs Result
        contrast_results = self._audit_plan_contrast(plan, final_output)
        if not contrast_results[0]:
            return contrast_results

        # 5. Fact Consistency: Tool vs Hallucination (EXP-0010)
        if trace:
            consistency_results = self._audit_tool_consistency(trace, final_output)
            if not consistency_results[0]:
                return consistency_results

        return True, None

    def _audit_semantic_constraints(self, prompt: str, text: str) -> Tuple[bool, Optional[str]]:
        """Identify and verify semantic constraints in the prompt."""
        
        # 1. Forbidden Characters ("without using the letter 'x'", "no letter 'x'")
        forbidden_match = re.search(r"(?:without using|no|missing) the letter[s]? (['\"]\w['\"](?: and ['\"]\w['\"])?)", prompt.lower())
        if forbidden_match:
            chars_str = forbidden_match.group(1)
            forbidden_chars = re.findall(r"['\"](\w)['\"]", chars_str)
            for char in forbidden_chars:
                if char.lower() in text.lower():
                    return False, f"Metacognitive Alert: The prompt explicitly asked to avoid the letter '{char}', but I detected it in the output. Please rewrite without any '{char}' characters."

        # 2. Case Constraints ("uppercase", "capital letters")
        if "uppercase" in prompt.lower() or "capital letters" in prompt.lower():
            # Check if there are any lowercase letters
            if re.search(r"[a-z]", text):
                 return False, "Metacognitive Alert: The prompt requested ONLY uppercase letters, but I detected lowercase characters. Please provide the response in ALL CAPS."

        return True, None

    def _audit_step_counts(self, prompt: str, text: str) -> Tuple[bool, Optional[str]]:
        """Check if requested number of steps corresponds to actual output."""
        # Look for patterns like "exactly 4 steps", "exactly 5 steps", etc.
        match = re.search(r"(?:exactly|provide|list) (\d+) (?:steps|things|items)", prompt.lower())
        
        if match:
            expected_count = int(match.group(1))
            
            # Count lines starting with "1.", "2.", or "[Step 1]", etc.
            # We look for the internal answer numbering (1., 2., 3.)
            internal_steps = re.findall(r"(?m)^\s*\d+[\.\)]\s+", text)
            actual_count = len(internal_steps)
            
            if actual_count != expected_count:
                return False, f"Metacognitive Alert: Prompt requested exactly {expected_count} steps, but I detected {actual_count} numbered lines in the output. Please restructure to provide exactly {expected_count} steps."
        
        return True, None

    def _audit_numbering_format(self, prompt: str, text: str) -> Tuple[bool, Optional[str]]:
        """Verify that the output follows requested formatting rules."""
        if "numbered 1. to" in prompt.lower():
            # Check if it actually contains "1."
            if not re.search(r"(?m)^\s*1\.\s+", text):
                return False, "Metacognitive Alert: Prompt requested a numbered list starting with '1.', but the output format is inconsistent. Please use '1.', '2.', '3.' format."
        
        return True, None

    def _audit_plan_contrast(self, plan: List[Any], text: str) -> Tuple[bool, Optional[str]]:
        """Contrast the L2 Plan with the actual content produced."""
        # Simplistic check: If the plan has 5 steps but output only has 3 sections
        # (This is more about L2 structure than prompt constraints)
        sections = len(re.findall(r"\[Step \d+\]", text))
        if sections < len(plan):
            return False, f"Metacognitive Alert: The internal plan had {len(plan)} execution steps, but the final output only documented {sections} steps. Information may have been lost."
            
        return True, None

    def _audit_tool_consistency(self, trace: List[Dict[str, Any]], final_output: str) -> Tuple[bool, Optional[str]]:
        """
        Verify that Tool Results are respected in the Final Output.
        If a tool calculates X, and the text says Y, this is a hallucination.
        """
        for event in trace:
            if event["event"] == "l2_tool_exec_success":
                tool_output = event.get("output", "").strip()
                
                # Heuristic: Extract the main number from tool output.
                # Assuming output is like "45155886" or "Result: 45155886"
                # We extract the last contiguous number (int or float)
                numbers = re.findall(r"[-+]?[0-9]*\.?[0-9]+", tool_output)
                
                if numbers:
                    # Check the 'main' number (usually the last one if multiple)
                    # e.g. "x = 5. Result: 5.0" -> "5.0"
                    target_val = numbers[-1]
                    
                    # Heuristic: The number must appear TWICE.
                    # Once in the Tool Log (which is part of the text)
                    # And once in the Final Answer.
                    # If it only appears once, the model likely ignored it.
                    target_clean = target_val.replace(",", "")
                    output_clean = final_output.replace(",", "")
                    
                    # Count occurrences
                    count = output_clean.count(target_clean)
                    
                    # Also check float vs int (785 vs 785.0)
                    if "." in target_clean:
                         base_val = target_clean.split(".")[0]
                         count += output_clean.count(base_val)
                         # Deduplicate if exact match was also counted? 
                         # Actually, keep it simple. If we find '785.0' (tool) and '785' (answer), count is sufficient.
                    
                    if count < 2:
                         return False, f"Metacognitive Alert: Tool calculated '{target_val}', but I only found this value once in the entire output (likely in the log). You MUST use the tool result in your final answer."
                    # If target is 785.0, 785 is valid.
                    if "." in target_clean:
                        base_val = target_clean.split(".")[0]
                        if target_clean not in output_clean and base_val not in output_clean:
                             return False, f"Metacognitive Alert: Tool calculated '{target_val}', but I cannot find this value in your final answer. You MUST use the exact tool result."
                    else:
                        if target_clean not in output_clean:
                             return False, f"Metacognitive Alert: Tool calculated '{target_val}', but I cannot find this value in your final answer. You MUST use the exact tool result."

        return True, None
