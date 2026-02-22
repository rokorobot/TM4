# EXP-AUT-0003: Selection Pressure v4 (Algorithmic Complexity)

## Status: COMPLETE

### Objective
Force evolutionary adaptation from O(N) linear algorithms to O(log N) algorithms (Fast Doubling / Matrix Exponentiation) using a "Fitness Cliff" task (`fib_mod_big_n`).

### Configuration
- **Task**: Calculate `fib(50,000,000) % 10^9+7`.
- **Constraint**: 2.0s Hard Execution Timeout.
- **Validation**: Strict O(log n) algorithmic clamps (Anti-Cheat). Reward fast-doubling signatures and explicit boolean guards `type(n) is bool`.

### Progress Log (What was learned)
1. **The Trap**: O(N) iterative logic consistently times out on `fib_mod_big_n`. The baseline fails.
2. **Reward Hacking**: Initial naive gradient rewarded nested helpers (`def fast_fib...`) with partial credit, allowing "comment spoofers" and O(N) code simulating O(log N) structures to advance. Fixed by clamping Algo points to 0 if linear loops `for _ in range(n)` were detected.
3. **Double-Call Timeout**: Even with a valid `O(log n)` conceptual reduction tree (like `helper(m//2)`), the agent recursively evaluated branches independently (`helper(m)[0], helper(m)[1]`), causing an $O(n)$ exponential blowup that timed out. 
4. **Algebraic Hallucination**: Small-model parameters often "guessed" Matrix or Fast-Doubling formulas incorrectly (e.g. returning `(a*2) % MOD` instead of `a * (2*b - a)`).

### Conclusion (Why we advanced to EXP-AUT-0004)
The experiment successfully proved that **scale pressure induces structural requirement gaps**. However, it also revealed a limitation in pure fitness-gradient selection: without grounding the internal dimensional identity of the math, models collapse into hallucinated algebraic permutations rather than correctly adopting $O(\log n)$ constraints.
To cleanly separate *Complexity Pressure* (0003) from *Identity Steering* (the mechanism used to guide the mutant back to valid mathematical permutations), we move to a new orthogonal axis: **EXP-AUT-0004**, where we apply Identity-Constrained Evolutionary Steering to collapse the hallucination space.
