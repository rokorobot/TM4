from __future__ import annotations

from typing import List

from .base import ModelAdapter
from ..types import Message


class EchoAdapter(ModelAdapter):
    """
    Stub adapter: echoes the last user message.
    Deterministic, zero dependencies, no API keys.
    """

    def generate(self, model: str, messages: List[Message], timeout_s: float) -> str:
        last_user = ""
        for m in reversed(messages):
            if m.role == "user":
                last_user = m.content
                break
        return f"[echo:{model}] {last_user}"
