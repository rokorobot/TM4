import sys
import os
import shutil
import time
import gc

# Ensure import visibility
sys.path.append(os.getcwd())

from mvp.runtime.L1.memory_store import ChromaMemoryStore, CHROMA_AVAILABLE

def test_semantic_search():
    print("\n=== Testing Semantic Search (ChromaDB) ===")
    
    if not CHROMA_AVAILABLE:
        print("[SKIP] ChromaDB not available.")
        return

    # Use a fresh test directory
    test_db_path = "mvp/data/memory_test_robust"
    if os.path.exists(test_db_path):
        shutil.rmtree(test_db_path)
    
    try:
        store = ChromaMemoryStore(persistence_path=test_db_path)
        
        # 1. Add Diverse Memories
        memories = [
            "The quick brown fox jumps over the lazy dog.",
            "Python is a great programming language for AI.",
            "To define a function in Python, use the def keyword.",
            "Dogs are loyal companions.",
            "Water boils at 100 degrees Celsius."
        ]
        
        print(f"[-] Adding {len(memories)} memories...")
        for m in memories:
            store.add(m, {"source": "test_script"})
            
        # 2. Query: Coding
        query1 = "how to write code"
        print(f"\n[-] Query: '{query1}'")
        results1 = store.query(query1, n_results=2)
        for r in results1:
            print(f"   > Found: {r['text']} (Dist: {r['distance']:.4f})")
            
        # Assert relevance (Naive check: Expect Python related text)
        if any("Python" in r['text'] for r in results1):
            print("[PASS] Retrieved coding memory.")
        else:
            print("[FAIL] Did not retrieve coding memory.")

        # 3. Query: Animals
        query2 = "tell me about animals"
        print(f"\n[-] Query: '{query2}'")
        results2 = store.query(query2, n_results=2)
        for r in results2:
            print(f"   > Found: {r['text']} (Dist: {r['distance']:.4f})")
            
        if any("fox" in r['text'] or "Dogs" in r['text'] for r in results2):
            print("[PASS] Retrieved animal memory.")
        else:
            print("[FAIL] Did not retrieve animal memory.")
            
        # 4. Persistence Check
        print("\n[-] Verifying Persistence (Reloading DB)...")
        del store
        store_new = ChromaMemoryStore(persistence_path=test_db_path)
        results3 = store_new.query("Water", n_results=1)
        if "Water boils" in results3[0]['text']:
             print(f"[PASS] Persistence verified. Found: {results3[0]['text']}")
        else:
             print(f"[FAIL] Persistence failed. Found: {results3}")

    except Exception as e:
        print(f"[FAIL] Exception during test: {e}")
        raise e
    finally:
        # Robust Cleanup for Windows File Locking
        try:
            if 'store' in locals(): del store
            if 'store_new' in locals(): del store_new
        except:
            pass
            
        # Double GC to catch circular refs in Chroma 0.4+
        gc.collect()
        gc.collect()
        
        if os.path.exists(test_db_path):
            print("[-] Cleaning up test DB...")
            for i in range(5):
                try:
                    shutil.rmtree(test_db_path)
                    print("[-] Test DB cleaned up.")
                    break
                except PermissionError:
                    print(f"    [Wait] File locked, retrying cleanup ({i+1}/5)...")
                    time.sleep(2.0)
                except Exception as e:
                    print(f"[WARN] Cleanup failed: {e}")
                    break

if __name__ == "__main__":
    test_semantic_search()
