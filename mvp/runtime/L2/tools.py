"""
L2 Tool Executor: Manages execution of L1 tools (Memory, Knowledge).
"""

from typing import Dict, Any
from mvp.runtime.L1.memory_store import ChromaMemoryStore, NullMemoryStore, CHROMA_AVAILABLE
try:
    from mvp.runtime.L1.knowledge_base import KnowledgeBase
except ImportError:
    KnowledgeBase = None

class ToolExecutor:
    def __init__(self):
        if CHROMA_AVAILABLE:
            self.memory_store = ChromaMemoryStore()
            self.knowledge_base = KnowledgeBase()
        else:
            self.memory_store = NullMemoryStore()
            self.knowledge_base = None

    def execute(self, tool_name: str, args: Dict[str, Any]) -> str:
        """
        Executes a tool and returns the result as a string.
        """
        if tool_name == "search_memory":
            query = args.get("query", "")
            results = self.memory_store.query(query, n_results=5)
            
            if not results:
                return "No relevant memories found."
            
            return "\n".join([f"- {r['text']} (Distance: {r['distance']:.4f})" for r in results])
            
        elif tool_name == "retrieve_knowledge":
            if not self.knowledge_base:
                return "Error: Knowledge Base is disabled (ChromaDB missing)."
            
            query = args.get("query", "")
            results = self.knowledge_base.retrieve(query, top_k=3)
            
            if not results:
                return "No relevant knowledge found."
                
            return "\n".join([f"- {r['content']} (Source: {r['metadata'].get('source', 'Unknown')})" for r in results])
            
        else:
            return f"Error: Unknown tool '{tool_name}'"
