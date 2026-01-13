from __future__ import annotations

from typing import List

from .base import ModelAdapter
from ..types import Message


class FixedResponseAdapter(ModelAdapter):
    """
    Deterministic adapter: always returns the same response (optionally including model name).
    No API keys, no network, no state.
    """

    def __init__(self, response: str = "FIXED_RESPONSE") -> None:
        self._response = response

    def generate(self, model: str, messages: List[Message], timeout_s: float) -> str:
        return f"[fixed:{model}] {self._response}"
