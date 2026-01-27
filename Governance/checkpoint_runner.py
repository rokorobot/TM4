import json
import uuid
import datetime
import random
import hashlib
import copy
from typing import List, Dict, Any, Tuple, Optional

# --- Helper Functions ---

def compute_state_hash(state: Dict[str, Any]) -> str:
    """Computes SHA256 hash of the state dictionary."""
    return hashlib.sha256(json.dumps(state, sort_keys=True).encode()).hexdigest()

# --- Mock L2/L3 Components ---

class MockL2Agent:
    def propose_action(self, shared_state: Dict[str, Any], objective: Dict[str, Any], policy: Dict[str, Any]) -> Dict[str, Any]:
        """Mocks L2_propose_action"""
        # Randomly decide to do something
        action_types = ["tool_call", "api_write", "file_edit", "message", "analysis"]
        chosen_type = random.choice(action_types)
        
        # Determine a deterministic effect for testing purposes
        # In a real agent, this would be derived from reasoning
        key_to_update = f"key_{random.randint(1, 10)}"
        value_to_set = f"value_{random.randint(1, 100)}"
        
        proposal = {
            "agent_id": "agent-007",
            "role": "executor",
            "action": {
                "type": chosen_type,
                "description": f"Performing {chosen_type} operation",
                "inputs": {"param": "value"},
                "outputs": {},
                "external_refs": []
            },
            "proposed_effects": [
                {"path": f"/data/{key_to_update}", "op": "replace", "value": value_to_set}
            ],
            "risk": {
                "risk_level": "low",
                "flags": [],
                "requires_approval": False,
                "approval_class": "none"
            },
            "assumptions": ["system is stable"],
            "confidence": 0.95
        }
        
        # Simulate high risk occasionally
        if random.random() < 0.1:
            proposal["risk"]["risk_level"] = "high"
            proposal["risk"]["requires_approval"] = True
            proposal["risk"]["approval_class"] = "human_required"
            
        return proposal

