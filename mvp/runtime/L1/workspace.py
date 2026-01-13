import uuid
from typing import Dict, List, Optional, Any

class Workspace:
    """
    L1 Primitive: A temporary, searchable scratchpad for RLM operations.
    Stateless per run, but passed explicitly between recursive calls.
    """
    def __init__(self, workspace_id: Optional[str] = None):
        self.id = workspace_id or str(uuid.uuid4())
        self.blobs: Dict[str, str] = {}
        
    def put(self, name: str, content: str) -> None:
        """Stores a text blob."""
        self.blobs[name] = content
        
    def get(self, name: str) -> Optional[str]:
        """Retrieves a text blob."""
        return self.blobs.get(name)
        
    def list_items(self) -> List[str]:
        """Lists stored blob names."""
        return list(self.blobs.keys())
        
    def search(self, query: str) -> List[Dict[str, Any]]:
        """
        Naive substring search for MVP. 
        In production, this would use vector search.
        """
        results = []
        for name, content in self.blobs.items():
            if query.lower() in content.lower():
                # Find span
                idx = content.lower().find(query.lower())
                snippet = content[max(0, idx-20):min(len(content), idx+len(query)+20)]
                results.append({
                    "name": name,
                    "span_id": f"{name}:{idx}",
                    "snippet": f"...{snippet}..."
                })
        return results

    def slice(self, span_id: str) -> str:
        """Retrieves a specific slice of content."""
        try:
            name, idx_str = span_id.split(":")
            idx = int(idx_str)
            content = self.blobs.get(name, "")
            # Return a generous window around the index
            return content[max(0, idx-100):min(len(content), idx+100)]
        except Exception:
            return ""
