# EXP-AUT-0002: Selection Pressure v3 (Performance)

## Status: COMPLETE

### Objective
Induce genetic evolution by introducing a "Killer Task" (`fib_big_n`) that requires algorithmic efficiency to avoid recursion limits.

### Configuration
- **New Task**: `fib_big_n` (Calculate `fib(2000)`).
- **Constraints**: Iterative logic (recursion limit), output `len(str(res))` must be '418'.
- **Validation**: Strict contract + stdout check.

### Log
- **Run 1**: TIE (83.3 vs 83.3). Diagnosis: Validator `NameError` masked success.
- **Run 2 (Fix)**: Validator patched to pass captured output string.
- **Run 3**: TIE (100 vs 100).
    - **Analysis**: The Baseline agent (qwen2.5:3b) *already* generates iterative solutions by default for tasks requesting large N. It did not fall into the recursion trap.
    - **Conclusion**: The task `fib(2000)` filters out naive recursion but does not force O(log n) evolution, as O(n) iterative is sufficient and standard for this model size.

### Outcome
We must escalate selection pressure significantly to induce algorithmic novelty. Moving to `fib_mod_big_n` (N=50,000,000) which kills O(N) iterative approaches via timeout.
