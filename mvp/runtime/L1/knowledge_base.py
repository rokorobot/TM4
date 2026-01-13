"""
L1 Knowledge Base Component: Ported from TM 2.0 Legacy Wisdom.
Implements a simple file-backed RAG engine for knowledge-grounded reasoning.
"""

import os
import uuid
import logging
from typing import List, Dict, Any, Optional

# Re-use existence check from memory_store logic
try:
    import chromadb
    CHROMA_AVAILABLE = True
except ImportError:
    CHROMA_AVAILABLE = False
    logging.warning("ChromaDB not installed. Knowledge Base will be disabled.")

class KnowledgeBase:
    def __init__(self, persistence_path: str = "mvp/data/knowledge"):
        if not CHROMA_AVAILABLE:
            raise ImportError("ChromaDB is required for KnowledgeBase.")
            
        os.makedirs(persistence_path, exist_ok=True)
        
        self.client = chromadb.PersistentClient(path=persistence_path)
        # Separate collection for Document Knowledge
        self.collection = self.client.get_or_create_collection(name="tm_procedural_knowledge")
        print(f"[Knowledge] Initialized ChromaDB at {persistence_path}")
        
        # Initialize Document Loader
        from mvp.runtime.L1.document_loader import DocumentLoader
        self.loader = DocumentLoader()

    def ingest_file(self, file_path: str, metadata: Optional[Dict[str, Any]] = None):
        """
        Ingests a file (PDF, DOCX, HTML, TXT) into the knowledge base.
        """
        try:
            text = self.loader.load_file(file_path)
            source = os.path.basename(file_path)
            self.ingest_text(text, source=source, metadata=metadata)
            return f"Successfully ingested {source} ({len(text)} chars)"
        except Exception as e:
            return f"Failed to ingest {file_path}: {str(e)}"

    def ingest_text(self, text: str, source: str, metadata: Optional[Dict[str, Any]] = None):
        """
        Chunks text and stores with embeddings.
        """
        chunk_size = 800
        # Simple non-overlapping chunking
        chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
        
        for i, chunk in enumerate(chunks):
            doc_id = str(uuid.uuid4())
            meta = metadata.copy() if metadata else {}
            meta.update({
                "source": source,
                "chunk_index": i
            })
            
            self.collection.add(
                documents=[chunk],
                metadatas=[meta],
                ids=[doc_id]
            )

    def retrieve(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Retrieves relevant chunks using semantic search.
        """
        results = self.collection.query(
            query_texts=[query],
            n_results=top_k
        )
        
        formatted_results = []
        if results['documents']:
            for i in range(len(results['documents'][0])):
                formatted_results.append({
                    "content": results['documents'][0][i],
                    "metadata": results['metadatas'][0][i] if results['metadatas'] else {},
                    "distance": results['distances'][0][i] if results['distances'] else 0.0
                })
        
        return formatted_results
