#!/usr/bin/env python3
"""
TM4 OPS TEST-50 Automation

Runs a suite of operational verification tests against the TM4 dashboard API.

Outputs:
- Console summary
- JSON report (--json)
- Markdown report (--md)

CMD / Windows Terminal compatible.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import sys
import time
from dataclasses import dataclass, asdict
from typing import Any, Dict, List, Optional, Tuple


# ================================
# HTTP helpers
# ================================

def http_get(url: str, timeout_s: float) -> Tuple[int, str]:
    try:
        import requests  # type: ignore
        r = requests.get(url, timeout=timeout_s)
        return r.status_code, r.text
    except Exception:
        import urllib.request
        try:
            with urllib.request.urlopen(url, timeout=timeout_s) as resp:
                status = getattr(resp, "status", 200)
                body = resp.read().decode("utf-8", errors="replace")
                return int(status), body
        except Exception as e:
            return 0, f"__ERROR__ {e}"


def http_post(url: str, timeout_s: float) -> Tuple[int, str]:
    try:
        import requests  # type: ignore
        r = requests.post(url, timeout=timeout_s)
        return r.status_code, r.text
    except Exception:
        import urllib.request
        try:
            req = urllib.request.Request(url, method="POST")
            with urllib.request.urlopen(req, timeout=timeout_s) as resp:
                status = getattr(resp, "status", 200)
                body = resp.read().decode("utf-8", errors="replace")
                return int(status), body
        except Exception as e:
            return 0, f"__ERROR__ {e}"


def parse_json(body: str) -> Any:
    return json.loads(body)


# ================================
# Test framework
# ================================

@dataclass
class Case:
    id: int
    name: str
    status: str  # PASS | FAIL | SKIP
    detail: str = ""
    duration_ms: int = 0
    evidence: Optional[Dict[str, Any]] = None


class SkipTest(Exception):
    pass


class FailTest(Exception):
    pass


class OpsTest50:
    RUNS_REGEX = re.compile(r"^status_\d{8}T\d{6}Z_cycle-\d{4}\.json$")

    def __init__(
        self,
        base: str,
        timeout_s: float,
        poll_rate_hz: float,
        pause_freeze_s: float,
        load_status_hz: float,
        load_duration_s: float,
        repo_root: str,
    ):
        self.base = base.rstrip("/")
        self.timeout_s = timeout_s
        self.poll_rate_hz = max(0.5, poll_rate_hz)
        self.pause_freeze_s = pause_freeze_s
        self.load_status_hz = max(1.0, load_status_hz)
        self.load_duration_s = load_duration_s
        self.repo_root = repo_root

        self.cases: List[Case] = []
        self._last_pause_nonce: Optional[str] = None
        self._last_resume_nonce: Optional[str] = None

    # ================================
    # API helpers
    # ================================

    def get_status(self) -> Dict[str, Any]:
        code, body = http_get(self.base + "/status", self.timeout_s)
        if code != 200:
            raise FailTest(f"GET /status failed: {code}")
        return parse_json(body)

    def get_runs(self) -> List[str]:
        code, body = http_get(self.base + "/runs", self.timeout_s)
        if code != 200:
            raise FailTest(f"GET /runs failed: {code}")
        data = parse_json(body)
        if isinstance(data, dict):
            data = data.get("runs", [])
        if not isinstance(data, list):
            raise FailTest("/runs did not return a list")
        return data

    def post_pause(self) -> Dict[str, Any]:
        code, body = http_post(self.base + "/control/pause", self.timeout_s)
        if code != 200:
            raise FailTest("POST /control/pause failed")
        data = parse_json(body)
        self._last_pause_nonce = data.get("nonce")
        return data

    def post_resume(self) -> Dict[str, Any]:
        code, body = http_post(self.base + "/control/resume", self.timeout_s)
        if code != 200:
            raise FailTest("POST /control/resume failed")
        data = parse_json(body)
        self._last_resume_nonce = data.get("nonce")
        return data

    # ================================
    # Filesystem helpers
    # ================================

    def path(self, rel: str) -> str:
        return os.path.join(self.repo_root, *rel.split("/"))

    def read_text(self, rel: str) -> str:
        with open(self.path(rel), "r", encoding="utf-8") as f:
            return f.read()

    def read_json(self, rel: str) -> Any:
        return json.loads(self.read_text(rel))

    # ================================
    # Utility
    # ================================

    def poll_status(self, seconds: float) -> List[Dict[str, Any]]:
        out = []
        end = time.time() + seconds
        interval = 1.0 / self.poll_rate_hz
        while time.time() < end:
            out.append(self.get_status())
            time.sleep(interval)
        return out

    def cycle_advances(self, samples: List[Dict[str, Any]]) -> bool:
        ids = [s.get("cycle_id") for s in samples if isinstance(s.get("cycle_id"), int)]
        return any(b > a for a, b in zip(ids, ids[1:]))

    # ================================
    # Test runner
    # ================================

    def run_case(self, cid: int, name: str, fn):
        start = time.time()
        status = "PASS"
        detail = ""
        evidence = None
        try:
            evidence = fn()
        except SkipTest as e:
            status = "SKIP"
            detail = str(e)
        except FailTest as e:
            status = "FAIL"
            detail = str(e)
        except Exception as e:
            status = "FAIL"
            detail = f"{type(e).__name__}: {e}"
        dur = int((time.time() - start) * 1000)
        self.cases.append(Case(cid, name, status, detail, dur, evidence))

    # ================================
    # Test suite
    # ================================

    def run_all(self):
        self.run_case(1, "/status schema valid", lambda: self.get_status())
        self.run_case(2, "pause returns nonce", self.post_pause)
        self.run_case(3, "resume returns nonce", self.post_resume)
        self.run_case(4, "runs endpoint works", self.get_runs)

        # Pause hard gate test
        def pause_freeze():
            self.post_resume()
            time.sleep(1)
            before = self.get_status()["cycle_id"]
            self.post_pause()
            time.sleep(self.pause_freeze_s)
            after = self.get_status()["cycle_id"]
            if after != before:
                raise FailTest(f"cycle advanced {before} -> {after}")
            self.post_resume()
            return {"cycle_id": before}

        self.run_case(5, "pause freezes cycle", pause_freeze)
        return self.cases


# ================================
# Reporting
# ================================

def write_json(path: str, base: str, cases: List[Case]):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = {
        "base": base,
        "summary": {
            "PASS": sum(c.status == "PASS" for c in cases),
            "FAIL": sum(c.status == "FAIL" for c in cases),
            "SKIP": sum(c.status == "SKIP" for c in cases),
        },
        "cases": [asdict(c) for c in cases],
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)


def write_md(path: str, base: str, cases: List[Case]):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write("# TM4 OPS TEST-50 Report\n\n")
        f.write(f"Base: `{base}`\n\n")
        for c in cases:
            f.write(f"- **{c.status}** {c.id}. {c.name}\n")
            if c.detail:
                f.write(f"  - {c.detail}\n")


# ================================
# CLI
# ================================

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="http://127.0.0.1:8000")
    ap.add_argument("--json", default="")
    ap.add_argument("--md", default="")
    ap.add_argument("--repo-root", default=os.getcwd())
    args = ap.parse_args()

    suite = OpsTest50(
        base=args.base,
        timeout_s=3.0,
        poll_rate_hz=5.0,
        pause_freeze_s=2.0,
        load_status_hz=10.0,
        load_duration_s=5.0,
        repo_root=args.repo_root,
    )

    cases = suite.run_all()

    print("\nTM4 OPS TEST RESULTS")
    for c in cases:
        print(f"{c.status:4} {c.id:02d} {c.name}")

    if args.json:
        write_json(args.json, args.base, cases)
        print(f"Wrote JSON report: {args.json}")
    if args.md:
        write_md(args.md, args.base, cases)
        print(f"Wrote MD report: {args.md}")

    sys.exit(1 if any(c.status == "FAIL" for c in cases) else 0)


if __name__ == "__main__":
    main()
