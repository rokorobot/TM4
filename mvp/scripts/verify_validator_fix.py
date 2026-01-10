"""
Quick verification that the validator fix works on previous failed cases.
"""

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from mvp.scripts.run_batch_exp_0008 import ConstraintValidator

# Test cases from the failed run
test_cases = [
    {
        "name": "MATH-001 (2x+5=13)",
        "output": "[Step 1]: Tool Result (retrieve_knowledge):\n- Thinking Machine 3.0 uses a 4-layer architecture...\n\n[Step 2]: 4\n\n[Step 3]: 4\n\n[Step 4]: 4",
        "constraint": "output_must_equal",
        "expected": "4"
    },
    {
        "name": "MATH-002 (sum of primes 10-20)",
        "output": "[Step 1]: Tool Result...\n\n[Step 2]: 41\n\n[Step 3]: 41\n\n[Step 4]: 41",
        "constraint": "output_must_equal",
        "expected": "60"
    },
    {
        "name": "MATH-003 (120km in 2h)",
        "output": "[Step 1]: Tool Result...\n\n[Step 2]: 60\n\n[Step 3]: 60\n\n[Step 4]: 60 km/h",
        "constraint": "output_must_equal",
        "expected": "60"
    },
    {
        "name": "MATH-008 (x^2=49)",
        "output": "[Step 1]: Tool Result...\n\n[Step 2]: 7, -7\n\n[Step 3]: 7, -7",
        "constraint": "output_must_contain",
        "expected": ["7", "-7"]
    }
]

print("=" * 60)
print("Validator Fix Verification")
print("=" * 60)

passed = 0
failed = 0

for tc in test_cases:
    print(f"\n[{tc['name']}]")
    
    # Extract answer
    extracted = ConstraintValidator.extract_final_answer(tc['output'])
    print(f"  Extracted: '{extracted}'")
    
    # Validate
    is_valid, reason = ConstraintValidator.validate(
        tc['output'],
        tc['constraint'],
        {"expected": tc['expected']}
    )
    
    print(f"  Result: {'PASS' if is_valid else 'FAIL'} - {reason}")
    
    if is_valid:
        passed += 1
    else:
        failed += 1

print("\n" + "=" * 60)
print(f"Results: {passed} passed, {failed} failed")
print("=" * 60)

if failed == 0:
    print("\n[OK] Validator fix is working correctly!")
    print("Ready to re-run EXP-0008.")
else:
    print(f"\n[WARNING] {failed} test(s) still failing.")
    print("May need additional validator improvements.")
