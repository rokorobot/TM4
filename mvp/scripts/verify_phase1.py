import sys
import os
sys.path.append(os.getcwd())

from mvp.runtime.L1.genome_loader import GenomeLoader
from mvp.runtime.L1.memory_store import ChromaMemoryStore, NullMemoryStore, CHROMA_AVAILABLE

def verify_genome():
    print("=== Verifying Genome ===")
    try:
        loader = GenomeLoader("mvp/data/genome")
        coder_prompt = loader.get_prompt("l2_python_coder", task_description="TEST")
        print(f"[PASS] Genome Loaded. Code Prompt length: {len(coder_prompt)}")
        
        # Test error handling
        try:
            loader.get_prompt("non_existent_key")
            print("[FAIL] Did not raise KeyError for missing key")
        except KeyError:
            print("[PASS] Raised KeyError correctly")
            
    except Exception as e:
        print(f"[FAIL] Genome Error: {e}")

def verify_memory():
    print("\n=== Verifying Memory ===")
    if CHROMA_AVAILABLE:
        print("[INFO] ChromaDB is installed. Testing persistence.")
        try:
            mem = ChromaMemoryStore("mvp/data/memory_test")
            doc_id = mem.add("Thinking Machine 4.0 is alive", {"type": "test"})
            print(f"[PASS] Added Memory ID: {doc_id}")
            
            results = mem.query("Thinking Machine", n_results=1)
            if results and results[0]['text'] == "Thinking Machine 4.0 is alive":
                print(f"[PASS] Retrieved Memory: {results[0]['text']}")
            else:
                print(f"[FAIL] Retrieval mismatch: {results}")
                
        except Exception as e:
            print(f"[FAIL] Memory Error: {e}")
    else:
        print("[INFO] ChromaDB NOT installed. Testing Null Fallback.")
        mem = NullMemoryStore()
        res = mem.add("test")
        print(f"[PASS] NullStore Add: {res}")

if __name__ == "__main__":
    verify_genome()
    verify_memory()
