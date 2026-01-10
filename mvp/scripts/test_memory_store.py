"""
Verification script for L1 MemoryStore component.
"""

import sys
import os

# Add mvp directory to PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from runtime.L1.memory_store import MemoryStore, stub_embed

def test_memory_store():
    # Use a temporary test file
    test_path = "mvp/data/test_memories.json"
    if os.path.exists(test_path):
        os.remove(test_path)
        
    store = MemoryStore(storage_path=test_path)
    
    user_id = "user_123"
    
    # Add some memories
    memories = [
        "I love eating pizza on Fridays.",
        "My favorite color is blue.",
        "I am a software engineer living in Prague.",
        "I have a cat named Luna."
    ]
    
    for text in memories:
        emb = stub_embed(text)
        store.add_memory(user_id, text, emb)
        
    # Search for something related to pizza
    query = "What do I like to eat?"
    query_emb = stub_embed(query)
    results = store.search(user_id, query_emb, top_k=2)
    
    print(f"Query: {query}")
    for i, res in enumerate(results):
        print(f"  Result {i+1}: {res['text']} (Similarity: {res['similarity']:.4f})")
        
    # Search for something related to profession
    query2 = "What is my job?"
    query_emb2 = stub_embed(query2)
    results2 = store.search(user_id, query_emb2, top_k=1)
    
    print(f"\nQuery: {query2}")
    for i, res in enumerate(results2):
        print(f"  Result {i+1}: {res['text']} (Similarity: {res['similarity']:.4f})")

    # Cleanup
    if os.path.exists(test_path):
        os.remove(test_path)

if __name__ == "__main__":
    test_memory_store()
