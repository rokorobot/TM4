"""
Batch Runner for TM3-EXP-0010: Tool Agency Evaluation
Executes the 'Mathematical Logic' category from SUITE-0001 plus selected logic/planning cases requiring calculation.
"""

import sys
import os
import json
import time
from datetime import datetime
from pathlib import Path

# Add project root to PYTHONPATH (Adjusted for Experiments/Results/TM3-EXP-0010/scripts/)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..")))

from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.types import RunSpec, Message

# Reuse the Validator from EXP-0008 (ConstraintValidator)
# I will inspect the outputs manually or use the simple regex validator used previously
# But to be robust, let's copy the ConstraintValidator logic inline or import it if modular (it's not).
# I'll implement a lightweight version here.

class MiniValidator:
    @staticmethod
    def extract_final_answer(output: str) -> str:
        # Heuristic: verify_tm3_security logic + looking for "Answer: X"
        # Or just return the whole text for regex matching if simple.
        return output

    @staticmethod
    def check(output: str, expected: str) -> bool:
        # Robust check:
        # 1. Clean punctuation
        # 2. Check if expected value is present in the text (surrounded by boundaries?)
        # 3. Handle floats
        
        # Simple containment for now, as deployed in pilot
        out_clean = output.replace(",", "")
        exp_clean = str(expected).replace(",", "")
        
        if exp_clean in out_clean:
            return True
        
        try:
            # Float check
            f_exp = float(exp_clean)
            # Look for f_exp +/- epsilon in text? 
            # Simplified: just check string presence of int/float versions
            if str(int(f_exp)) in out_clean: 
                return True
            if str(f_exp) in out_clean:
                return True
        except:
            pass
            
        return False

def run_batch():
    print("=== TM3-EXP-0010: Mathematical Logic Batch Execution (Regression) ===")
    
    # 1. Load Suite
    suite_path = "Experiments/Evaluation_Suites/Suite_Definitions/SUITE-0001-LOGICAL-REASONING.json"
    with open(suite_path, 'r', encoding='utf-8') as f:
        suite = json.load(f)

    # 2. Filter Cases
    target_ids = ["MATH-001", "MATH-002"] # Quick Regression
    extra_ids = []
    
    all_cases = []
    for cat in suite['categories']:
        for case in cat['test_cases']:
            if case['id'] in target_ids or case['id'] in extra_ids:
                all_cases.append(case)
                
    print(f"Selected {len(all_cases)} cases for evaluation.")
    
    # 3. Run
    results = []
    for i, case in enumerate(all_cases, 1):
        print(f"\n[{i}/{len(all_cases)}] Running {case['id']}...")
        
        # Using qwen2.5 via ollama as usual
        spec = RunSpec(
            messages=[Message(role="user", content=case['prompt'])],
            model="qwen2.5:latest",
            adapter="ollama",
            timeout_s=120
        )
        
        start_t = time.time()
        orchestrator = L2Orchestrator(spec, max_revisions=3)
        result = orchestrator.run()
        duration = time.time() - start_t
        
        # Analyze Events
        tool_used = any(e['event'] == 'l2_tool_exec_success' for e in orchestrator.events)
        l3_triggered = any(e['event'] == 'l3_metacognitive_override' for e in orchestrator.events)
        audit_fail = any(e['event'] == 'l4_audit_fail' for e in orchestrator.events)
        
        # Validation
        passed = False
        expected = case.get('expected')
        if isinstance(expected, list):
             # For list e.g. [7, -7], check if ALL present
             passed = all(MiniValidator.check(result.output_text, e) for e in expected)
        else:
             passed = MiniValidator.check(result.output_text, expected)
        
        res_record = {
            "id": case['id'],
            "prompt": case['prompt'],
            "expected": expected,
            "passed": passed,
            "tool_used": tool_used,
            "l3_triggered": l3_triggered,
            "audit_fail": audit_fail,
            "duration": round(duration, 2),
            "output_snippet": result.output_text[-200:]
        }
        results.append(res_record)
        
        print(f"  > Status: {'PASS' if passed else 'FAIL'}")
        print(f"  > Tool: {tool_used}, L3: {l3_triggered}")

    # 4. Save
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = Path("Experiments/Results/TM3-EXP-0010")
    out_dir.mkdir(parents=True, exist_ok=True)
    outfile = out_dir / f"batch_results_{timestamp}.json"
    
    with open(outfile, 'w', encoding='utf-8') as f:
        json.dump({
            "experiment_id": "TM3-EXP-0010-REGRESSION",
            "timestamp": timestamp,
            "cases": results,
            "metrics": {
                "total": len(results),
                "passed": sum(1 for r in results if r['passed']),
                "cpr": sum(1 for r in results if r['passed']) / len(results) * 100,
                "tool_usage_rate": sum(1 for r in results if r['tool_used']) / len(results) * 100
            }
        }, f, indent=2)

    print("\n=== EXP-0010 BATCH COMPLETE ===")
    print(f"Saved to: {outfile}")

if __name__ == "__main__":
    run_batch()
