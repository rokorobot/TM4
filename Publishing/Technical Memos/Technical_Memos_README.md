# Technical Memos — Thinking Machine 3.0

## Authority Level
**Non-authoritative, technical explanatory layer**

This directory contains **individual Technical Memos** providing focused, technical explanations
of specific TM 3.0 design decisions.

Technical Memos explain *why* and *how* — they do not define rules or authority.

---

## Purpose

The Technical Memos directory exists to:

- support deep technical review
- document architectural and governance rationale
- clarify trade-offs and rejected alternatives
- provide precise references for reviewers and collaborators

---

## Canonical Dependency Rule

Every memo must reference canonical documents from:
- `/Foundations`
- `/Architecture`
- `/Governance`
- `/Experiments`

See canonical repository structure:
Foundations/Project_Repository_Structure/TM3_Project_Repository_Structure_v3.md
(this local subtree is illustrative and scoped to this section).


Canonical documents always take precedence.

---

## Naming Convention

- `TM3-TM-XXX_<Short_Title>.md`

Examples:
- `TM3-TM-001_Metacognition_Without_Agency.md`
- `TM3-TM-002_Governance_As_Architecture.md`

---

## Required Memo Structure

Each memo should include:
1. Scope and Intent
2. Canonical References
3. Technical Explanation
4. Constraints and Trade-offs
5. Implications and Limitations
6. Summary

---

## Lifecycle

- Draft → Review → Publish → Archive
- Superseded memos are retained for traceability

---

## Design Principle

> **Precision over persuasion.**

---

**End of Technical Memos Folder README**
