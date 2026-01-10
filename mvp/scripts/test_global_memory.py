"""
Verification script for Global LTM.
"""

import sys
import os

# Add project root to PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from mvp.runtime.L1.memory_store import MemoryStore, stub_embed

def test_global_memory():
    test_path = "mvp/data/test_global_memories.json"
    if os.path.exists(test_path):
        os.remove(test_path)
        
    store = MemoryStore(storage_path=test_path)
    
    # Add memories from different users/contexts
    store.add_memory("user_A", "The server is located in Frankfurt.", stub_embed("server location"))
    store.add_memory("system", "The architecture uses a 4-layer model.", stub_embed("architecture model"))
    store.add_memory("user_B", "I prefer dark mode for the UI.", stub_embed("ui preference"))
    
    # 1. Search with specific user
    print("Search for user_A:")
    results_A = store.search(stub_embed("server"), user_id="user_A")
    for r in results_A:
        print(f"  [{r['user_id']}] {r['text']}")
        
    # 2. Global search (no user_id)
    print("\nGlobal Search:")
    results_global = store.search(stub_embed("architecture or server"))
    for r in results_global:
        print(f"  [{r['user_id']}] {r['text']} (Sim: {r['similarity']:.4f})")

    if os.path.exists(test_path):
        os.remove(test_path)

if __name__ == "__main__":
    test_global_memory()
