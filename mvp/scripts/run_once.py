from __future__ import annotations

import argparse

from runtime.types import Message, RunSpec
from runtime.runner import run


def main() -> int:
    p = argparse.ArgumentParser(description="Run a single L1 trace-producing run (echo adapter).")
    p.add_argument("--model", default="stub-model", help="Model name (string only for echo adapter).")
    p.add_argument("--prompt", default="Hello TM3", help="User prompt.")
    p.add_argument("--run-id", default=None, help="Optional explicit run id.")
    p.add_argument("--adapter", default="echo", choices=["echo", "fixed"], help="Adapter to use.")

    args = p.parse_args()

    spec = RunSpec(
        model=args.model,
        adapter=args.adapter,
        run_id=args.run_id,
        messages=[
            Message(role="system", content="L1 execution: stateless, no learning."),
            Message(role="user", content=args.prompt),
        ],
        tags={"module": "runtime", "layer": "L1"},
        timeout_s=10.0,
    )

    result = run(spec)
    print(f"run_id={result.run_id}")
    print(f"status={result.status}")
    if result.status == "ok":
        print(result.output_text)
        return 0
    print(result.error)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
