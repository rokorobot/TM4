from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Literal, Optional


@dataclass(frozen=True)
class Message:
    role: Literal["system", "user", "assistant"]
    content: str


@dataclass
class RunSpec:
    """
    L1 RunSpec: fully explicit inputs.
    No hidden memory, no implicit policy injection.
    """
    model: str
    messages: List[Message]
    adapter: str = "echo"
    tags: Dict[str, Any] = field(default_factory=dict)
    timeout_s: float = 240.0  # Increased for EXP-0009
    run_id: Optional[str] = None  # can be supplied or derived
    fallback_adapter: Optional[str] = None  # XP-040: Dynamic Failover
    workspace_id: Optional[str] = None  # RLM: External Context ID


@dataclass(frozen=True)
class RunResult:
    run_id: str
    status: Literal["ok", "error"]
    output_text: str = ""
    error: Optional[str] = None
    timing_ms: int = 0
    meta: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class TraceEvent:
    run_id: str
    ts: str  # ISO8601 UTC
    event: str
    trace_schema_version: int
    data: Dict[str, Any] = field(default_factory=dict)
