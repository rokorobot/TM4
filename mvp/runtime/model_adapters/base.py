from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List

from ..types import Message


class ModelAdapter(ABC):
    """
    L1 adapter interface. Replaceable engines.
    Must not store state across runs.
    """

    @abstractmethod
    def generate(self, model: str, messages: List[Message], timeout_s: float) -> str:
        raise NotImplementedError
