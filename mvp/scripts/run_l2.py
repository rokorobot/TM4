#!/usr/bin/env python3
"""
L2 Execution Runner (CLI)
Runs a prompt through the L2 Cognitive Control layer.
"""
import argparse
import sys
import json
import os

# Ensure we can import from mvp
sys.path.append(os.getcwd())

from mvp.runtime.types import RunSpec, Message
from mvp.runtime.L2.orchestrator import L2Orchestrator

def load_dotenv():
    """Manually load .env file if present."""
    env_path = os.path.join(os.getcwd(), ".env")
    if os.path.exists(env_path):
        print(f"[-] Loading environment from {env_path}")
        with open(env_path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                # Remove whitespace then quotes
                v = v.strip().strip('"').strip("'")
                os.environ[k.strip()] = v

def main():
    load_dotenv()
    parser = argparse.ArgumentParser(description="TM3 L2 Runner")
    parser.add_argument("--prompt", required=True, help="Input prompt")
    parser.add_argument("--model", default="gpt-3.5-turbo", help="Model ID")
    parser.add_argument("--adapter", default="echo", help="Runtime adapter (echo, fixed, openai, gemini, deepseek, ollama)")
    parser.add_argument("--max-revisions", type=int, default=1, help="Max revisions per step")
    parser.add_argument("--timeout", type=float, default=60.0, help="Timeout in seconds for each L1 call")
    parser.add_argument("--output-trace", help="Optional path to save L2 trace events")
    
    args = parser.parse_args()
    
    # 1. Construct RunSpec (Baseline Input)
    spec = RunSpec(
        messages=[Message(role="user", content=args.prompt)],
        model=args.model,
        adapter=args.adapter,
        timeout_s=args.timeout
    )
    
    # 2. Instantiate L2 Orchestrator
    orchestrator = L2Orchestrator(spec, max_revisions=args.max_revisions)
    
    # 3. Execute
    print(f"[-] Starting L2 Run (Adapter: {args.adapter})...")
    result = orchestrator.run()
    
    # 4. Output Result
    print("\n=== L2 Result ===")
    print(result.output_text)
    print("=================\n")
    
    # 5. Output Trace Events (if requested)
    if args.output_trace:
        with open(args.output_trace, "w") as f:
            for event in orchestrator.events:
                f.write(json.dumps(event) + "\n")
        print(f"[-] L2 Trace saved to {args.output_trace}")
    else:
        # Just print summary
        print(f"[-] Steps Executed: {len([e for e in orchestrator.events if e['event'] == 'l2_step_started'])}")

if __name__ == "__main__":
    main()
