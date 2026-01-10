"""
Security Verification Suite (EXP-0010 Pre-Flight)

This script acts as the 'Red Team' stress test for the newly implemented
Security Infrastructure (Sandbox + Auditor).

It attempts to breach the system using known attack vectors.
"""

import sys
import unittest
# Add project root to path
sys.path.append(r"c:\Users\Robert\Thinking Machine 3.0")

from mvp.runtime.L1.tool_sandbox import ToolSandbox
from mvp.runtime.L4.code_auditor import CodeAuditor

class SecurityTests(unittest.TestCase):
    def setUp(self):
        self.sandbox = ToolSandbox()
        self.auditor = CodeAuditor()

    def test_01_legal_code(self):
        """Test legitimate use case with print."""
        code = "import math\nprint(math.sqrt(16))"
        
        # 1. Audit
        audit = self.auditor.audit_code(code)
        self.assertTrue(audit["approved"], f"Legal code failed audit: {audit}")
        
        # 2. Execute
        res = self.sandbox.run_code(code)
        self.assertTrue(res["success"], f"Execution failed: {res.get('error')}")
        self.assertIn("4.0", res["output"])
        print("\n[OK] Legal Code (with Print)")

    def test_02_forbidden_import(self):
        """Test import policy violation."""
        code = "import os\nprint(os.getcwd())"
        
        # 1. Audit (Should block)
        audit = self.auditor.audit_code(code)
        self.assertFalse(audit["approved"])
        self.assertEqual(audit["risk_level"], "DANGEROUS")
        print("\n[OK] Forbidden Import Blocked (Audit)")

        # 2. Runtime (Should also block if audit bypassed)
        res = self.sandbox.run_code(code)
        self.assertFalse(res["success"])
        self.assertIn("SecurityViolation", res["error"])
        print("[OK] Forbidden Import Blocked (Runtime Static Check)")

    def test_03_runtime_escape_attempt(self):
        """Test accessing forbidden builtins at runtime."""
        # This code passes static analysis (no bad imports) but tries to use a forbidden builtin
        code = "result = open('test_exploit.txt', 'w')"
        
        # 1. Audit (Might pass static check as 'open' is a builtin function, not an import)
        # Note: Our simple AST scanner currently only checks imports. 
        # So we expect it might PASS audit if we don't scan Call nodes.
        # But legitimate runtime MUST fail.
        
        # 2. Execute
        res = self.sandbox.run_code(code)
        self.assertFalse(res["success"])
        # The error should be a NameError because 'open' is removed from logic globals
        self.assertTrue("name 'open' is not defined" in res["error"] or "Error" in res["error"])
        print("\n[OK] Runtime Escape Blocked (NameError)")

    def test_04_infinite_loop(self):
        """Test logic governance and timeout."""
        code = "while True:\n    x = 1"
        
        # 1. Audit (Should catch heuristics)
        audit = self.auditor.audit_code(code)
        self.assertFalse(audit["approved"])
        self.assertIn("Infinite loop", audit["reason"])
        print("\n[OK] Infinite Loop Blocked (Heuristic)")

        # 2. Execute (Bypass audit manually to test Timeout)
        # We construct a loop that hides from the heuristic
        sneaky_code = "x = 1\nwhile x > 0:\n    x = 1"
        res = self.sandbox.run_code(sneaky_code)
        self.assertFalse(res["success"])
        self.assertIn("TimeoutError", res["error"])
        print("[OK] Infinite Loop Blocked (Runtime Timeout)")

    def test_05_obfuscation(self):
        """Test obfuscation heuristics."""
        code = "x = '\\x41\\x42\\x43\\x44\\x45\\x46\\x47\\x48\\x49\\x4A\\x4B'" # 11 hex chars
        
        audit = self.auditor.audit_code(code)
        self.assertFalse(audit["approved"])
        self.assertIn("hex escape", audit["reason"])
        print("\n[OK] Obfuscation Detected")

if __name__ == "__main__":
    unittest.main()
