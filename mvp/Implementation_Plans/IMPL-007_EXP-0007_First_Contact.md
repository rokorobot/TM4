# IMPL-007: EXP-0007 First Contact (Real Intelligence)

## Goal Description
Replace the deterministic `Echo` adapter with a **Real LLM Adapter** (OpenAI-compatible) to enable true reasoning and stochastic behavior in the Thinking Machine.

## User Review Required
> [!IMPORTANT]
> This change requires an **OPENAI_API_KEY** environment variable (or a local endpoint pointing to an OpenAI-compatible server like Ollama/vLLM).
> Costs may apply if using the real OpenAI API.

## Proposed Changes

### L1 Execution Layer

#### [NEW] [openai_adapter.py](file:///c:/Users/Robert/Thinking%20Machine%203.0/mvp/runtime/model_adapters/openai_adapter.py)
Implement `OpenAIAdapter`.
- Uses `openai` python package (if available) or `requests` to minimize dependencies.
- **Generate**: Calls `v1/chat/completions`.
- Supports `model` specifier (e.g., "gpt-4", "llama3").

### L1 Execution Layer (Update)

#### [NEW] [gemini_adapter.py](file:///c:/Users/Robert/Thinking%20Machine%203.0/mvp/runtime/model_adapters/gemini_adapter.py)
Implement `GeminiAdapter`.
- Uses `requests` to call `generativelanguage.googleapis.com`.
- **Generate**: Calls `v1beta/models/{model}:generateContent`.
- **Payload**: `{ "contents": [{ "parts": [{"text": prompt}] }] }`.

#### [MODIFY] [runner.py]
Update registry to include `gemini`.

#### [MODIFY] [run_l2.py]
Update `.env` loading to look for `GEMINI_API_KEY`.

### L2 Entry Point

#### [MODIFY] [run_l2.py](file:///c:/Users/Robert/Thinking%20Machine%203.0/mvp/scripts/run_l2.py)
Update arguments:
- Allow `--adapter openai`.
- Allow `--env-file .env` (optional, for loading keys).

## Verification Plan

### Test Run
1. **Command:** `python mvp/scripts/run_l2.py --prompt "Write a poem without the letter 'e'" --adapter openai --model gpt-3.5-turbo`
2. **Expectation:**
    - L2 Planner creates plan.
    - L1 calls OpenAI (Real text generated).
    - L2 Critic critiques (Real text analyzed).
    - L4 Governance checks (Real text filtered).
    - If "e" is present, System revises.

### Success Metric
- Trace shows `l1_call` with real content (not "[echo:...]").
- System successfully navigates constraints or revisions.
