import sys
import os

sys.path.append(os.getcwd())

try:
    from mvp.runtime.L1.memory_store import ChromaMemoryStore, CHROMA_AVAILABLE
except ImportError:
    print("Failed to import memory_store modules.")
    sys.exit(1)

def verify_ltm():
    print(f"CHROMA_AVAILABLE: {CHROMA_AVAILABLE}")
    
    if not CHROMA_AVAILABLE:
        print("FAIL: ChromaDB not detected.")
        return

    try:
        store = ChromaMemoryStore()
        print("ChromaMemoryStore initialized.")
        
        # Test Add
        doc_id = store.add("The sky is blue.", {"source": "test"})
        print(f"Added document with ID: {doc_id}")
        
        # Test Query
        results = store.query("What color is the sky?")
        print(f"Query Results: {results}")
        
        if len(results) > 0 and "blue" in results[0]['text']:
            print("SUCCESS: LTM is working.")
        else:
            print("FAIL: Query did not return expected result.")
            
    except Exception as e:
        print(f"FAIL: Exception during LTM operations: {e}")

if __name__ == "__main__":
    verify_ltm()
