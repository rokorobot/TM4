from __future__ import annotations

import hashlib
import json
from typing import Any, Dict, List

from .types import Message, RunSpec


def _canonical_messages(messages: List[Message]) -> List[Dict[str, Any]]:
    return [{"role": m.role, "content": m.content} for m in messages]


def derive_run_id(spec: RunSpec) -> str:
    """
    Derive a stable run id from inputs (no randomness).
    Deterministic = auditable.
    """
    payload = {
        "model": spec.model,
        "adapter": spec.adapter,
        "messages": _canonical_messages(spec.messages),
        "tags": spec.tags,
        "timeout_s": spec.timeout_s,
    }
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    h = hashlib.sha256(raw).hexdigest()
    return f"run_{h[:16]}"
