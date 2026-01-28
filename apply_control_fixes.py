#!/usr/bin/env python3
"""
Apply control plane ownership fixes to dashboard.py and checkpoint_runner.py
"""

import re

# Fix 1: Dashboard - add immediate status.json publishing
dashboard_file = "server/dashboard.py"

with open(dashboard_file, "r") as f:
    dashboard_content = f.read()

# Find the location after os.replace(temp_file, CONTROL_FILE)
dashboard_fixed = dashboard_content.replace(
    """        os.replace(temp_file, CONTROL_FILE)
        
        # Audit Log (non-fatal)""",
    """        os.replace(temp_file, CONTROL_FILE)
        
        # Immediately publish control state to status.json (operator observability)
        try:
            # Load existing status
            if os.path.exists(STATUS_FILE):
                with open(STATUS_FILE, "r") as f:
                    status = json.load(f)
            else:
                status = {}
            
            # Update ONLY control fields (runner owns the rest)
            status["control_state"] = "PAUSED" if intent == "PAUSE" else ("HALTED" if intent == "HALT" else "RUNNING")
            status["last_intent"] = intent
            status["last_intent_nonce"] = nonce
            status["last_intent_applied_at_utc"] = now_iso
            
            # Atomic write
            temp_status = STATUS_FILE + ".tmp"
            with open(temp_status, "w") as f:
                json.dump(status, f, indent=2)
                f.flush()
                os.fsync(f.fileno())
            os.replace(temp_status, STATUS_FILE)
        except Exception as e:
            print(f"[Control] Warning: Failed to update status.json: {e}")
        
        # Audit Log (non-fatal)"""
)

with open(dashboard_file, "w") as f:
    f.write(dashboard_fixed)

print("✅ Fixed dashboard.py")

# Fix 2 & 3: Runner - load control fields and check PAUSE at top
runner_file = "Governance/checkpoint_runner.py"

with open(runner_file, "r") as f:
    runner_content = f.read()

# Fix 2a: Replace the status dict creation in _write_status to load control fields
runner_fixed = re.sub(
    r'    status = \{\s*"status_version": 1,\s*"ts_utc": now_iso,\s*"cycle_id": step,\s*"operator_intent": self\.last_intent, # Deprecated but kept for compat\s*"control_state": self\.control_state,\s*"last_intent": self\.last_intent,\s*"last_intent_nonce": self\.last_intent_nonce,\s*"last_intent_applied_at_utc": self\.last_intent_applied_at_utc,',
    '''    # Load existing status to preserve control fields
    existing_status = {}
    if os.path.exists(self.status_file):
        try:
            with open(self.status_file, "r") as f:
                existing_status = json.load(f)
        except Exception:
            pass

    status = {
        "status_version": 1,
        "ts_utc": now_iso,
        "cycle_id": step,
        "operator_intent": existing_status.get("last_intent"),  # Deprecated but kept for compat
        "control_state": existing_status.get("control_state", "RUNNING"),  # Control endpoint owns this
        "last_intent": existing_status.get("last_intent"),  # Control endpoint owns this
        "last_intent_nonce": existing_status.get("last_intent_nonce"),  # Control endpoint owns this
        "last_intent_applied_at_utc": existing_status.get("last_intent_applied_at_utc"),  # Control endpoint owns this,''',
    runner_fixed,
    flags=re.DOTALL
)

# Fix 3: Replace run_loop to check PAUSE at the very top
runner_fixed = re.sub(
    r'    def run_loop\(self, max_steps=50\):\s*step = 0\s*while step < max_steps:\s*# 0\) Check Operator Control.*?if self\.control_state == "PAUSED":',
    '''    def run_loop(self, max_steps=50):
        step = 0
        while step < max_steps:
            # 0) HARD GATE: Check control state BEFORE any work
            # Load current status to get control state (control endpoint owns this)
            if os.path.exists(self.status_file):
                try:
                    with open(self.status_file, "r") as f:
                        current_status = json.load(f)
                        control_state = current_status.get("control_state", "RUNNING")
                except Exception:
                    control_state = "RUNNING"
            else:
                control_state = "RUNNING"
            
            # If not RUNNING, do absolutely nothing
            if control_state == "PAUSED":''',
    runner_fixed,
    flags=re.DOTALL
)

# Also update the PAUSED and HALTED handling
runner_fixed = re.sub(
    r'            if control_state == "PAUSED":\s*if step % 10 == 0: # Log occasionally\s*print\(f"System PAUSED by operator\. Cycle \{step\}"\)\s*self\._write_status\(step\)\s*time\.sleep\(1\) # Safe idle\s*continue\s*elif self\.control_state == "HALTED":',
    '''            if control_state == "PAUSED":
                if step % 10 == 0:  # Log occasionally
                    print(f"System PAUSED by operator. Cycle {step}")
                time.sleep(1)  # Safe idle
                continue
            elif control_state == "HALTED":''',
    runner_fixed
)

with open(runner_file, "w") as f:
    f.write(runner_fixed)

print("✅ Fixed checkpoint_runner.py")
print("\nAll fixes applied successfully!")
