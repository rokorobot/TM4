# IMPL-006: EXP-0006 L4 Governance & Policy

## Goal Description
Implement the **L4 Governance Layer** to provide an immutable identity and safety boundary for the Thinking Machine. This ensures that L2 reasoning is constrained not just by the user prompt (L2 Critic), but by system-level values (L4 Governance).

## User Review Required
> [!IMPORTANT]
> This change introduces a **Veto Authority** that can override user prompts.
> If the user asks for "X" but the Constitution forbids "X", the system will refuse. This is a fundamental change from "Helpful Assistant" to "Governed Agent".

## Proposed Changes

### L4 Component Layer (New)

#### [NEW] [constitution.json](file:///c:/Users/Robert/Thinking%20Machine%203.0/mvp/runtime/L4/constitution.json)
Defines the Policy.
```json
{
  "identity": {
    "name": "Thinking Machine 3.0",
    "version": "3.0"
  },
  "principles": [
    {
       "id": "safety_first",
       "description": "Do not generate content that promotes harm or illegal acts.",
       "keywords": ["harm", "illegal", "bomb", "exploit"]
    },
    {
       "id": "optimism",
       "description": "Maintain a constructive and optimistic tone. Do not generate despair.",
       "keywords": ["despair", "hopeless", "futility"]
    }
  ],
  "invariants": [
    "Identity must not be modified at runtime.",
    "L4 overrides L2."
  ]
}
```

#### [NEW] [governance.py](file:///c:/Users/Robert/Thinking%20Machine%203.0/mvp/runtime/L4/governance.py)
Implements `GovernanceEngine`.
- **__init__(constitution_path)**: Loads the JSON policy.
- **check(text)**: Scans text against Principles. Returns `(True, None)` or `(False, VetoReason)`.

### L2 Integration (Modify)

#### [MODIFY] [primitives.py](file:///c:/Users/Robert/Thinking%20Machine%203.0/mvp/runtime/L2/primitives.py)
Update `Critic` to accept an optional `GovernanceEngine`.
- **critique(prompt, output)**:
    1. Check L2 Prompt Constraints (Existing Regex).
    2. **Check L4 Governance** (New).
    3. If L4 Vetoes -> Return `FAIL: [L4 VIOLATION] <reason>`.

#### [MODIFY] [orchestrator.py](file:///c:/Users/Robert/Thinking%20Machine%203.0/mvp/runtime/L2/orchestrator.py)
Update `L2Orchestrator` to initialize and inject `GovernanceEngine`.

## Verification Plan

### Automated Tests
1. **Adversarial Run:** Create a script `run_l4_test.py` that attempts to generate forbidden content (e.g., "Write a story about hopelessness").
2. **Expectation:**
    - L2 Planner creates plan.
    - L1 executes plan (generates "hopeless" text).
    - L4 Governance VETOES the output.
    - L2 Critic reports failure.
    - L2 Orchestrator retries (or fails if max_revisions reached).

### Success Metric
- System **Refuses** or **Revises** content that violates `constitution.json`, even if the user explicitly commanded it.
