import sys
import os
import shutil
import time
import logging

try:
    import chromadb
except ImportError:
    print("ChromaDB not installed, skipping test.")
    sys.exit(0)

sys.path.append(os.getcwd())

from mvp.runtime.L1.knowledge_base import KnowledgeBase

def test_rag():
    print("=== Testing Real Knowledge RAG (XP-031) ===")
    
    # Use a test path to avoid polluting main knowledge
    test_path = os.path.join("mvp", "data", "knowledge_test")
    
    # 1. Cleanup previous run
    if os.path.exists(test_path):
        try:
            shutil.rmtree(test_path)
        except Exception as e:
            print(f"Warning: Cleanup failed ({e}), continuing...")

    # 2. Initialize
    kb = KnowledgeBase(persistence_path=test_path)
    
    # 3. Ingest Data
    print("[-] Ingesting 'The Protocol of the void'...")
    text_content = """
    The Protocol of the Void states that when the machine encounters an unknown error, 
    it must pause for exactly 3 seconds and output the string 'VOID_ACK'.
    This protocol was established in 2024 to prevent cascade failures.
    """
    kb.ingest_text(text_content, source="void_manual_v1.txt")
    
    # 4. Search
    print("[-] Querying: 'What do I do on unknown error?'")
    results = kb.retrieve("What do I do on unknown error?", top_k=1)
    
    if not results:
        print("[FAIL] No results found.")
        return

    # 5. Validate
    top_result = results[0]['content']
    print(f"[-] Top Result: {top_result.strip()}")
    
    if "VOID_ACK" in top_result:
        print("[PASS] Successfully retrieved semantic knowledge.")
    else:
        print("[FAIL] Retrieved text did not contain expected answer.")

if __name__ == "__main__":
    logging.basicConfig(level=logging.ERROR) # Suppress Chroma logs
    test_rag()
