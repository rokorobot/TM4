"""
Trace Logger (L3).
Enforces the TM4_RLM_Trace_Schema for recursive reasoning traces.
"""
import json
import os
import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional

class TraceLogger:
    def __init__(self, run_id: str, experiment_id: str = "TM4-EXP-RLM-OPT-001"):
        self.run_id = run_id
        self.experiment_id = experiment_id
        self.run_dir = f"mvp/runs/{run_id}"
        os.makedirs(self.run_dir, exist_ok=True)
        self.trace_file = f"{self.run_dir}/trace.jsonl"
        
        # Initialize Trace Object (Header)
        header = {
            "run_id": self.run_id,
            "experiment_id": self.experiment_id,
            "timestamp_start": datetime.now().isoformat(),
            "type": "trace_header"
        }
        self._write(header)

    def log_node(self, 
                 node_id: str, 
                 parent_id: Optional[str], 
                 depth: int, 
                 action_type: str, 
                 input_data: str, 
                 output_data: str, 
                 tools_used: List[str] = None,
                 cost: Dict[str, Any] = None,
                 signals: Dict[str, Any] = None):
        """
        Logs a Node Object as per TM4_RLM_Trace_Schema.
        """
        node = {
            "node_id": node_id,
            "parent_id": parent_id,
            "depth": depth,
            "action_type": action_type,
            "input": input_data,
            "output": output_data,
            "tools_used": tools_used or [],
            "cost": cost or {"tokens": 0, "usd": 0.0},
            "signals": signals or {"progress": True, "loop_detected": False, "error": None},
            "timestamp": datetime.now().isoformat()
        }
        self._write(node)

    def log_summary(self, summary: Dict[str, Any]):
        """
        Logs the Summary Object at the end of the run.
        """
        summary_event = {
            "type": "trace_summary",
            "timestamp_end": datetime.now().isoformat(),
            "summary": summary
        }
        self._write(summary_event)

    def _write(self, data: Dict[str, Any]):
        with open(self.trace_file, "a") as f:
            f.write(json.dumps(data) + "\n")
