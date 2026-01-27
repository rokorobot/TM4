# Technical Memo: TM4 RLM Architecture & Governance
**Date:** 2026-01-14
**Subject:** Implementation Details of the Recursive Language Model (RLM) and L4 Governance

## 1. Recursive Language Model (RLM)
The RLM framework enables the agent to break down complex tasks into sub-tasks and execute them recursively.

### 1.1 L2 Orchestrator
The `L2Orchestrator` manages the lifecycle of a run. It:
-   **Plans**: Uses `RecursivePlanner` to decompose the user prompt.
-   **Executes**: Iterates through plan steps, calling tools or spawning sub-orchestrators.
-   **Observes**: Uses `MetaReasoner` to detect loops and enforce stopping criteria.

### 1.2 L1 Primitives
The execution layer provides the raw capabilities:
-   **`rlm_call`**: The primitive for recursion.
-   **`workspace`**: A shared context for passing data between parent and child runs.
-   **`KnowledgeBase`**: A ChromaDB-backed RAG engine with `DocumentLoader` for PDF/DOCX ingestion.

## 2. L4 Governance Engine
The Governance Engine ensures safety during self-optimization.

### 2.1 Autonomy Tokens
Permissions are granted via signed JSON tokens (`Governance/Autonomy_Tokens/`).
-   **Scope**: Defines allowed paths (e.g., `/l2/decomposition/*`) and deny paths.
-   **Expiration**: Tokens have a strict TTL.
-   **Validation**: The `commit_patch` tool validates the token before applying any change.

### 2.2 Immutable Commit Log
All changes to `policy_config.json` are recorded in `mvp/runs/{run_id}/governance/commit.log`.
-   **Hash Chain**: Each record includes the hash of the previous record (`prev_record_hash`), creating a tamper-evident chain.
-   **Atomicity**: File locking ensures concurrent safety.

## 3. Observability
The Admin Dashboard (`tools/dashboard/app.py`) provides a read-only view of:
-   **Traces**: The full execution tree.
-   **Decisions**: Governance approvals.
-   **Commits**: The history of system evolution.
