# TM4.0 Phase 3 Implementation Plan: Optimization

**Goal:** Transform the verified Phase 2 MVP into a robust, knowledgeable, and efficient system.

## 1. XP-031: Real Knowledge RAG (L1)
**Objective:** Enable the machine to "Read" and "Remember" documents using vector embeddings, replacing the stub implementation.

### Implementation Steps
1.  **ChromaDB Integration:**
    *   Update `mvp/runtime/L1/knowledge_base.py` to use `chromadb`.
    *   Implement `ingest_text` with UUID generation and metadata storage.
    *   Implement `retrieve` using `collection.query`.
2.  **Tool Activation:**
    *   Update `mvp/runtime/L2/tools.py` to uncomment and enable `KnowledgeBase`.
    *   Expose `retrieve_knowledge` tool to the L2 Orchestrator.
3.  **Verification:**
    *   Create `mvp/scripts/test_knowledge_base.py`.
    *   Test case: Ingest a unique "Protocol" document and verify the machine can answer a question about it.

## 2. XP-032: Performance & Caching
**Objective:** Reduce API costs and latency by caching identical requests.

### Implementation Steps
1.  **Request Caching:**
    *   Modify `mvp/runtime/runner.py` or create a `CachingAdapter`.
    *   Store `(model, messages) -> response` in a local SQLite/JSON cache.
    *   Return cached response if hit.
2.  **Error Handling (429/500):**
    *   Implement exponential backoff in `mvp/runtime/model_adapters/base.py`.

## 3. XP-033: System Hardening
**Objective:** Final cleanup before "thinking" loop.

### Implementation Steps
1.  **Linting & Types:** Ensure all L1/L2/L3/L4 components pass static analysis.
2.  **Logging:** Standardize log formats across all layers.

## Success Criteria
*   [x] `test_knowledge_base.py` passes (RAG retrieval works).
*   [ ] System can run multiple queries without hitting API rate limits (Simulated).
