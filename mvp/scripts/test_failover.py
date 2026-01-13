import sys
import os

sys.path.append(os.getcwd())

from mvp.runtime.runner import run
from mvp.runtime.types import RunSpec, Message

def test_failover():
    print("=== Testing XP-040: Dynamic Failover (Reflexes) ===")
    
    # Scene: Primary adapter is broken (e.g., API down), Fallback is Mock.
    spec = RunSpec(
        messages=[Message(role="user", content="Hello")],
        model="test-model",
        adapter="broken_non_existent_adapter", # Will raise ValueError
        fallback_adapter="mock"
    )
    
    print(f"[-] Starting Run with Adapter: {spec.adapter} (Fallback: {spec.fallback_adapter})")
    try:
        result = run(spec)
        print(f"[-] Final Status: {result.status}")
        print(f"[-] Final Adapter: {result.meta.get('adapter')}")
        
        if result.status == "ok" and result.meta.get('adapter') == "mock":
            print("[PASS] Successfully failed over to Mock Adapter.")
        else:
            print(f"[FAIL] Unexpected result state: {result}")
            
    except Exception as e:
        print(f"[FAIL] Exception escaped runner: {e}")

if __name__ == "__main__":
    test_failover()
