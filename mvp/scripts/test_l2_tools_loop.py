"""
Verification script for L2 Orchestrator with integrated L1 tools.
"""

import sys
import os

# Add project root to PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.types import RunSpec, Message
from mvp.runtime.L1.knowledge_base import KnowledgeBase

def test_l2_tools_loop():
    # 1. Seed Knowledge Base
    kb = KnowledgeBase(storage_path="mvp/data/knowledge.json")
    kb.ingest_text(
        "Thinking Machine 3.0 uses a 4-layer architecture: L1 (Execution), L2 (Reasoning), L3 (Metacognition), L4 (Governance).",
        source="TM3_Docs.md"
    )
    
    # 2. Prepare L2 Run
    prompt = "Explain the architecture of Thinking Machine 3.0."
    spec = RunSpec(
        messages=[Message(role="user", content=prompt)],
        model="echo",
        adapter="echo"
    )
    
    orchestrator = L2Orchestrator(spec, max_revisions=0)
    
    # 3. Run L2
    print(f"Running L2 task: {prompt}")
    result = orchestrator.run()
    
    # 4. Verify Events
    print("\nL2 Events:")
    for event in orchestrator.events:
        print(f"  [{event['event']}] {event.get('desc', event.get('tool', ''))}")
        if event['event'] == 'l2_tool_called':
            print(f"    Result: {event['result'][:100]}...")

    print(f"\nFinal Output:\n{result.output_text[:300]}...")

if __name__ == "__main__":
    test_l2_tools_loop()
