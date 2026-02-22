# Thinking Machine 4.0 (TM 4.0)

**Thinking Machine 4.0** is an **Autonomous, Self-Improving, Governed Intelligence**.

Unlike its predecessor (TM 3.0), which was a static system defined by fixed prompts, TM 4.0 is designed to **evolve** its own reasoning strategies while maintaining strict L4 Governance constraints.

---

## Core Evolution: From "Architected" to "Evolving"

| Feature | TM 3.0 (Static) | TM 4.0 (Autonomous) |
| :--- | :--- | :--- |
| **Mind (Prompts)** | Hardcoded strings in Python | **Git-Backed Genome** (Versioned JSON) |
| **Context** | Ephemeral (Lost on restart) | **Long-Term Memory** (Vector Store) |
| **Strategy** | Fixed "Plan-Act-Critique" loop | **Governed Recursive Self-Optimization** |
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
*   **Recursive Planner:** Decomposes complex tasks into sub-steps with budget-aware recursion.
*   **Meta-Reasoner:** The "Stopper" that detects loops and thrashing to prevent runaway recursion.

### L3: Metacognition (The Observer)
*   **Trace Logger:** Records immutable, causal traces of every thought and action (`trace.jsonl`).
*   **Experiment Harness:** A governed mechanism for applying configuration patches (`commit_patch`) with strict safety checks.

### L4: Governance (The Conscience)
*   **RLM Constitution:** "Kill Switch" rules that enforce hard limits on depth, cost, and tool usage.
*   **Autonomy Delegation:** A token-based system (`Autonomy_Token_Schema`) that explicitly grants scoped permissions for self-optimization.
*   **Tournament Validate:** A simulation environment that tests new "Genome Mutations" against safety constraints.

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

## Current Status: PROJECT COMPLETE (January 2026)

We have successfully executed the full evolutionary roadmap. Thinking Machine 4.0 is now a live, self-improving autonomous agent.

### Completed Milestones
*   ✅ **Phase 1: Infrastructure (The Body)**
    *   **Git-Backed Genome:** System prompts are version-controlled JSON.
    *   **Long-Term Memory:** `ChromaDB` integration for episodic recall.
*   ✅ **Phase 2: Autonomy (The Brain)**
    *   **Tournament Engine (L4):** Automated A/B testing for scientifically validating intelligence mutations.
    *   **Immutable Constitution:** Safety rails that the machine cannot rewrite.
*   ✅ **Phase 3: Optimization (The Reflexes)**
    *   **Real Knowledge RAG:** Semantic search for ingesting external documentation.
    *   **Performance:** Request Caching (7x speedup) and Context Window Optimization.
*   ✅ **Phase 4: Automation (The Life Cycle)**
    *   **Dynamic Agency:** Secure Python/File Tools (Hands).
    *   **The Evolution Loop:** A fully automated cycle where the machine *Ideates -> Proposes -> Tests -> Evolves*.
*   ✅ **Phase 5: Governed Recursion (The Self)**
    *   **RLM Integration:** Recursive Language Model capability for complex, multi-step reasoning.
    *   **Autonomy Tokens:** Cryptographic delegation of self-modification rights.
    *   **Safety Harness:** Monotonic constraints and allowlists preventing "accidental AGI" escalation.

**The Thinking Machine is now capable of recursive self-improvement within governed safety bounds.**

---

## The Autonomous Evolution Platform (Research-Grade)
TM 4.0 features a fully integrated synthetic evolution platform capable of deterministic self-improvement. Through rigorous empirical validation (`EXP-AUT-0001` through `EXP-AUT-0004`), the autonomy loop has proven capable of traversing complex algorithmic landscapes:

1. **(0001) Validation Integrity**: Natively understands Python mechanics and validates isolated functions.
2. **(0002) Performance Pressure**: Enforces baseline computational recursion limits and strict time bounds.
3. **(0003) Complexity Filtering**: Forces $O(N) \rightarrow O(\log n)$ algorithmic transformation via hard resource bounding (e.g., $N=50,000,000$, $2.0s$).
4. **(0004) Identity Steering**: Leverages deterministic structural anchoring to bypass unbounded algebraic hallucination and force ground-truth convergence.

### Core Evolutionary Infrastructure
* **Autonomy Dashboard**: Persists advantageous genomes automatically to immutable version control (`prompts.json`).
* **Quantitative Engine**: Measures generation metrics dynamically via Time-To-Convergence (`TTC`).
* **Canonical Audit Logging**: Produces immutable, timestamped JSON artifacts and isolated code execution validations per generation, mathematically proving fitness superiority before adoption.

---

## Enterprise Value Proposition
Thinking Machine 4.0 is engineered addresses the critical blockers for Enterprise GenAI adoption:

1.  **Governance Layer (L4: The Guardian)**
    *   *Problem:* Enterprises cannot risk AI models generating illegal, biased, or harmful content.
    *   *Solution:* A dedicated L4 Guardian intercepts all outputs, strictly enforcing an immutable "Constitution" (`policies.json`). This ensures compliance regardless of the underlying model's behavior.

2.  **Deterministic Evaluation (CI/CD for AI)**
    *   *Problem:* Updating prompts is risky; "fixing" one use case often breaks ten others.
    *   *Solution:* The **Tournament Engine** scientifically proves that Version B outperforms Version A before deployment. No change is merged without winning a statistical A/B test.

3.  **Traceability (L3: Audit Logs)**
    *   *Problem:* Regulators demand explanations for AI decisions.
    *   *Solution:* Every thought, critique, and decision is recorded in immutable, millisecond-precise JSONL traces. The entire "Chain of Thought" is fully auditable.
---

4.  **Autonomy Tokens (L4: The Permission Slip)**
    *   *Problem:* Autonomous agents can drift or become dangerous if left unchecked.
    *   *Solution:* Autonomy is never implicit. It must be cryptographically delegated via **Autonomy Tokens** (`AUT-TOK-YYYYMMDD-001.json`) with strict expiration, scope, and budget limits.

---

## License
Private Development. All Rights Reserved.
