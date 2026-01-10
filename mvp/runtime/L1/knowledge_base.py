"""
L1 Knowledge Base Component: Ported from TM 2.0 Legacy Wisdom.
Implements a simple file-backed RAG engine for knowledge-grounded reasoning.
"""

import json
import os
import math
from typing import List, Dict, Any, Optional
from .memory_store import stub_embed # Reuse the same stub embedding

class KnowledgeBase:
    def __init__(self, storage_path: str = "mvp/data/knowledge.json"):
        self.storage_path = storage_path
        self.documents: List[Dict[str, Any]] = []
        self._load()

    def _load(self):
        if os.path.exists(self.storage_path):
            with open(self.storage_path, "r") as f:
                self.documents = json.load(f)
        else:
            os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
            self.documents = []

    def _save(self):
        with open(self.storage_path, "w") as f:
            json.dump(self.documents, f, indent=2)

    def ingest_text(self, text: str, source: str, metadata: Optional[Dict[str, Any]] = None):
        """
        Simple ingestion: chunks text and stores with embeddings.
        """
        # Simple chunking (800 chars, no overlap for MVP simplicity)
        chunk_size = 800
        chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
        
        for i, chunk in enumerate(chunks):
            doc = {
                "source": source,
                "chunk_index": i,
                "content": chunk,
                "embedding": stub_embed(chunk),
                "metadata": metadata or {}
            }
            self.documents.append(doc)
        self._save()

    def retrieve(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Retrieves relevant chunks using cosine similarity.
        """
        query_emb = stub_embed(query)
        
        scored_docs = []
        for doc in self.documents:
            similarity = self._cosine_similarity(query_emb, doc["embedding"])
            scored_docs.append({**doc, "similarity": similarity})
            
        scored_docs.sort(key=lambda x: x["similarity"], reverse=True)
        return scored_docs[:top_k]

    def _cosine_similarity(self, v1: List[float], v2: List[float]) -> float:
        if len(v1) != len(v2):
            return 0.0
        dot_product = sum(a * b for a, b in zip(v1, v2))
        magnitude1 = math.sqrt(sum(a * a for a in v1))
        magnitude2 = math.sqrt(sum(a * a for a in v2))
        if magnitude1 == 0 or magnitude2 == 0:
            return 0.0
        return dot_product / (magnitude1 * magnitude2)
