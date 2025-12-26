#!/usr/bin/env python3
"""
TM3 L3 Observer Tool (read-only)

Reads a TM3 MVP run directory and validates:
- required files exist (trace.jsonl, result.json)
- trace event order and count
- key invariants (adapter/model/layer/messages_count/status)
- produces a human summary or JSON report

NO WRITES. Read-only by design.
"""

from __future__ import annotations

import argparse
import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


EXPECTED_EVENTS = ["run_started", "model_called", "run_completed"]
EXPECTED_TRACE_SCHEMA_VERSION = 1


@dataclass(frozen=True)
class Finding:
    level: str  # "ERROR" | "WARN" | "INFO"
    message: str


def _read_jsonl(path: Path) -> List[Dict[str, Any]]:
    events: List[Dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as f:
        for i, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                events.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise ValueError(f"Invalid JSON on line {i} in {path}: {e}") from e
    return events


def _read_json(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _safe_run_dir(run_dir: Path) -> Tuple[Path, Path]:
    run_dir = run_dir.resolve()
    trace_path = run_dir / "trace.jsonl"
    result_path = run_dir / "result.json"
    return trace_path, result_path


def _validate_events(events: List[Dict[str, Any]]) -> List[Finding]:
    findings: List[Finding] = []

    if len(events) != 3:
        findings.append(Finding("ERROR", f"Expected 3 trace events, found {len(events)}."))
        return findings  # can't reliably continue

    # Event names
    got = [e.get("event") for e in events]
    if got != EXPECTED_EVENTS:
        findings.append(Finding("ERROR", f"Event order mismatch. Expected {EXPECTED_EVENTS}, got {got}."))
        return findings

    # Minimal fields
    for idx, e in enumerate(events, start=1):
        for k in ("run_id", "ts", "event", "data"):
            if k not in e:
                findings.append(Finding("ERROR", f"Event {idx} missing required field '{k}'."))
        if not isinstance(e.get("data"), dict):
            findings.append(Finding("ERROR", f"Event {idx} 'data' must be an object."))

    # Trace schema versioning (v1)
    versions = []
    missing_version = False
    for idx, e in enumerate(events, start=1):
        v = e.get("trace_schema_version")
        if v is None:
            missing_version = True
        else:
            versions.append(v)

    if missing_version and not versions:
        # Legacy runs created before schema versioning
        findings.append(Finding("WARN", "trace_schema_version missing (legacy run)."))
    else:
        # If any event has a version, all should, and it must be consistent and expected
        if missing_version:
            findings.append(Finding("ERROR", "trace_schema_version missing on one or more events (inconsistent versioning)."))
        else:
            if len(set(versions)) != 1:
                findings.append(Finding("ERROR", f"Inconsistent trace_schema_version across events: {sorted(set(versions))}."))
            elif versions[0] != EXPECTED_TRACE_SCHEMA_VERSION:
                findings.append(Finding("ERROR", f"Unsupported trace_schema_version. Expected {EXPECTED_TRACE_SCHEMA_VERSION}, got {versions[0]}."))


    # Invariants (best-effort)
    started = events[0]
    model_called = events[1]
    completed = events[2]

    # L1 tag checks (in data.tags)
    tags = (started.get("data") or {}).get("tags") or {}
    if tags.get("layer") != "L1":
        findings.append(Finding("WARN", f"run_started.data.tags.layer expected 'L1', got {tags.get('layer')!r}."))

    # adapter/model consistency
    s_data = started.get("data") or {}
    m_data = model_called.get("data") or {}
    adapter_s = s_data.get("adapter")
    adapter_m = m_data.get("adapter")
    model_s = s_data.get("model")
    model_m = m_data.get("model")

    if adapter_s != adapter_m:
        findings.append(Finding("ERROR", f"Adapter mismatch: run_started={adapter_s!r}, model_called={adapter_m!r}."))

    if model_s != model_m:
        findings.append(Finding("ERROR", f"Model mismatch: run_started={model_s!r}, model_called={model_m!r}."))

    # messages_count should exist and be 2 (system+user) for our MVP runs
    mc = s_data.get("messages_count")
    if mc != 2:
        findings.append(Finding("WARN", f"messages_count expected 2, got {mc!r}."))

    # Completed fields
    c_data = completed.get("data") or {}
    if c_data.get("status") != "ok":
        findings.append(Finding("ERROR", f"run_completed.data.status expected 'ok', got {c_data.get('status')!r}."))
    if "timing_ms" not in c_data:
        findings.append(Finding("WARN", "run_completed.data.timing_ms missing."))
    if "output_len" not in c_data:
        findings.append(Finding("WARN", "run_completed.data.output_len missing."))

    if not findings:
        findings.append(Finding("INFO", "Trace schema and invariants look OK."))

    return findings


def _summarize(events: List[Dict[str, Any]], result: Dict[str, Any]) -> Dict[str, Any]:
    started, model_called, completed = events
    s_data = started.get("data") or {}
    c_data = completed.get("data") or {}
    return {
        "run_id": started.get("run_id"),
        "adapter": s_data.get("adapter"),
        "model": s_data.get("model"),
        "layer": (s_data.get("tags") or {}).get("layer"),
        "messages_count": s_data.get("messages_count"),
        "status": c_data.get("status"),
        "timing_ms_trace": c_data.get("timing_ms"),
        "output_len_trace": c_data.get("output_len"),
        "result_status": result.get("status"),
        "result_output_preview": (result.get("output_text") or "")[:120],
    }


def main() -> int:
    p = argparse.ArgumentParser(description="TM3 read-only trace observer (L3 tooling).")
    p.add_argument("--run-dir", required=True, help="Path to mvp/runs/<run_id>/ directory.")
    p.add_argument("--json", action="store_true", help="Output machine-readable JSON report.")
    args = p.parse_args()

    run_dir = Path(args.run_dir)
    trace_path, result_path = _safe_run_dir(run_dir)

    findings: List[Finding] = []
    if not run_dir.exists() or not run_dir.is_dir():
        findings.append(Finding("ERROR", f"Run directory not found: {run_dir}"))
    if not trace_path.exists():
        findings.append(Finding("ERROR", f"Missing trace file: {trace_path}"))
    if not result_path.exists():
        findings.append(Finding("ERROR", f"Missing result file: {result_path}"))

    report: Dict[str, Any] = {"run_dir": str(run_dir.resolve()), "findings": [], "summary": None}

    if any(f.level == "ERROR" for f in findings):
        report["findings"] = [f.__dict__ for f in findings]
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            for f in findings:
                print(f"{f.level}: {f.message}")
        return 2

    # Read + validate
    events = _read_jsonl(trace_path)
    result = _read_json(result_path)
    findings.extend(_validate_events(events))
    report["findings"] = [f.__dict__ for f in findings]
    report["summary"] = _summarize(events, result)

    has_error = any(f.level == "ERROR" for f in findings)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for f in findings:
            print(f"{f.level}: {f.message}")
        s = report["summary"] or {}
        print("\nSummary")
        print("-------")
        print(f"run_id:        {s.get('run_id')}")
        print(f"adapter/model: {s.get('adapter')} / {s.get('model')}")
        print(f"layer:         {s.get('layer')}")
        print(f"status:        trace={s.get('status')} result={s.get('result_status')}")
        print(f"timing_ms:     {s.get('timing_ms_trace')}")
        print(f"output_len:    {s.get('output_len_trace')}")
        print(f"preview:       {s.get('result_output_preview')}")

    return 2 if has_error else 0


if __name__ == "__main__":
    raise SystemExit(main())
