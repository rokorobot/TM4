import unittest
import sys
import os
import json
import copy

# Add parent directory to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from checkpoint_runner import CheckpointRunner, compute_state_hash

class TestInvariantHashChain(unittest.TestCase):
    def setUp(self):
        self.runner = CheckpointRunner()

    def test_state_hash_chain_integrity(self):
        """
        Invariant Test #1: State Hash Chain Integrity
        
        Steps:
        1. Run a few valid steps to establish history.
        2. Inject a malformed commit (pre_state_hash mismatch).
        3. Assert conflict detected.
        4. Assert checkpoint triggers ROLLBACK.
        5. Assert state is restored.
        """
        print("\n--- Starting Invariant Test #1: State Hash Chain Integrity ---")
        
        # 1. Establish valid history
        initial_hash = compute_state_hash(self.runner.shared_state)
        print(f"Initial Hash: {initial_hash}")
        
        # Run one valid step manually
        proposal = self.runner.l2_agent.propose_action(self.runner.shared_state, self.runner.objective, self.runner.policy)
        commit = self.runner._build_action_commit(proposal, {}, self.runner.shared_state)
        self.runner.commit_log.append(commit)
        updated_state, _ = self.runner._apply_commit(self.runner.shared_state, commit)
        self.assertIsNotNone(updated_state, "Valid commit should apply successfully")
        self.runner.shared_state = updated_state
        self.runner._record_state_snapshot()
        
        valid_hash_1 = compute_state_hash(self.runner.shared_state)
        print(f"Hash after step 1: {valid_hash_1}")
        
        # 2. Inject malformed commit
        print("Injecting malformed commit...")
        proposal_bad = self.runner.l2_agent.propose_action(self.runner.shared_state, self.runner.objective, self.runner.policy)
        commit_bad = self.runner._build_action_commit(proposal_bad, {}, self.runner.shared_state)
        
        # Corrupt the pre_state_hash
        commit_bad["state"]["pre_state_hash"] = "CORRUPTED_HASH_VALUE"
        
        self.runner.commit_log.append(commit_bad)
        
        # Attempt to apply
        updated_state_bad, conflict_info = self.runner._apply_commit(self.runner.shared_state, commit_bad)
        
        # 3. Assert conflict detected
        self.assertIsNone(updated_state_bad, "Malformed commit should NOT apply")
        self.assertIsNotNone(conflict_info, "Conflict info should be returned")
        self.assertEqual(conflict_info["type"], "conflict")
        print(f"Conflict detected: {conflict_info['details']}")
        
        # 4. Trigger Checkpoint
        event_triggers = self.runner._detect_event_triggers(self.runner.commit_log, self.runner.shared_state, conflict_info)
        drift = self.runner._compute_drift_score(self.runner.commit_log, self.runner.shared_state, conflict_info)
        
        # Verify conflict trigger fired
        conflict_trigger = next((t for t in event_triggers if t["type"] == "conflict"), None)
        self.assertTrue(conflict_trigger["fired"], "Conflict trigger should fire")
        
        # Run L3 Checkpoint
        report = self.runner.l3_regulator.run_checkpoint(
            shared_state=self.runner.shared_state,
            commits=self.runner.commit_log,
            objective=self.runner.objective,
            policy=self.runner.policy,
            drift=drift,
            triggers=event_triggers
        )
        
        print(f"Checkpoint Decision: {report['decision']['type']}")
        self.assertEqual(report['decision']['type'], "ROLLBACK", "Decision should be ROLLBACK")
        
        # 5. Enforce Decision (Restoration)
        # Current state is still the state after step 1 (because apply failed)
        # But let's assume we want to ensure we are at a known good state.
        # If we rollback 1 step, we go back to Initial State?
        # Wait, we are at state after step 1. The bad commit failed to apply, so state didn't change.
        # But the system might be in a "halted" state or "drifted" state if we consider the bad commit as part of the log.
        # The rollback logic in the runner:
        # target_index = len(history) - 1 - n
        # history has [Initial, Step1]. len=2.
        # If n=1. target_index = 2 - 1 - 1 = 0.
        # We go back to Initial.
        
        # Let's verify current state hash matches Step 1
        self.assertEqual(compute_state_hash(self.runner.shared_state), valid_hash_1)
        
        self.runner._enforce_decision(report)
        
        # After rollback 1, we should be at Initial Hash
        restored_hash = compute_state_hash(self.runner.shared_state)
        print(f"Hash after rollback: {restored_hash}")
        self.assertEqual(restored_hash, initial_hash, "State should be rolled back to initial state")
        
        print("Invariant Test Passed!")

if __name__ == '__main__':
    unittest.main()
