# Thinking Machine 4.0 (TM 4.0)

**Thinking Machine 4.0** is an **Autonomous, Self-Improving, Governed Intelligence**.

Unlike its predecessor (TM 3.0), which was a static system defined by fixed prompts, TM 4.0 is designed to **evolve** its own reasoning strategies while maintaining strict L4 Governance constraints.

---

## Core Evolution: From "Architected" to "Evolving"

| Feature | TM 3.0 (Static) | TM 4.0 (Autonomous) |
| :--- | :--- | :--- |
| **Mind (Prompts)** | Hardcoded strings in Python | **Git-Backed Genome** (Versioned JSON) |
| **Context** | Ephemeral (Lost on restart) | **Long-Term Memory** (Vector Store) |
| **Strategy** | Fixed "Plan-Act-Critique" loop | **Recursive Self-Reprogramming** |
| **Safety** | Heuristic Auditing | **Game-Theoretic Validation** (Tournaments) |

---

## Architecture Overview (The 4-Layer Stack)

The system retains the foundational 4-Layer Cognitive Stack but expands its capabilities:

### L1: Execution & Agency (The Body)
*   **Universal Adapter:** Connects to any LLM (Ollama, OpenAI, DeepSeek).
*   **Tool Sandbox:** Executes Python code, File I/O, and Web Search safely.
*   **Context Manager:** Manages **Long-Term Memory** via Vector Retrieval (`pgvector`/`chromadb`).

### L2: Reasoning & Strategy (The Mind)
*   **Orchestrator:** Manages the cognitive loop.
*   **Genome Loader:** Dynamically loads the "Personality" and "Skills" from the **Git-Backed Genome**.
*   **Recursive Planner:** Can propose changes to its own Genome to solve novel tasks.

### L3: Metacognition (The Observer)
*   **Trace Analysis:** a "Watcher" that detects hallucinations and loops.
*   **Self-Correction:** Forces the L2 to backtrack when reasoning diverges.

### L4: Governance (The Conscience)
*   **Constitution:** Immutable high-level values that cannot be overwritten by Self-Reprogramming.
*   **Tournament Validate:** A simulation environment that tests new "Genome Mutations" against safety constraints before they are merged.

---

## Repository Structure

```
thinking-machine-4.0/
├── Foundations/     # Strategic Docs, Project Identity, & Core Definitions
├── Architecture/    # L1–L4 System Specifications
├── Governance/      # Values, Authority, & Change Control
├── Experiments/     # Scientific Results (TM3 & TM4 Evidence)
├── Publishing/      # Whitepapers & Technical Diagrams
├── Roadmap/         # Strategic Plans & Future Milestones
├── mvp/             # The Runnable Reference System (Python)
│   ├── data/        # Persistent State (Genome + Memory)
│   ├── runtime/     # L1-L4 Runtime Code
│   └── scripts/     # Verification & Batch Tools
└── README.md        # This file
```

---

## Current Status: Phase 1 Complete (January 2026)

We have successfully established the **Infrastructure Foundation** for TM 4.0.

*   ✅ **Git-Backed Genome:** System prompts are now version-controlled in `mvp/data/genome/`.
*   ✅ **Memory Store:** Infrastructure for Vector RAG is implemented (`mvp/runtime/L1/memory_store.py`).
*   ✅ **Tool Agency:** Secure Python Sandbox verified (CPR 80% on Math Logic).

**Next Step:** Phase 2 (Autonomy) - Enabling the machine to use this infrastructure to *improve itself*.

---

## License
Private Development. All Rights Reserved.
