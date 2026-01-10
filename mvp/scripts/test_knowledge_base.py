"""
Verification script for L1 KnowledgeBase component.
"""

import sys
import os

# Add mvp directory to PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from runtime.L1.knowledge_base import KnowledgeBase

def test_knowledge_base():
    test_path = "mvp/data/test_knowledge.json"
    if os.path.exists(test_path):
        os.remove(test_path)
        
    kb = KnowledgeBase(storage_path=test_path)
    
    # Ingest some "Legacy Wisdom"
    kb.ingest_text(
        "Thinking Machine 2.0 used Game Theory to optimize adaptability. "
        "It implemented a Nash Equilibrium via Fictitious Play.",
        source="TM2_Roadmap.md"
    )
    kb.ingest_text(
        "The L4 Governance layer in TM 3.0 provides a hard veto authority. "
        "It enforces constitutional principles independently of the LLM.",
        source="TM3_Architecture.md"
    )
    
    # Retrieve
    query = "How does TM 3.0 handle governance?"
    results = kb.retrieve(query, top_k=1)
    
    print(f"Query: {query}")
    for i, res in enumerate(results):
        print(f"  Result {i+1} (from {res['source']}): {res['content']} (Sim: {res['similarity']:.4f})")

    # Cleanup
    if os.path.exists(test_path):
        os.remove(test_path)

if __name__ == "__main__":
    test_knowledge_base()
