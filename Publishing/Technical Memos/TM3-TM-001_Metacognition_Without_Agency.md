# TM3-TM-001 — Metacognition Without Agency

**Status:** Draft  
**Authority Level:** Non-authoritative Technical Memo (Publishing layer)  
**Scope:** Clarify how TM 3.0 implements metacognitive improvement without autonomous agency  
**Canonical Dependencies:** `/Foundations`, `/Architecture`, `/Governance`, `/Experiments`  

---

## 1. Intent

This memo explains a core TM 3.0 design claim:

> TM 3.0 enables metacognition (systematic improvement of reasoning strategy across runs) **without** creating an autonomous agent.

The goal is to make this claim technically precise, reviewer-safe, and audit-friendly.

This memo does not introduce new architecture or authority. If any conflict exists, canonical documents prevail.

---

## 2. Canonical References (Pointers)

This memo is derived from the project’s canonical documents, particularly:

- Core definition: TM 3.0 as a governance/evaluation layer over existing LLMs  
- Architecture L1–L4: separation of execution, reasoning, observation, governance  
- Governance rules: capability changes treated as governed changes, not implementation details  
- Experiments: learning through registered, evaluated, auditable experiments

(Use this section to insert exact file paths and section anchors when you finalize citations.)

---

## 3. Definitions

### 3.1 Metacognition (TM 3.0)
Within TM 3.0, *metacognition* means:

- observing reasoning strategies and outcomes,
- evaluating performance using explicit criteria,
- comparing alternative strategies,
- selecting improvements **based on evidence**,
- and preserving traceability across runs.

Key property: improvement occurs **across runs**, not by changing the foundation model weights.

### 3.2 Agency (Excluded)
For this memo, *agency* refers to any system behavior that includes:

- self-generated goals or objectives,
- self-directed pursuit of outcomes,
- autonomous planning outside human-defined tasks,
- unreviewed self-modification or deployment,
- persistence of intent as an internal driver.

TM 3.0 explicitly excludes these behaviors.

---

## 4. Why “Metacognition” Is Often Misread as “Agency”

In common usage, “metacognition” can imply:
- a self-aware agent that reflects internally,
- a system that chooses its own goals,
- or a self-modifying intelligence.

TM 3.0 uses a narrower, safety-aligned meaning:

> Metacognition is a **controlled process** applied to system outputs and strategies, not a self-directing identity.

The system “improves” only via governed workflow, not via self-determination.

---

## 5. Architectural Mechanism: How TM 3.0 Does It

TM 3.0 achieves metacognition without agency via three enforced separations:

### 5.1 Separation A — Reasoning vs. Learning
- **L2 reasons** (produces candidate outputs)
- **L3 observes** (measures and records outcomes)
- **L4 governs** (approves changes)
- Learning is not an action; it is an **experiment + evaluation outcome**.

There is no component that both:
1) decides what to change, and  
2) changes it autonomously.

### 5.2 Separation B — Execution vs. Governance
- L1 executes tasks but has no authority to change its behavior.
- L4 can approve changes but does not execute tasks.

This prevents “execution drift” from becoming self-directed evolution.

### 5.3 Separation C — Evidence vs. Decision
- L3 produces evidence, metrics, and signals.
- L4 makes decisions via review processes.

Evidence can suggest change; it cannot enact it.

---

## 6. The Governance Gate: The Anti-Agentic Firewall

The governance gate is the critical mechanism preventing agency-like behavior.

A change can only move from “idea” to “reality” if it passes through:

1. **Experiment registration**
2. **Evaluation against explicit metrics**
3. **Review and approval protocols**
4. **Controlled deployment**
5. **Rollback capability**

This ensures:
- changes are intentional,
- changes are reviewable,
- changes are reversible.

This is structurally incompatible with autonomous self-modification.

---

## 7. Typical Misinterpretations and How TM 3.0 Prevents Them

### 7.1 “The system learns by itself”
Correction: the system improves only through *experiment discipline* and governance.

### 7.2 “The system decides what to optimize”
Correction: objectives and metrics are defined by humans and encoded in experiments.

### 7.3 “The system updates itself after seeing results”
Correction: results are archived; updates require governance approval and controlled deployment.

### 7.4 “The system is a persistent agent”
Correction: persistence is in **records and versioning**, not in an autonomous self.

---

## 8. Practical Implications for Safety and Review

This design yields several safety and audit advantages:

- **Predictable change pathways** (no silent drift)
- **Traceability** from outcomes → experiments → approved changes
- **Rollback** as a first-class operation
- Clear boundaries between:
  - reasoning capability
  - observation capability
  - authority to change the system

For reviewers: TM 3.0 is best evaluated as an **AI governance and evaluation framework**, not an agent.

---

## 9. Limitations

Metacognition without agency has deliberate constraints:

- improvement may be slower than autonomous systems
- human-in-the-loop review can be a bottleneck
- requires careful metric design to avoid Goodhart effects

These are acceptable trade-offs in safety-sensitive contexts.

---

## 10. Summary

TM 3.0 implements metacognition as a **governed, evidence-based workflow** rather than an autonomous agent.

- L2 generates reasoning outputs.
- L3 measures outcomes and records evidence.
- L4 governs change through review, controlled deployment, and rollback.
- Improvement occurs through experiments, not self-directed modification.

> Metacognition is a process. Governance is the gate. Agency is excluded by design.

---

**End of TM3-TM-001 (Draft)**
