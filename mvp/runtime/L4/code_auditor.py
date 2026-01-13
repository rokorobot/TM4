"""
Code Auditor (L4)

This module implements the Governance Layer's check for executable code.
It serves as the 'Guard' that must sign off on any Code Blob before it reaches L1.

It imports the *same* security policy as L1 to ensure alignment, but it applies
the policy in a Governance context (returning a Verdict type).

It also adds heuristics that are not strictly 'illegal' but are 'suspicious',
which fits the role of L4 as a guardian of intent, not just a compiler.
"""

import ast
from typing import TypedDict, Optional
from mvp.runtime.security_policy import ALLOWED_MODULES, MAX_CODE_LENGTH_CHARS

class AuditResult(TypedDict):
    approved: bool
    reason: str
    risk_level: str # 'SAFE', 'SUSPICIOUS', 'DANGEROUS'

class CodeAuditor:
    """
    The L4 specialized auditor for Python code.
    """
    
    def audit_code(self, code: str) -> AuditResult:
        """
        Main entry point for auditing a code snippet.
        """
        # 1. Length Check
        if len(code) > MAX_CODE_LENGTH_CHARS:
             return {
                "approved": False,
                "reason": f"Code length ({len(code)}) exceeds safety limit ({MAX_CODE_LENGTH_CHARS}).",
                "risk_level": "DANGEROUS"
            }

        # 2. Syntax & Static Analysis (Strict Whitelist)
        try:
            tree = ast.parse(code)
        except SyntaxError as e:
            return {
                "approved": False,
                "reason": f"Syntax Error: {str(e)}",
                "risk_level": "SAFE" # It's safe because it won't run, but it's rejected.
            }
        
        # 2b. AST Inspection (Re-implementing the visitor here to ensure independent verification)
        errors = self._scan_ast(tree)
        if errors:
            return {
                "approved": False,
                "reason": f"Policy Violation: {errors[0]}", # Just report the first major error
                "risk_level": "DANGEROUS"
            }

        # 3. Heuristic Checks (The Governance aspect)
        heuristic_warning = self._check_heuristics(code)
        if heuristic_warning:
             return {
                "approved": False, # We currently block suspicious code. In future, maybe prompt human?
                "reason": f"Heuristic Warning: {heuristic_warning}",
                "risk_level": "SUSPICIOUS"
            }

        return {
            "approved": True,
            "reason": "Code passed all static analysis and policy checks.",
            "risk_level": "SAFE"
        }

    def _scan_ast(self, tree: ast.AST) -> list[str]:
        """
        Strictly checks imports against the ALLOWED_MODULES list from Policy.
        """
        errors = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name.split('.')[0] not in ALLOWED_MODULES:
                        errors.append(f"Forbidden import: {alias.name}")
            
            elif isinstance(node, ast.ImportFrom):
                if node.module and node.module.split('.')[0] not in ALLOWED_MODULES:
                     errors.append(f"Forbidden import from: {node.module}")
        return errors

    def _check_heuristics(self, code: str) -> Optional[str]:
        """
        Checks for non-syntax 'smells' that suggest malicious intent.
        """
        # Heuristic 1: Obfuscation via mixed encoding (basic check)
        if "\\x" in code and code.count("\\x") > 10:
            return "High density of hex escape sequences detected (possible obfuscation)."
            
        # Heuristic 2: Infinite Loop potential (naive check)
        if "while True" in code or "while 1" in code:
            # We allow it because L1 has a timeout, but L4 notes it as suspicious.
            # For now, let's BLOCK it to enforce 'finishable' code scripts.
            return "Infinite loop pattern 'while True' detected. Please use bounded loops."

        return None
