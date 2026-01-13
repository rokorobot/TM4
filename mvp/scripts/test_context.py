import sys
import os
import random
import string

sys.path.append(os.getcwd())

from mvp.runtime.L1.context_optimizer import ContextOptimizer
from mvp.runtime.types import Message

def generate_noise(length: int) -> str:
    return ''.join(random.choices(string.ascii_letters, k=length))

def test_context_pruning():
    print("=== Testing Context Optimization (XP-032) ===")
    
    # Setup
    sys_msg = Message(role="system", content="I am System.") # 11 chars
    long_msg_1 = Message(role="user", content=generate_noise(20000)) # 20k
    long_msg_2 = Message(role="assistant", content=generate_noise(20000)) # 20k
    new_msg = Message(role="user", content="Latest Input") # 12 chars
    
    FULL_HISTORY = [sys_msg, long_msg_1, long_msg_2, new_msg]
    # Total ~40k chars. Default limit 32k.
    
    # Act
    pruned = ContextOptimizer.prune_messages(FULL_HISTORY, max_chars=32000)
    
    # Assert
    print(f"[-] Original Messages: {len(FULL_HISTORY)}")
    print(f"[-] Pruned Messages: {len(pruned)}")
    
    total_len = sum(len(m.content) for m in pruned)
    print(f"[-] Pruned Size: {total_len} chars")
    
    # Validate Strategy
    if pruned[0] == sys_msg:
        print("[PASS] System Prompt preserved.")
    else:
        print("[FAIL] System Prompt lost!")
        
    if pruned[-1] == new_msg:
        print("[PASS] Latest Message preserved.")
    else:
        print("[FAIL] Latest Message lost!")
        
    if total_len <= 32000:
        print(f"[PASS] Size within limit ({total_len} <= 32000).")
    else:
        print(f"[FAIL] Size exceeds limit ({total_len}).")

    if long_msg_1 not in pruned:
        print("[PASS] Oldest bulk message removed.")
    else:
        print("[FAIL] Pruning ineffective.")

if __name__ == "__main__":
    test_context_pruning()
