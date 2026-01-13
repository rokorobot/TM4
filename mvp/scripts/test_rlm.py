import sys
import os
import unittest
from typing import List

sys.path.append(os.getcwd())

from mvp.runtime.L1.workspace import Workspace
from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.types import RunSpec, Message

class TestRLM(unittest.TestCase):
    def test_workspace_operations(self):
        ws = Workspace()
        ws.put("doc1", "The quick brown fox jumps over the lazy dog.")
        
        # Test Search
        results = ws.search("brown fox")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['name'], "doc1")
        
        # Test Slice
        span_id = results[0]['span_id']
        content = ws.slice(span_id)
        self.assertIn("brown fox", content)

    def test_recursion_depth_limit(self):
        # Create a spec with max_depth=1 and current depth=2
        spec = RunSpec(
            messages=[Message(role="user", content="Recursion Test")],
            model="test-model",
            adapter="mock",
            tags={"depth": 2, "max_depth": 1}
        )
        
        orchestrator = L2Orchestrator(spec)
        result = orchestrator.run()
        
        self.assertEqual(result.status, "error")
        self.assertIn("Max recursion depth exceeded", result.output_text)

    def test_loop_detection(self):
        spec = RunSpec(
            messages=[Message(role="user", content="Loop Test")],
            model="test-model",
            adapter="mock"
        )
        
        orchestrator = L2Orchestrator(spec)
        
        # First run should be fine (simulated internal check)
        self.assertFalse(orchestrator._detect_loop("Query A"))
        
        # Second run with same query should be detected
        self.assertTrue(orchestrator._detect_loop("Query A"))

if __name__ == '__main__':
    unittest.main()
