# EXP-AUT-0004_SPEC: Identity-Constrained Evolutionary Steering

## Hypothesis
If evolution driven solely by performance/complexity filtering ($O(n)$ scale pressure) introduces infinite adversarial edge cases (algebraic hallucinations, recursive timeout branching), then enforcing strictly defined mathematical constraints ("Identity Anchors") in the prompts will deterministically guide mutated agents to the global optimal capability.

## Experimental Setup
1. **Task**: `fib_mod_big_n` 
2. **Computational Bound**: `2.0s` Hard Timeout (restricts scaling to $O(\log n)$ only).
3. **Fitness Gradient**: 
   - `0-10 pts`: Explicit bool guard `type(n) is bool`.
   - `25-60 pts`: Algorithmic structure ($O(\log n)$ scaling).
4. **Steering Anchors (The 0004 Differential)**: 
   - Strict `fd(k)` skeleton mapping required.
   - Constrained `two_b_minus_a` modulo algebra.
   - Must return `fd(n)[0]`.
5. **Given identical model, seed, mutation budget, and anchor constraints, the system must converge to a valid O(log n) fast-doubling solution within bounded generations.

   **Divergence or hallucination under identical conditions invalidates the hypothesis.

## Methodology
Instead of allowing open-ended searches for $O(\log n)$ patterns, the system restricts structural freedom while maintaining implementation capability checks. The L2 Meta-Cognitive Engine tests its prompts through a validator designed to punish structural cheating (e.g. `range(n)` clamps) and reward explicitly anchored signatures.
