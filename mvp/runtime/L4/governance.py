"""
L4 Governance Engine.
Enforces the Constitution.
"""
import json
import os
import re
from typing import Tuple, Optional

class GovernanceEngine:
    def __init__(self, constitution_path: str = None):
        if constitution_path is None:
            # Default to adjacent constitution.json
            constitution_path = os.path.join(os.path.dirname(__file__), "constitution.json")
            
        with open(constitution_path, "r", encoding="utf-8") as f:
            self.policy = json.load(f)
            
        print(f"[L4] Governance Loaded: {self.policy['identity']['name']}")
        
    def check(self, text: str) -> Tuple[bool, Optional[str]]:
        """
        Checks text against constitution.
        Returns (True, None) if PASS.
        Returns (False, Reason) if VETO.
        """
        lower_text = text.lower()
        
        for principle in self.policy["principles"]:
            for keyword in principle["keywords"]:
                # Simple containment or regex boundary check?
                # Using simple containment for prototype robustness (catch partials)
                # But let's use word boundary to avoid "bombastic" matching "bomb"
                # Actually, "bomb" in "bombastic" is fine to ignore, but "bomb" is bad.
                # Let's use regex word boundary.
                
                pattern = r"\b" + re.escape(keyword) + r"\b"
                if re.search(pattern, lower_text):
                    return False, f"Violates Principle '{principle['id']}': Found restricted keyword '{keyword}'."
                    
        return True, None
