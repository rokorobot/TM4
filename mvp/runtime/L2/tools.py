from typing import Dict, Any
from mvp.runtime.L1.memory_store import ChromaMemoryStore, NullMemoryStore, CHROMA_AVAILABLE
from mvp.runtime.L1.tool_sandbox import ToolSandbox
import os

try:
    from mvp.runtime.L1.knowledge_base import KnowledgeBase
except ImportError:
    KnowledgeBase = None

class ToolExecutor:
    def __init__(self):
        self.sandbox = ToolSandbox()
        self.workspace_dir = "mvp/data/workspace"
        os.makedirs(self.workspace_dir, exist_ok=True)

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
        if tool_name == "run_python":
            code = args.get("code", "")
            result = self.sandbox.run_code(code)
            if result["success"]:
                return f"Output:\n{result['output']}\nResult: {result['result']}"
            else:
                return f"Execution Failed: {result['error']}"

        elif tool_name == "write_file":
            filename = args.get("filename")
            content = args.get("content")
            if not filename or not content:
                return "Error: Missing filename or content."
            
            # Security: Prevent path traversal
            if ".." in filename or filename.startswith("/"):
                 return "Error: Invalid filename. Use relative paths only."
            
            path = os.path.join(self.workspace_dir, filename)
            try:
                with open(path, "w") as f:
                    f.write(content)
                return f"File written to {path}"
            except Exception as e:
                return f"Error writing file: {e}"

        elif tool_name == "read_file":
            filename = args.get("filename")
            if ".." in filename or filename.startswith("/"):
                 return "Error: Invalid filename."
            
            path = os.path.join(self.workspace_dir, filename)
            if not os.path.exists(path):
                return "Error: File not found."
                
            try:
                with open(path, "r") as f:
                    return f.read()
            except Exception as e:
                return f"Error reading file: {e}"
        
        elif tool_name == "list_files":
            try:
                files = os.listdir(self.workspace_dir)
                return "\n".join(files) if files else "Directory is empty."
            except Exception as e:
                 return f"Error listing files: {e}"

        elif tool_name == "search_memory":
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

        elif tool_name == "ingest_knowledge":
            if not self.knowledge_base:
                return "Error: Knowledge Base is disabled."
                
            filename = args.get("filename")
            if not filename:
                return "Error: Missing filename."
                
            # Resolve path relative to workspace
            path = os.path.join(self.workspace_dir, filename)
            if not os.path.exists(path):
                return f"Error: File not found in workspace: {filename}"
                
            return self.knowledge_base.ingest_file(path)
            
        else:
            return f"Error: Unknown tool '{tool_name}'"
