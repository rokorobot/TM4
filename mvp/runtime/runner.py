from __future__ import annotations

import time
from datetime import datetime, timezone
from typing import Dict

from .run_id import derive_run_id
from .types import RunResult, RunSpec, TraceEvent
from .trace.jsonl_writer import JsonlTraceWriter
from .trace import schema
from .model_adapters.echo import EchoAdapter
from .model_adapters.fixed_response import FixedResponseAdapter
from .model_adapters.openai_adapter import OpenAIAdapter
from .model_adapters.gemini_adapter import GeminiAdapter
from .L1.context_optimizer import ContextOptimizer
from .model_adapters.deepseek_adapter import DeepSeekAdapter
from .model_adapters.ollama_adapter import OllamaAdapter
from .L1.request_cache import RequestCache


from .model_adapters.mock_adapter import MockAdapter

def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _get_adapter(name: str):
    # Minimal registry to keep L1 simple
    if name == "echo":
        return EchoAdapter()
    if name == "fixed":
        return FixedResponseAdapter()
    if name == "openai":
        return OpenAIAdapter()
    if name == "gemini":
        return GeminiAdapter()
    if name == "deepseek":
        return DeepSeekAdapter()
    if name == "ollama":
        return OllamaAdapter()
    if name == "mock":
        return MockAdapter()
    raise ValueError(f"Unknown adapter: {name}")

def run(spec: RunSpec, base_runs_dir: str = "runs") -> RunResult:
    run_id = spec.run_id or derive_run_id(spec)
    trace = JsonlTraceWriter(run_id=run_id, base_dir=base_runs_dir)

    t0 = time.perf_counter()

    # Event: run_started
    trace.append(
        TraceEvent(
            run_id=run_id,
            ts=_utc_now_iso(),
            event=schema.RUN_STARTED,
            trace_schema_version=schema.TRACE_SCHEMA_VERSION,
            data={
                "model": spec.model,
                "adapter": spec.adapter,
                "timeout_s": spec.timeout_s,
                "tags": spec.tags,
                "messages_count": len(spec.messages),
            },
        )
    )

    try:
        adapter = _get_adapter(spec.adapter)

        # Event: model_called (no secrets, no hidden state)
        trace.append(
            TraceEvent(
                run_id=run_id,
                ts=_utc_now_iso(),
                event=schema.MODEL_CALLED,
                trace_schema_version=schema.TRACE_SCHEMA_VERSION,
                data={
                    "model": spec.model,
                    "adapter": spec.adapter,
                },
            )
        )

        # Context Optimization (Pruning)
        spec.messages = ContextOptimizer.prune_messages(spec.messages)

        # Cache Check
        cache = RequestCache()
        # Extract genome hash from tags if present to ensure cache isolation between baseline and mutant
        extra_cache_data = {}
        if "genome_hash" in spec.tags:
            extra_cache_data["genome_hash"] = spec.tags["genome_hash"]
            
        cached_response = cache.get(
            spec.model, 
            [m.__dict__ if hasattr(m, '__dict__') else m for m in spec.messages],
            extra_data=extra_cache_data
        )
        
        if cached_response:
             output = cached_response
             print(f"[Runner] Cache Hit for {spec.model}")
        else:
             output = adapter.generate(
                model=spec.model,
                messages=spec.messages,
                timeout_s=spec.timeout_s,
             )
             cache.set(
                spec.model, 
                [m.__dict__ if hasattr(m, '__dict__') else m for m in spec.messages], 
                output,
                extra_data=extra_cache_data
             )

        timing_ms = int((time.perf_counter() - t0) * 1000)

        result = RunResult(
            run_id=run_id,
            status="ok",
            output_text=output,
            timing_ms=timing_ms,
            meta={"adapter": spec.adapter, "model": spec.model},
        )

        # Event: run_completed
        trace.append(
            TraceEvent(
                run_id=run_id,
                ts=_utc_now_iso(),
                event=schema.RUN_COMPLETED,
                trace_schema_version=schema.TRACE_SCHEMA_VERSION,
                data={
                    "status": "ok",
                    "timing_ms": timing_ms,
                    "output_len": len(output),
                },
            )
        )

        trace.write_result(
            {
                "run_id": result.run_id,
                "status": result.status,
                "output_text": result.output_text,
                "timing_ms": result.timing_ms,
                "trace_schema_version": schema.TRACE_SCHEMA_VERSION,
                "meta": result.meta,
            }
        )

        return result

    except Exception as e:
        timing_ms = int((time.perf_counter() - t0) * 1000)
        err = f"{type(e).__name__}: {e}"
        print(f"[L1 ERROR] {err}") # DEBUG: Print error to console

        # Event: run_failed
        trace.append(
            TraceEvent(
                run_id=run_id,
                ts=_utc_now_iso(),
                event=schema.RUN_FAILED,
                trace_schema_version=schema.TRACE_SCHEMA_VERSION,
                data={"status": "error", "timing_ms": timing_ms, "error": err},
            )
        )

        trace.write_result(
            {"run_id": run_id, "status": "error", "error": err, "timing_ms": timing_ms,"trace_schema_version": schema.TRACE_SCHEMA_VERSION,}
        )
        
        # XP-040: Dynamic Failover
        if spec.fallback_adapter:
            print(f"[Runner] Adapter '{spec.adapter}' failed. Failing over to '{spec.fallback_adapter}'...")
            import dataclasses
            new_spec = dataclasses.replace(spec, adapter=spec.fallback_adapter, fallback_adapter=None)
            # We return the result of the fallback run directly
            return run(new_spec, base_runs_dir)

        return RunResult(run_id=run_id, status="error", error=err, timing_ms=timing_ms)

def rlm_call(spec: RunSpec, budget: Dict[str, Any], tools_allowed: List[str]) -> RunResult:
    """
    L1 Primitive: Recursive call with explicit budget.
    """
    # In MVP, this is just a wrapper around run(), but in production it would enforce budget.
    # We inject the budget into tags for tracing.
    spec.tags["rlm_budget"] = budget
    spec.tags["rlm_tools"] = tools_allowed
    return run(spec)
