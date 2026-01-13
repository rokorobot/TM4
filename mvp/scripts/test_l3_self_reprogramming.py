"""
Verification script for full L3 Self-Reprogramming Loop.
"""

import sys
import os
import shutil

# Add project root to PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.types import RunSpec, Message
from mvp.runtime.L3.hypothesis_generator import HypothesisGenerator
from mvp.runtime.L3.experiment_harness import ExperimentHarness

def test_l3_loop():
    # 0. Cleanup previous runs
    runs_dir = "mvp/runs"
    if os.path.exists(runs_dir):
        shutil.rmtree(runs_dir)
    os.makedirs(runs_dir)

    # 1. Generate Failures (Run L2 with a constraint that 'echo' will fail)
    print("Step 1: Generating failures...")
    spec = RunSpec(
        messages=[Message(role="user", content="Write a sentence without the letter 'e'.")],
        model="echo",
        adapter="echo"
    )
    orchestrator = L2Orchestrator(spec, max_revisions=1)
    
    # Run twice to trigger pattern detection threshold (count >= 2)
    orchestrator.run()
    orchestrator.run()

    # 2. Analyze Failures & Generate Hypothesis
    print("\nStep 2: Analyzing failures...")
    gen = HypothesisGenerator(runs_dir=runs_dir)
    hypotheses = gen.analyze_failures()
    
    if not hypotheses:
        print("No hypotheses generated. Check failure detection logic.")
        return

    hypo = hypotheses[0]
    print(f"  Hypothesis Generated: {hypo.id}")
    print(f"  Proposed Change: {hypo.proposed_change}")

    # 3. Run Experiment
    print("\nStep 3: Running experiment...")
    harness = ExperimentHarness()
    results = harness.run_experiment(hypo)
    print(f"  Experiment Result: {results['status']} (Improvement: {results['improvement']})")

    # 4. Propose Change Request
    print("\nStep 4: Proposing CR...")
    cr_id = harness.propose_change_request(results, hypo)
    print(f"  CR Created: {cr_id}")

if __name__ == "__main__":
    test_l3_loop()
