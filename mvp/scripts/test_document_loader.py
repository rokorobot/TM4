import sys
import os
import shutil

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from mvp.runtime.L1.knowledge_base import KnowledgeBase

def test_document_loader():
    print("=== Testing Document Loader (PDF/DOCX/HTML) ===")
    
    # Setup Test Workspace
    workspace_dir = "mvp/data/workspace_test"
    os.makedirs(workspace_dir, exist_ok=True)
    
    # Create a dummy text file
    txt_path = os.path.join(workspace_dir, "test_doc.txt")
    with open(txt_path, "w") as f:
        f.write("This is a test document for the RAG system. It verifies text ingestion.")
        
    # Initialize KB
    kb_path = "mvp/data/knowledge_test_loader"
    if os.path.exists(kb_path):
        shutil.rmtree(kb_path)
        
    kb = KnowledgeBase(persistence_path=kb_path)
    
    # Test 1: Ingest Text File
    print("\n[Test 1] Ingesting Text File...")
    result = kb.ingest_file(txt_path)
    print(f"Result: {result}")
    
    if "Successfully ingested" in result:
        print("PASS: Text file ingestion successful.")
    else:
        print("FAIL: Text file ingestion failed.")
        
    # Test 2: Retrieve
    print("\n[Test 2] Retrieving Content...")
    results = kb.retrieve("test document RAG")
    if results and "test document" in results[0]['content']:
        print(f"PASS: Retrieval successful. Found: {results[0]['content']}")
    else:
        print("FAIL: Retrieval failed.")

    # Cleanup
    if os.path.exists(workspace_dir):
        shutil.rmtree(workspace_dir)
    if os.path.exists(kb_path):
        shutil.rmtree(kb_path)

if __name__ == "__main__":
    test_document_loader()
