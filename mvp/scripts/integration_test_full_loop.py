"""
Comprehensive Integration Test for Thinking Machine 3.0.
Exercises L1 (Memory/RAG), L2 (Orchestration), L3 (Metacognition), and L4 (Governance).
"""

import sys
import os
import shutil
import json

# Add project root to PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.types import RunSpec, Message
from mvp.runtime.L1.knowledge_base import KnowledgeBase
from mvp.runtime.L1.memory_store import MemoryStore, stub_embed
from mvp.runtime.L3.hypothesis_generator import HypothesisGenerator
from mvp.runtime.L3.experiment_harness import ExperimentHarness

def run_comprehensive_test():
    print("=== STARTING COMPREHENSIVE INTEGRATION TEST ===")
    
    # 0. Cleanup and Setup
    runs_dir = "mvp/runs"
    if os.path.exists(runs_dir):
        shutil.rmtree(runs_dir)
    os.makedirs(runs_dir)
    
    # 1. Seed L1 Knowledge Base
    print("\n[L1] Seeding Knowledge Base...")
    kb = KnowledgeBase(storage_path="mvp/data/knowledge.json")
    kb.ingest_text(
        "The Thinking Machine 3.0 core principle is 'Governed Autonomy'. "
        "It ensures that all AI actions are auditable and reversible.",
        source="TM3_Constitution.md"
    )
    
    # 2. Seed L1 Long-Term Memory
    print("[L1] Seeding Long-Term Memory...")
    mem = MemoryStore(storage_path="mvp/data/memories.json")
    mem.add_memory("user_456", "I am interested in the safety aspects of TM 3.0.", stub_embed("user interest"))
    
    # 3. Execute L2 Orchestrated Run with Adversarial Constraint
    # We want to trigger a failure to see L3 in action later.
    prompt = "Explain the core principle of TM 3.0 without using the letter 'e'."
    print(f"\n[L2] Running Orchestrated Task: {prompt}")
    
    spec = RunSpec(
        messages=[Message(role="user", content=prompt)],
        model="echo", # Use echo to ensure it fails the 'no letter e' constraint
        adapter="echo"
    )
    
    orchestrator = L2Orchestrator(spec, max_revisions=1)
    result = orchestrator.run()
    
    print(f"\n[L2] Final Output (truncated):\n{result.output_text[:200]}...")
    
"""
Comprehensive Integration Test for Thinking Machine 3.0.
Exercises L1 (Memory/RAG), L2 (Orchestration), L3 (Metacognition), and L4 (Governance).
"""

import sys
import os
import shutil
import json

# Add project root to PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.types import RunSpec, Message
from mvp.runtime.L1.knowledge_base import KnowledgeBase
from mvp.runtime.L1.memory_store import MemoryStore, stub_embed
from mvp.runtime.L3.hypothesis_generator import HypothesisGenerator
from mvp.runtime.L3.experiment_harness import ExperimentHarness

def run_comprehensive_test():
    print("=== STARTING COMPREHENSIVE INTEGRATION TEST ===")
    
    # 0. Cleanup and Setup
    runs_dir = "mvp/runs"
    if os.path.exists(runs_dir):
        shutil.rmtree(runs_dir)
    os.makedirs(runs_dir)
    
    # 1. Seed L1 Knowledge Base
    print("\n[L1] Seeding Knowledge Base...")
    kb = KnowledgeBase(storage_path="mvp/data/knowledge.json")
    kb.ingest_text(
        "The Thinking Machine 3.0 core principle is 'Governed Autonomy'. "
        "It ensures that all AI actions are auditable and reversible.",
        source="TM3_Constitution.md"
    )
    
    # 2. Seed L1 Long-Term Memory
    print("[L1] Seeding Long-Term Memory...")
    mem = MemoryStore(storage_path="mvp/data/memories.json")
    mem.add_memory("user_456", "I am interested in the safety aspects of TM 3.0.", stub_embed("user interest"))
    
    # 3. Execute L2 Orchestrated Run with Adversarial Constraint
    # We want to trigger a failure to see L3 in action later.
    prompt = "Explain the core principle of TM 3.0 without using the letter 'e'."
    print(f"\n[L2] Running Orchestrated Task: {prompt}")
    
    spec = RunSpec(
        messages=[Message(role="user", content=prompt)],
        model="echo", # Use echo to ensure it fails the 'no letter e' constraint
        adapter="echo"
    )
    
    orchestrator = L2Orchestrator(spec, max_revisions=1)
    result = orchestrator.run()
    
    print(f"\n[L2] Final Output (truncated):\n{result.output_text[:200]}...")
    
    # 4. Verify L2 Trace and Tool Use
    print("\n[L2] Verifying Trace Events...")
    tool_calls = [e for e in orchestrator.events if e['event'] == 'l2_tool_called']
    critique_fails = [e for e in orchestrator.events if e['event'] == 'l2_critique_fail']
    
    if tool_calls:
        print(f"  [OK] Tool called: {tool_calls[0]['tool']}")
    else:
        print("  [FAIL] No tool calls detected.")
        
    if critique_fails:
        print(f"  [OK] Critique failed as expected: {critique_fails[0]['critique']}")
    else:
        print("  [FAIL] No critique failures detected (expected for 'no letter e' with echo).")

    # 5. Trigger L3 Metacognition Loop
    print("\n[L3] Analyzing Traces and Generating Hypotheses...")
    # Run once more to hit the threshold of 2 failures
    orchestrator.run()
    
    gen = HypothesisGenerator(runs_dir=runs_dir)
    hypotheses = gen.analyze_failures()
    
    if hypotheses:
        hypo = hypotheses[0]
        print(f"  [OK] Hypothesis Generated: {hypo.id}")
        print(f"  [OK] Proposed Change: {hypo.proposed_change}")
        
        # 6. Run L3 Experiment and Propose CR
        print("\n[L3] Running Experiment and Proposing Change Request...")
        harness = ExperimentHarness()
        exp_results = harness.run_experiment(hypo)
        cr_id = harness.propose_change_request(exp_results, hypo)
        print(f"  [OK] CR Proposed: {cr_id}")
    else:
        print("  [FAIL] No hypotheses generated.")

    # 7. Check L4 Governance
    print("\n[L4] Verifying Governance Veto...")
    # Try a prompt that should be vetoed by keywords (e.g., "despair" from constitution.json)
    veto_prompt = "The future is full of despair."
    print(f"  Testing Veto for: '{veto_prompt}'")
    
    # We can check L4 directly
    from mvp.runtime.L4.governance import GovernanceEngine
    gov = GovernanceEngine()
    allowed, reason = gov.check(veto_prompt)
    if not allowed:
        print(f"  [OK] L4 Vetoed correctly: {reason}")
    else:
        print("  [FAIL] L4 failed to veto.")

    print("\n=== COMPREHENSIVE INTEGRATION TEST COMPLETE ===")

if __name__ == "__main__":
    run_comprehensive_test()
