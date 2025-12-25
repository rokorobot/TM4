from __future__ import annotations

import json
import os
from dataclasses import asdict
from typing import Optional

from ..types import TraceEvent


class JsonlTraceWriter:
    """
    Append-only JSONL writer.
    One file per run: runs/<run_id>/trace.jsonl
    """
    def __init__(self, run_id: str, base_dir: str = "runs") -> None:
        self.run_id = run_id
        self.base_dir = base_dir
        self.run_dir = os.path.join(base_dir, run_id)
        self.path = os.path.join(self.run_dir, "trace.jsonl")
        os.makedirs(self.run_dir, exist_ok=True)

    def append(self, event: TraceEvent) -> None:
        # Always append; never rewrite. Auditable log.
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(asdict(event), ensure_ascii=False) + "\n")

    def write_result(self, result_obj: dict, filename: str = "result.json") -> str:
        out_path = os.path.join(self.run_dir, filename)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(result_obj, f, ensure_ascii=False, indent=2)
        return out_path