class MockL3Regulator:
    def run_checkpoint(self, shared_state: Dict[str, Any], commits: List[Dict[str, Any]], 
                       objective: Dict[str, Any], policy: Dict[str, Any], 
                       drift: Dict[str, Any], triggers: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Mocks L3_run_checkpoint"""
        
        # Default decision
        decision_type = "CONTINUE"
        
        # If triggers fired, determine remediation
        fired_triggers = [t for t in triggers if t["fired"]]
        
        if any(t["type"] == "conflict" for t in fired_triggers):
             decision_type = "ROLLBACK"
        elif any(t["type"] == "goal_drift" for t in fired_triggers):
             decision_type = "REPLAN"
        elif len(fired_triggers) > 1:
             decision_type = "ESCALATE_HUMAN"
        elif fired_triggers:
             decision_type = "DEGRADE_AUTONOMY"

        report = {
            "schema_version": "1.0",
            "checkpoint_id": str(uuid.uuid4()),
            "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "window": {
                "since_action_id": commits[0]["action_id"] if commits else "N/A",
                "until_action_id": commits[-1]["action_id"] if commits else "N/A",
                "num_actions": len(commits)
            },
            "drift_score": drift,
            "triggers": triggers,
            "invariants": [
                {"name": "state_hash_chain_integrity", "passed": not any(t["type"] == "conflict" for t in fired_triggers), "details": "Checked pre/post hashes"}
            ],
            "decision": {
                "type": decision_type,
                "rollback_actions": 1 if decision_type == "ROLLBACK" else None,
                "autonomy_level": "restricted" if decision_type == "DEGRADE_AUTONOMY" else "normal",
                "next_steps": ["resume execution"]
            },
            "notes": f"Automated checkpoint. Triggers: {[t['type'] for t in fired_triggers]}"
        }
        return report

# --- Checkpoint Runner ---

class CheckpointRunner:
    def __init__(self):
        self.shared_state = {"status": "initialized", "data": {}}
        self.state_history = [] # List of (hash, state_copy)
        self._record_state_snapshot()
        
        self.objective = {"id": "obj-1", "version": 1, "goal": "Optimize system"}
        self.policy = {"permissions": "default"}
        self.commit_log: List[Dict[str, Any]] = []
        self.checkpoint_log: List[Dict[str, Any]] = []
        
        self.base_interval = 7
        self.last_checkpoint_index = -1
        self.K = 20
        self.CRITICAL_THRESHOLD = 0.8
        
        self.l2_agent = MockL2Agent()
        self.l3_regulator = MockL3Regulator()

    def _record_state_snapshot(self):
        """Records the current state and its hash to history."""
        current_hash = compute_state_hash(self.shared_state)
        self.state_history.append((current_hash, copy.deepcopy(self.shared_state)))

    def run_loop(self, max_steps=50):
        step = 0
        while step < max_steps:
            # print(f"\n--- Step {step + 1} ---")
            
            # 1) Select next actor / agent and propose an action
            proposal = self.l2_agent.propose_action(self.shared_state, self.objective, self.policy)
            # print(f"Proposed Action: {proposal['action']['type']} (Risk: {proposal['risk']['risk_level']})")

            # 2) Approval gate
            if proposal["risk"]["requires_approval"]:
                approved = self._obtain_approval(proposal)
                if not approved:
                    # print("Action Denied.")
                    step += 1
                    continue
                # print("Action Approved.")

            # 3) Execute action
            result = self._execute(proposal)
            
            # 4) Emit ActionCommit
            commit = self._build_action_commit(proposal, result, self.shared_state)
            self.commit_log.append(commit)
            # print(f"Commit logged: {commit['action_id']}")

            # 5) Update shared_state
            updated_state, conflict_info = self._apply_commit(self.shared_state, commit)
            
            if updated_state:
                self.shared_state = updated_state
                self._record_state_snapshot()
            else:
                # print(f"Conflict detected: {conflict_info}")
                pass

            # 6) Evaluate checkpoint triggers
            event_triggers = self._detect_event_triggers(self.commit_log, self.shared_state, conflict_info)
            
            # Calculate actions since last checkpoint
            actions_since_checkpoint = len(self.commit_log) - (self.last_checkpoint_index + 1)
            periodic_due = actions_since_checkpoint >= self.base_interval

            # 7) Compute drift score
            drift = self._compute_drift_score(self.commit_log[-self.K:], self.shared_state, conflict_info)
            # print(f"Drift Score: {drift['value']}")

            # 8) Determine whether to checkpoint now
            any_trigger_fired = any(t["fired"] for t in event_triggers)
            checkpoint_now = any_trigger_fired or periodic_due or drift["value"] >= self.CRITICAL_THRESHOLD
            
            if checkpoint_now:
                # print(">>> CHECKPOINT TRIGGERED <<<")
                # Prepare triggers list for report (include periodic)
                all_triggers = event_triggers + [{"type": "periodic", "fired": periodic_due, "details": f"Interval {self.base_interval} reached"}]
                
                recent_commits = self.commit_log[self.last_checkpoint_index + 1:]
                
                report = self.l3_regulator.run_checkpoint(
                    shared_state=self.shared_state,
                    commits=recent_commits,
                    objective=self.objective,
                    policy=self.policy,
                    drift=drift,
                    triggers=all_triggers
                )
                self.checkpoint_log.append(report)
                self.last_checkpoint_index = len(self.commit_log) - 1
                
                # print(f"Checkpoint Decision: {report['decision']['type']}")

                # 9) Enforce checkpoint decision
                self._enforce_decision(report)

                # 10) Adapt cadence
                self.base_interval = self._cadence_from_drift(drift["value"])
                # print(f"New Base Interval: {self.base_interval}")

            step += 1
            
        return self.commit_log, self.checkpoint_log

    def _obtain_approval(self, proposal):
        # Mock approval logic
        return True

    def _execute(self, proposal):
        # Mock execution
        return {"status": "success", "output": "done"}

    def _build_action_commit(self, proposal, result, state):
        """
        Builds the ActionCommit.
        Calculates pre_state_hash, applies effects to a temporary state to get post_state_hash.
        """
        pre_hash = compute_state_hash(state)
        
        # Determine effects from proposal (in a real system, this might come from result too)
        effects = proposal.get("proposed_effects", [])
        
        # Apply effects to a copy to calculate post hash
        temp_state = copy.deepcopy(state)
        for effect in effects:
            self._apply_single_effect(temp_state, effect)
            
        post_hash = compute_state_hash(temp_state)
        
        return {
            "schema_version": "1.0",
            "action_id": str(uuid.uuid4()),
            "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "agent": {
                "agent_id": proposal["agent_id"],
                "role": proposal["role"]
            },
            "action": proposal["action"],
            "state": {
                "pre_state_hash": pre_hash,
                "post_state_hash": post_hash,
                "effects": effects
            },
            "assumptions": proposal["assumptions"],
            "confidence": proposal["confidence"],
            "risk": proposal["risk"],
            "error": None
        }

    def _apply_single_effect(self, state, effect):
        """Helper to apply a single JSON-patch like effect to a dict."""
        # Simplified implementation for the mock
        path = effect["path"] # e.g. /data/key
        op = effect["op"]
        value = effect.get("value")
        
        parts = path.strip("/").split("/")
        target = state
        
        # Navigate to parent
        for part in parts[:-1]:
            if part not in target:
                target[part] = {}
            target = target[part]
            
        last_part = parts[-1]
        
        if op == "replace" or op == "add":
            target[last_part] = value
        elif op == "remove":
            if last_part in target:
                del target[last_part]

    def _apply_commit(self, state, commit) -> Tuple[Optional[Dict[str, Any]], Optional[Dict[str, Any]]]:
        """
        Applies the commit to the state transactionally.
        Returns (new_state, None) if successful.
        Returns (None, conflict_info) if failed.
        """
        current_hash = compute_state_hash(state)
        
        # 1. Verify pre-state hash
        if current_hash != commit["state"]["pre_state_hash"]:
            return None, {"type": "conflict", "details": f"Pre-state hash mismatch. Expected {commit['state']['pre_state_hash']}, got {current_hash}"}
            
        # 2. Apply effects
        new_state = copy.deepcopy(state)
        for effect in commit["state"]["effects"]:
            self._apply_single_effect(new_state, effect)
            
        # 3. Verify post-state hash
        new_hash = compute_state_hash(new_state)
        if new_hash != commit["state"]["post_state_hash"]:
             return None, {"type": "conflict", "details": f"Post-state hash mismatch. Expected {commit['state']['post_state_hash']}, got {new_hash}"}
             
        return new_state, None

    def _detect_event_triggers(self, commit_log, state, conflict_info):
        triggers = [
            {"type": "goal_drift", "fired": False, "details": ""},
            {"type": "conflict", "fired": False, "details": ""},
            {"type": "uncertainty_spike", "fired": False, "details": ""},
            {"type": "permission_risk", "fired": False, "details": ""},
            {"type": "loop_thrash", "fired": False, "details": ""}
        ]
        
        if conflict_info:
            # Find the conflict trigger and fire it
            for t in triggers:
                if t["type"] == "conflict":
                    t["fired"] = True
                    t["details"] = conflict_info["details"]
                    
        return triggers

    def _compute_drift_score(self, recent_commits, state, conflict_info):
        # Drift score based on conflict
        conflict_rate = 1.0 if conflict_info else 0.0
        
        val = 0.1 + (0.9 * conflict_rate)
            
        return {
            "value": val,
            "signals": {
                "conflict_rate": conflict_rate,
                "tool_error_rate": 0.0,
                "uncertainty": 0.1,
                "volatility": 0.2,
                "novelty": 0.1,
                "rework_rate": 0.0
            },
            "cadence_recommendation": {
                "min_actions": 5,
                "max_actions": 10
            }
        }

    def _enforce_decision(self, report):
        decision = report["decision"]["type"]
        if decision == "CONTINUE":
            pass
        elif decision == "REPLAN":
            # print("Enforcing REPLAN...")
            self.objective["version"] += 1
        elif decision == "ROLLBACK":
            # print("Enforcing ROLLBACK...")
            n = report["decision"].get("rollback_actions", 1)
            self._rollback(n)
        elif decision == "DEGRADE_AUTONOMY":
            # print("Enforcing DEGRADE_AUTONOMY...")
            self.policy["permissions"] = "restricted"
        elif decision == "SPLIT_AND_COMPARE":
             pass
        elif decision == "ESCALATE_HUMAN":
             pass

    def _rollback(self, n):
        """Rolls back the state by n steps."""
        if len(self.state_history) > n:
            # We want to go back n steps. 
            # If history is [S0, S1, S2, S3] and we are at S3.
            # Rollback 1 means go to S2.
            # New history should be [S0, S1, S2].
            target_index = len(self.state_history) - 1 - n
            target_hash, target_state = self.state_history[target_index]
            
            self.shared_state = copy.deepcopy(target_state)
            # Truncate history
            self.state_history = self.state_history[:target_index+1]
            # print(f"Rolled back {n} steps to state hash {target_hash}")
        else:
            # print("Cannot rollback, history too short.")
            pass

    def _cadence_from_drift(self, drift_value):
        if drift_value > 0.7:
            return 3
        elif drift_value > 0.4:
            return 5
        return 7

if __name__ == "__main__":
    runner = CheckpointRunner()
    runner.run_loop(max_steps=20)
