"""
Verification script for L3 Metacognition Loop.
"""
import sys
import os

# Ensure we can import from mvp
sys.path.append(os.getcwd())

from mvp.runtime.L3.hypothesis_generator import HypothesisGenerator
from mvp.runtime.L3.experiment_harness import ExperimentHarness

def main():
    print("[-] Starting L3 Loop Verification...")
    
    # 1. Initialize L3 Components
    gen = HypothesisGenerator(runs_dir="mvp/runs")
    harness = ExperimentHarness()
    
    # 2. Analyze Failures (Simulated or Real)
    print("[-] Analyzing failures...")
    hypotheses = gen.analyze_failures()
    
    if not hypotheses:
        print("[!] No hypotheses generated. (Note: Requires at least 2 identical failures in mvp/runs/)")
        # Create a dummy hypothesis for verification if none generated
        from mvp.runtime.L3.hypothesis_generator import Hypothesis
        hypotheses = [Hypothesis(
            id="HYP-TEST",
            description="Test hypothesis for verification",
            target_layer="L2",
            metric_to_improve="test_metric",
            proposed_change="test_change"
        )]
    
    for hyp in hypotheses:
        print(f"[-] Found Hypothesis: {hyp.id} - {hyp.description}")
        
        # 3. Run Experiment
        results = harness.run_experiment(hyp)
        print(f"[-] Experiment Results: {results['status']} (Improvement: {results['improvement']})")
        
        # 4. Propose CR
        if results['status'] == "success":
            cr_id = harness.propose_change_request(results)
            print(f"[-] Change Request Proposed: {cr_id}")

    print("\n[-] L3 Loop Verification Complete.")

if __name__ == "__main__":
    main()
