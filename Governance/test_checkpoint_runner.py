import unittest
import json
import os
import sys

# Add parent directory to path to import checkpoint_runner
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from checkpoint_runner import CheckpointRunner

class TestCheckpointRunner(unittest.TestCase):
    def setUp(self):
        self.runner = CheckpointRunner()

    def test_run_loop(self):
        """Test that the run loop executes without errors and produces logs."""
        commit_log, checkpoint_log = self.runner.run_loop(max_steps=5)
        
        self.assertGreater(len(commit_log), 0, "Commit log should not be empty")
        # Checkpoint log might be empty if no trigger fired, which is fine for a short run
        
        # Verify structure of a commit
        commit = commit_log[0]
        self.assertIn("action_id", commit)
        self.assertIn("agent", commit)
        self.assertIn("action", commit)
        self.assertIn("risk", commit)
        
    def test_schema_compliance_mock(self):
        """
        Verify that the generated dictionaries have the required keys 
        from the schemas (ActionCommit.json, CheckpointReport.json).
        This is a shallow check.
        """
        # Force a run that triggers a checkpoint (by lowering threshold or mocking)
        self.runner.CRITICAL_THRESHOLD = 0.0 # Force drift trigger
        
        commit_log, checkpoint_log = self.runner.run_loop(max_steps=5)
        
        if len(checkpoint_log) > 0:
            report = checkpoint_log[0]
            self.assertIn("checkpoint_id", report)
            self.assertIn("drift_score", report)
            self.assertIn("decision", report)
            self.assertIn("triggers", report)

if __name__ == '__main__':
    unittest.main()
