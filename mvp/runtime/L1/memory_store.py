import os
import uuid
import logging
from typing import List, Dict, Any, Optional

# Optional dependency: ChromaDB
try:
    import chromadb
    from chromadb.config import Settings
    CHROMA_AVAILABLE = True
except ImportError:
    CHROMA_AVAILABLE = False
    logging.warning("ChromaDB not installed. Long-Term Memory will be disabled.")

class MemoryStore:
    """Interface for Long-Term Memory storage (Vector DB)."""
    def add(self, text: str, metadata: Dict[str, Any] = None) -> str:
        raise NotImplementedError
    
    def query(self, text: str, n_results: int = 3) -> List[Dict[str, Any]]:
        raise NotImplementedError

class ChromaMemoryStore(MemoryStore):
    def __init__(self, persistence_path: str = "mvp/data/memory"):
        if not CHROMA_AVAILABLE:
            raise ImportError("ChromaDB is required for ChromaMemoryStore.")
        
        # Ensure directory exists
        os.makedirs(persistence_path, exist_ok=True)
        
        self.client = chromadb.PersistentClient(path=persistence_path)
        
        # Create or Get collection
        self.collection = self.client.get_or_create_collection(name="tm_episodic_memory")
        print(f"[Memory] Initialized ChromaDB at {persistence_path}")
        
    def add(self, text: str, metadata: Dict[str, Any] = None) -> str:
        doc_id = str(uuid.uuid4())
        if metadata is None:
            metadata = {}
            
        # Add timestamp
        # metadata["timestamp"] = datetime.now().isoformat()
            
        self.collection.add(
            documents=[text],
            metadatas=[metadata],
            ids=[doc_id]
        )
        return doc_id
        
    def query(self, text: str, n_results: int = 3) -> List[Dict[str, Any]]:
        results = self.collection.query(
            query_texts=[text],
            n_results=n_results
        )
        
        # Flatten results
        # Chroma returns list of lists (batch mode)
        formatted_results = []
        if results['documents']:
            for i in range(len(results['documents'][0])):
                formatted_results.append({
                    "text": results['documents'][0][i],
                    "metadata": results['metadatas'][0][i] if results['metadatas'] else {},
                    "distance": results['distances'][0][i] if results['distances'] else 0.0
                })
        
        return formatted_results

class NullMemoryStore(MemoryStore):
    """Fallback when ChromaDB is missing."""
    def add(self, text: str, metadata: Dict[str, Any] = None) -> str:
        return "noop_id"
        
    def query(self, text: str, n_results: int = 3) -> List[Dict[str, Any]]:
        return []
