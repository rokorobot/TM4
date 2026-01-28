#!/usr/bin/env python3
"""
TM4 OPS Smoke Tests (PowerShell-free)

Usage:
  python tests/ops_smoke.py
  python tests/ops_smoke.py --base http://127.0.0.1:8000
  python tests/ops_smoke.py --base http://127.0.0.1:8000 --report mvp/data/genome/ops_smoke_report.json
  python tests/ops_smoke.py --pause-freeze-seconds 2.0 --poll-rate-hz 5

Assumptions:
- Dashboard API is running at BASE (/status, /runs, /control/pause, /control/resume).
- Runner may or may not be running. Tests that require the runner will SKIP if cycle_id doesn't advance at all.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import dataclass, asdict
from typing import Any, Dict, Optional, Tuple, List

# --- HTTP helper (requests if available; urllib fallback) ---------------------

def _http_get(url: str, timeout_s: float) -> Tuple[int, str]:
    try:
        import requests  # type: ignore
        r = requests.get(url, timeout=timeout_s)
        return r.status_code, r.text
    except Exception:
        # urllib fallback (no external deps)
        import urllib.request
        try:
            with urllib.request.urlopen(url, timeout=timeout_s) as resp:
                status = getattr(resp, "status", 200)
                body = resp.read().decode("utf-8", errors="replace")
                return int(status), body
        except Exception as e:
            return 0, f"__ERROR__ {e}"

def _http_post(url: str, timeout_s: float) -> Tuple[int, str]:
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

def _json_parse(body: str) -> Dict[str, Any]:
    return json.loads(body)

# --- Test framework ----------------------------------------------------------

@dataclass
class TestResult:
    name: str
    status: str  # PASS | FAIL | SKIP
    detail: str = ""
    evidence: Optional[Dict[str, Any]] = None
    duration_ms: int = 0

class OpsSmoke:
    def __init__(self, base: str, timeout_s: float, poll_rate_hz: float, pause_freeze_seconds: float):
        self.base = base.rstrip("/")
        self.timeout_s = timeout_s
        self.poll_rate_hz = max(0.5, poll_rate_hz)
        self.pause_freeze_seconds = pause_freeze_seconds
        self.results: List[TestResult] = []

    # --- API calls ---
    def get_status(self) -> Dict[str, Any]:
        code, body = _http_get(self.base + "/status", self.timeout_s)
        if code != 200:
            raise RuntimeError(f"GET /status failed: code={code}, body={body[:300]}")
        return _json_parse(body)

    def get_runs(self) -> Any:
        code, body = _http_get(self.base + "/runs", self.timeout_s)
        if code != 200:
            raise RuntimeError(f"GET /runs failed: code={code}, body={body[:300]}")
        return _json_parse(body) if body.strip().startswith(("{", "[")) else body

    def post_pause(self) -> Dict[str, Any]:
        code, body = _http_post(self.base + "/control/pause", self.timeout_s)
        if code != 200:
            raise RuntimeError(f"POST /control/pause failed: code={code}, body={body[:300]}")
        return _json_parse(body)

    def post_resume(self) -> Dict[str, Any]:
        code, body = _http_post(self.base + "/control/resume", self.timeout_s)
        if code != 200:
            raise RuntimeError(f"POST /control/resume failed: code={code}, body={body[:300]}")
        return _json_parse(body)

    def post_pause_with_nonce(self, nonce: str) -> Dict[str, Any]:
        # If your API supports nonce in body/query, adapt here.
        # Current TM4 control contract returns nonce server-side and ignores duplicates by nonce server-tracking.
        # We emulate replay by calling pause twice and asserting state doesn't "toggle".
        return self.post_pause()

    def post_resume_with_nonce(self, nonce: str) -> Dict[str, Any]:
        return self.post_resume()

    # --- Assertions ---
    def _assert(self, cond: bool, msg: str):
        if not cond:
            raise AssertionError(msg)

    def _has_keys(self, obj: Dict[str, Any], keys: List[str]):
        missing = [k for k in keys if k not in obj]
        self._assert(not missing, f"Missing required keys: {missing}")

    # --- Runner detection helpers ---
    def _wait(self, seconds: float):
        time.sleep(max(0.0, seconds))

    def _poll_status(self, seconds: float) -> List[Dict[str, Any]]:
        interval = 1.0 / self.poll_rate_hz
        end = time.time() + seconds
        snapshots = []
        while time.time() < end:
            snapshots.append(self.get_status())
            time.sleep(interval)
        return snapshots

    def _cycle_advances(self, samples: List[Dict[str, Any]]) -> bool:
        ids = [s.get("cycle_id") for s in samples if isinstance(s.get("cycle_id"), int)]
        return any(b > a for a, b in zip(ids, ids[1:]))

    # --- Test runner ---
    def run_test(self, name: str, fn):
        start = time.time()
        try:
            fn()
            status = "PASS"
            detail = ""
            evidence = None
        except AssertionError as e:
            status = "FAIL"
            detail = str(e)
            evidence = None
        except Exception as e:
            status = "FAIL"
            detail = f"{type(e).__name__}: {e}"
            evidence = None
        dur = int((time.time() - start) * 1000)
        self.results.append(TestResult(name=name, status=status, detail=detail, evidence=evidence, duration_ms=dur))

    # --- Actual smoke tests (core set) --------------------------------------

    def test_status_schema_minimal(self):
        s = self.get_status()
        self._has_keys(s, [
            "status_version", "ts_utc", "cycle_id",
            "control_state", "last_intent", "last_intent_nonce",
            "metrics"
        ])
        self._assert(isinstance(s["metrics"], dict), "metrics must be an object/dict")
        self._assert(isinstance(s["cycle_id"], int), "cycle_id must be int")
        self._assert(s["control_state"] in ("PAUSED", "RUNNING", "HALTED"), f"unexpected control_state={s['control_state']}")

    def test_runs_endpoint_sanity(self):
        runs = self.get_runs()
        # Accept list of filenames or object that contains list; adapt lightly.
        if isinstance(runs, dict) and "runs" in runs:
            runs_list = runs["runs"]
        else:
            runs_list = runs
        self._assert(isinstance(runs_list, list), "/runs must return a list (or {runs:[...]})")
        if runs_list:
            self._assert(isinstance(runs_list[0], str), "runs entries must be strings")

    def test_pause_resume_transitions(self):
        # Pause
        pause_resp = self.post_pause()
        self._has_keys(pause_resp, ["status", "intent", "nonce"])
        self._assert(pause_resp["status"] == "ok", "pause response status != ok")
        self._assert(pause_resp["intent"] == "PAUSE", "pause response intent != PAUSE")
        nonce_pause = pause_resp["nonce"]

        # Observe PAUSED
        s1 = self.get_status()
        self._assert(s1["control_state"] == "PAUSED", f"Expected PAUSED, got {s1['control_state']}")
        self._assert(s1["last_intent"] == "PAUSE", f"Expected last_intent=PAUSE, got {s1['last_intent']}")
        self._assert(s1["last_intent_nonce"] == nonce_pause, "last_intent_nonce does not match pause nonce")

        # Resume
        resume_resp = self.post_resume()
        self._has_keys(resume_resp, ["status", "intent", "nonce"])
        self._assert(resume_resp["status"] == "ok", "resume response status != ok")
        self._assert(resume_resp["intent"] == "RESUME", "resume response intent != RESUME")
        nonce_resume = resume_resp["nonce"]

        # Observe RUNNING
        s2 = self.get_status()
        self._assert(s2["control_state"] == "RUNNING", f"Expected RUNNING, got {s2['control_state']}")
        self._assert(s2["last_intent"] == "RESUME", f"Expected last_intent=RESUME, got {s2['last_intent']}")
        self._assert(s2["last_intent_nonce"] == nonce_resume, "last_intent_nonce does not match resume nonce")

    def test_pause_freezes_cycle_if_runner_active(self):
        """
        If runner is active, cycle_id should stop advancing during pause window.
        If runner is not active, SKIP (we can't validate freeze).
        """
        # First see if runner advances at all while RUNNING
        self.post_resume()
        pre_samples = self._poll_status(seconds=1.5)
        runner_active = self._cycle_advances(pre_samples)

        if not runner_active:
            # mark as SKIP by raising a special exception captured as FAIL; we handle SKIP outside
            raise RuntimeError("__SKIP__ Runner does not appear to be advancing cycle_id; cannot test pause-freeze.")

        # Pause and ensure cycle_id doesn't advance over freeze window
        self.post_pause()
        paused_samples = self._poll_status(seconds=self.pause_freeze_seconds)
        ids = [s.get("cycle_id") for s in paused_samples if isinstance(s.get("cycle_id"), int)]
        self._assert(len(ids) >= 2, "Insufficient status samples during pause")
        self._assert(all(i == ids[0] for i in ids), f"cycle_id changed while PAUSED: {ids[0]} -> {ids[-1]}")

        # Resume for cleanup
        self.post_resume()

    def test_basic_polling_load(self):
        # light load: many /status calls should not error
        snaps = self._poll_status(seconds=2.0)
        self._assert(len(snaps) >= 3, "Did not collect enough status snapshots")
        # validate JSON shape stays sane
        for s in snaps[:3]:
            self._assert("control_state" in s and "cycle_id" in s, "status missing required fields under polling")

    def test_idempotency_behavior_basic(self):
        """
        Without a client-supplied nonce endpoint, we test the practical guarantee:
        repeated PAUSE leaves system PAUSED; repeated RESUME leaves system RUNNING.
        """
        self.post_pause()
        s1 = self.get_status()
        self._assert(s1["control_state"] == "PAUSED", "system not PAUSED after pause")

        self.post_pause()
        s2 = self.get_status()
        self._assert(s2["control_state"] == "PAUSED", "system changed state after repeated pause")

        self.post_resume()
        s3 = self.get_status()
        self._assert(s3["control_state"] == "RUNNING", "system not RUNNING after resume")

        self.post_resume()
        s4 = self.get_status()
        self._assert(s4["control_state"] == "RUNNING", "system changed state after repeated resume")

    # --- Public entry point ---
    def run(self):
        self.run_test("01 /status schema minimal", self.test_status_schema_minimal)
        self.run_test("02 /runs sanity", self.test_runs_endpoint_sanity)
        self.run_test("03 pause/resume transitions + nonce reflection", self.test_pause_resume_transitions)
        self.run_test("04 polling load on /status", self.test_basic_polling_load)
        self.run_test("05 idempotency (practical) repeated pause/resume", self.test_idempotency_behavior_basic)

        # Runner-dependent test: convert special marker into SKIP
        name = "06 pause freezes cycle_id (runner active)"
        start = time.time()
        try:
            self.test_pause_freezes_cycle_if_runner_active()
            self.results.append(TestResult(name=name, status="PASS", duration_ms=int((time.time()-start)*1000)))
        except Exception as e:
            msg = str(e)
            if "__SKIP__" in msg:
                self.results.append(TestResult(name=name, status="SKIP", detail=msg.replace("__SKIP__", "").strip(),
                                               duration_ms=int((time.time()-start)*1000)))
            else:
                self.results.append(TestResult(name=name, status="FAIL", detail=f"{type(e).__name__}: {e}",
                                               duration_ms=int((time.time()-start)*1000)))

        return self.results

# --- CLI ---------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="http://127.0.0.1:8000", help="Base URL for dashboard API")
    ap.add_argument("--timeout", type=float, default=3.0, help="HTTP timeout (seconds)")
    ap.add_argument("--poll-rate-hz", type=float, default=5.0, help="Polling rate for /status during tests")
    ap.add_argument("--pause-freeze-seconds", type=float, default=2.0, help="How long to verify cycle_id freeze while paused")
    ap.add_argument("--report", default="", help="Write JSON report to this path")
    args = ap.parse_args()

    suite = OpsSmoke(
        base=args.base,
        timeout_s=args.timeout,
        poll_rate_hz=args.poll_rate_hz,
        pause_freeze_seconds=args.pause_freeze_seconds,
    )

    results = suite.run()

    # Print summary
    passes = sum(r.status == "PASS" for r in results)
    fails = sum(r.status == "FAIL" for r in results)
    skips = sum(r.status == "SKIP" for r in results)

    print("\nTM4 OPS SMOKE RESULTS")
    print("-" * 72)
    for r in results:
        line = f"{r.status:4}  {r.name}  ({r.duration_ms} ms)"
        print(line)
        if r.detail and r.status in ("FAIL", "SKIP"):
            print(f"      {r.detail}")
    print("-" * 72)
    print(f"PASS={passes}  FAIL={fails}  SKIP={skips}")

    # Optional report output
    if args.report:
        payload = {
            "ts_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "base": args.base,
            "summary": {"pass": passes, "fail": fails, "skip": skips},
            "results": [asdict(r) for r in results],
        }
        try:
            with open(args.report, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2)
            print(f"\nWrote report: {args.report}")
        except Exception as e:
            print(f"\nWARNING: failed to write report {args.report}: {e}")

    # Exit code
    sys.exit(1 if fails > 0 else 0)

if __name__ == "__main__":
    main()
