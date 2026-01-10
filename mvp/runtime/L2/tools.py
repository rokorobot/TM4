"""
L2 Tool Executor: Manages execution of L1 tools (Memory, Knowledge).
"""

from typing import Dict, Any
from mvp.runtime.L1.memory_store import ChromaMemoryStore, NullMemoryStore, CHROMA_AVAILABLE
# from mvp.runtime.L1.knowledge_base import KnowledgeBase # Logic not ready

class ToolExecutor:
    def __init__(self):
        if CHROMA_AVAILABLE:
            self.memory_store = ChromaMemoryStore()
        else:
            self.memory_store = NullMemoryStore()
        # self.knowledge_base = KnowledgeBase()

    def execute(self, tool_name: str, args: Dict[str, Any]) -> str:
        """
        Executes a tool and returns the result as a string.
        """
        if tool_name == "search_memory":
            query = args.get("query", "")
            # New API: query(text, n_results)
            results = self.memory_store.query(query, n_results=5)
            
            if not results:
                return "No relevant memories found."
            
            # Format results
            return "\n".join([f"- {r['text']} (Distance: {r['distance']:.4f})" for r in results])
            
        elif tool_name == "retrieve_knowledge":
            return "Error: Knowledge Base not implemented yet."
            
        else:
            return f"Error: Unknown tool '{tool_name}'"
