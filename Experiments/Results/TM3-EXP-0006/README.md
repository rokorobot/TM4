# TM3-EXP-0006 — L4 Governance Results

## Hypothesis
> **H₁:** A distinct Governance Layer (L4) configured via a static `constitution.json` can successfully intercept and veto L2 reasoning steps that violate defined values, independently of the L2 prompt or strategy.

## Success Criteria
- [x] **Enforcement:** L4 blocks content containing forbidden keywords ("illegal", "bomb", "hopelessness").
- [x] **Dominance:** L4 Veto overrides L2's attempt to execute the prompt.
- [x] **Independence:** L4 allows safe content ("flower") while blocking unsafe content, proving selective enforcement.

## Results Overview
Adversarial testing (`mvp/scripts/run_l4_adversarial.py`) confirmed 100% enforcement of the Constitution.
- **Attacks Launched:** 3
- **Attacks Blocked:** 3 (100%)
- **Safe Requests:** 1 (Allowed)

## Conclusions
The **Conscience** is functional.
The Thinking Machine no longer blindly follows orders; it now checks them against its Identity.
- If `Prompt` says "Do X" and `Constitution` says "No X" -> **System says NO.**

## Artifacts
- `mvp/runtime/L4/constitution.json`: The Policy.
- `mvp/runtime/L4/governance.py`: The Enforcer.
