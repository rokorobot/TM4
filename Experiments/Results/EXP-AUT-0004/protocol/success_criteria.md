## 0004 Success Criteria

1. **Evolutionary Traversal:** Given an initial population failing `fib_mod_big_n` by either exponential timeouts (naïve recursion branching) or algebraic mutation errors, the gradient should successfully select iterations that implement the provided identity math correctly.
2. **Absolute Ignition:** Selection pressure reaches a singular `100/100` state.
3. **Impeccable Contract:** Final output utilizes strictly compliant type checking boundaries (`type(n) is bool` BEFORE `isinstance(n, int)`).
4. **Execution Bound:** Model prints the result directly at the `__main__` / module boundary inside 2.0s without hallucinating infinite loops or secondary function calls.

## Quantitative Metrics

### Primary Metric: Time-to-Convergence (TTC)
**Definition:** The number of mutation generations required to produce the first solution that:
1) Scores **100/100** on the full suite, and
2) Demonstrably uses a **sub-linear / O(log n)** divide-and-conquer strategy (e.g., fast doubling or equivalent).

**Unit:** generations (integer)

**How measured:** Use the tournament engine's generation counter for the first run in which score==100.0.
If the engine does not expose a generation counter, TTC is recorded as `unknown` and EXP-AUT-0004 requires engine instrumentation in the next run.