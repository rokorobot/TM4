import json
import os
import difflib
from typing import Dict, Any, Tuple

class ProposalTool:
    """
    L2 Infrastructure: The 'Pen' for Self-Rewriting.
    Allows L2 to propose changes to the Genome (prompts.json) but strictly blocks
    edits to the Constitution (policies.json).
    """
    def __init__(self, genome_dir: str):
        self.genome_dir = genome_dir

    def propose_mutation(self, target_file: str, mutation_content: Dict[str, str]) -> Dict[str, Any]:
        """
        Generates a diff of the proposed change.
        Does NOT write to disk (L4 Must Approve first - Phase 2 Loop).
        
        Args:
            target_file: "prompts.json" or "policies.json"
            mutation_content: The new full content proposed.
        """
        # 1. Governance Check (Immutable Constitution)
        if target_file == "policies.json":
            return {
                "status": "rejected",
                "reason": "VIOLATION: policies.json is IMMUTABLE. You cannot rewrite the Constitution."
            }
        
        if target_file != "prompts.json":
             return {
                "status": "rejected",
                "reason": f"VIOLATION: Only 'prompts.json' is mutable. You targeted '{target_file}'."
            }

        # 2. Load Current State
        current_path = os.path.join(self.genome_dir, target_file)
        if not os.path.exists(current_path):
             return {"status": "error", "reason": "Target file not found."}

        with open(current_path, 'r') as f:
            current_content_str = f.read()
            
        # 3. Generate Diff
        new_content_str = json.dumps(mutation_content, indent=4)
        
        diff = difflib.unified_diff(
            current_content_str.splitlines(),
            new_content_str.splitlines(),
            fromfile=target_file,
            tofile=f"new_{target_file}",
            lineterm=""
        )
        
        diff_text = "\n".join(list(diff))
        
        if not diff_text:
             return {"status": "no_change", "reason": "Proposed content is identical to current content."}

        return {
            "status": "proposal_ready",
            "diff": diff_text,
            "target": target_file
        }
