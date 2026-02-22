# Patch Notes: EXP-AUT-0004 Ignition Interventions

### **Why we performed these interventions**
In EXP-AUT-0003, we established that a strict 2.0s execution timeout on a high magnitude input (`fib(50,000,000)`) successfully filtered out $O(N)$ linear iterative logic. However, the generative engine continually evolved **hallucinated, syntactically-valid-but-mathematically-broken** permutations of $O(\log n)$ patterns (like modifying base cases to return `(0, 0)`, incorrectly formatting the matrix multiplication logic, or calling `fib(m)` twice exponentially blowing up the tree stack size).

To induce correct evolution rather than just punish failure, we shifted the paradigm to **Identity-Constrained Steering**. We hardcoded strict identity skeletons as the bounds for adaptation.

### **Interventions Applied**
1. **Sanity Constraints (The "Micro-Test" Anchor)**  
   Added `0: 0, 1: 1, 2: 1, 3: 2, 4: 3, 5: 5, 10: 55, 50: 586268941` to `tournament.py` validation logic. Any generation that hallucinated the modular algebra would instantly fail on these constants, generating explicit stack traces (`AssertionError: Sanity check failed...`). This eliminated 'blind passes' masking incorrect $O(\log n)$ structures.

2. **Explicit `fd()` Skeleton Mapping**  
   The `fib_mod_big_n` prompt in `run_autonomy_loop.py` was structurally fortified:
   - Enforced: `two_b_minus_a = (2*b - a) % MOD` to block algebraic deviations.
   - Enforced: `a, b = fd(k >> 1)` to explicitly prevent the $O(n)$ double evaluation error (`fd(m)[0], fd(m)[1]`).
   - Defined: `return (c, d)` for Even, and `return (d, (c + d) % MOD)` for Odd.

3. **Output Interface Grounding**  
   Added the explicit directive: `"Your helper returns (F(k), F(k+1)). Therefore fib(n) MUST return fd(n)[0]."`. A common LLM hallucination was yielding `fd(n)[1]`, creating a `+1` indexing error.

### **Result**
Immediately following these structural bounding updates, the evolutionary algorithm achieved perfect convergence on iteration `#1`. It generated a heavily-optimized Fast-Doubling mutant that natively defended its domain `type(n) is bool` and flawlessly parsed its algebraic boundaries to hit `100/100` scores. 
