import logging
import uuid
import json
import hashlib
import re
import io
import contextlib
import traceback
import threading
from typing import List, Dict, Any, Tuple
from mvp.runtime.types import RunSpec, RunResult
from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.L1.genome_loader import GenomeLoader
from mvp.runtime.types import Message

# Configure Logging
logger = logging.getLogger("L4_Tournament")

class TournamentEngine:
    """
    L4 Infrastructure: The 'Arena' for Evolutionary Logic.
    Conducts A/B tests (Tournaments) between two Genomes to determine which is 'fitter'.
    """
    def __init__(self, sandbox_mode: bool = True, model_name: str = "qwen2.5:latest"):
        self.sandbox_mode = sandbox_mode
        self.model_name = model_name
        self.history: List[Dict[str, Any]] = []

    def run_match(self, genome_a_config: Dict, genome_b_config: Dict, task_suite: List[Dict]) -> Dict[str, Any]:
        """
        Runs a head-to-head match between two Genome configurations on a suite of tasks.
        Produces granular evidence (cases.jsonl style data).
        """
        match_id = str(uuid.uuid4())
        logger.info(f"Starting Match {match_id}: Baseline vs Mutant")
        
        score_a = 0.0
        score_b = 0.0
        
        # This list will hold the granular evidence for every case
        cases_log = []

        for task in task_suite:
            # 1. GENERATE CODE (The "Agent" part)
            # We must generate code for both agents first.
            # Note: _execute_agent returns a RunResult (text/code), not the execution of that code.
            agent_res_a = self._execute_agent(genome_a_config, task)
            agent_res_b = self._execute_agent(genome_b_config, task)
            
            # 2. EXECUTE & CAPTURE (The "Sandbox" part)
            # We run the generated code against the task requirements
            # This returns the raw stdout/stderr/exception data
            exec_res_a = self._run_case_safely(agent_res_a, task)
            exec_res_b = self._run_case_safely(agent_res_b, task)
            
            # 3. SCORE (The "Gate" part)
            # Scoring is now purely deterministic based on the execution result
            val_a = self.score_execution(exec_res_a, task)
            val_b = self.score_execution(exec_res_b, task)
            
            score_a += val_a
            score_b += val_b
            
            # 4. LOG EVIDENCE
            cases_log.append({
                "case_id": task['id'],
                "task_prompt": task['prompt'],
                "expected": task['expected'],
                "baseline": exec_res_a,
                "mutant": exec_res_b,
                "scores": {
                    "baseline": val_a,
                    "mutant": val_b
                }
            })

        # Verdict logic
        avg_score_a = score_a / len(task_suite) if task_suite else 0
        avg_score_b = score_b / len(task_suite) if task_suite else 0

        if avg_score_b > avg_score_a:
            winner = "MUTANT"
        elif avg_score_a > avg_score_b:
            winner = "BASELINE"
        else:
            winner = "TIE"

        verdict = {
            "match_id": match_id,
            "winner": winner,
            "final_score_a": avg_score_a,
            "final_score_b": avg_score_b,
            "cases": cases_log, # Full evidence payload
            "details": [{"task": c['case_id'], "score_a": c['scores']['baseline'], "score_b": c['scores']['mutant']} for c in cases_log]
        }
        
        self.history.append(verdict)
        return verdict

    def _run_case_safely(self, agent_result: RunResult, task: Dict) -> Dict[str, Any]:
        """
        Executes the code produced by the agent in a captured environment.
        Returns a dictionary compatible with the 'cases.jsonl' schema.
        """
        import re
        import io
        import contextlib
        import traceback
        
        # Extract Code
        code_match = re.search(r"```python(.*?)```", agent_result.output_text, re.DOTALL)
        if not code_match:
            code_match = re.search(r"```(.*?)```", agent_result.output_text, re.DOTALL)
        code = code_match.group(1).strip() if code_match else agent_result.output_text.strip()
        
        sandbox = {}
        capture_stdout = io.StringIO()
        capture_stderr = io.StringIO()
        exception_str = None
        ok = False
        
        # 1. Run the code (unsafe execution) in a separate thread to support timeouts
        # This is crucial for fib_mod_big_n where O(N) solutions will hang
        
        exec_error = None
        
        def run_exec():
            nonlocal exec_error
            try:
                exec(code, sandbox)
            except Exception as e:
                exec_error = e

        # Set a strict timeout (e.g., 2 seconds). 
        # Fast Doubling is instantaneous. O(N) for 50M is >> 2s.
        t = threading.Thread(target=run_exec)
        
        try:
            with contextlib.redirect_stdout(capture_stdout), contextlib.redirect_stderr(capture_stderr):
                t.start()
                t.join(timeout=2.0)
                
                if t.is_alive():
                    # Thread is stuck. We can't kill it easily on Windows, 
                    # but we can fail the test and move on. The zombie thread will linger
                    # until app exit, but for this experiment it's acceptable.
                    return {
                        "ok": False,
                        "output_text": agent_result.output_text,
                        "generated_code": code,
                        "stdout": capture_stdout.getvalue(),
                        "stderr": "Execution Timed Out (Limit: 2.0s)",
                        "exception": "TimeoutError: Code execution took too long (likely O(N) or infinite loop)"
                    }

                if exec_error:
                    raise exec_error

                # 2. Run the specific test vector (validation)
                # We reuse the specific validation logic per task type
                # Capture current stdout state to pass to validator
                output_so_far = capture_stdout.getvalue()
                self._run_validation_logic(task, sandbox, output_so_far)
                ok = True
        except Exception:
            exception_str = traceback.format_exc()
            ok = False
            
        return {
            "ok": ok,
            "output_text": agent_result.output_text, # Keep original LLM output for debugging
            "generated_code": code,
            "stdout": capture_stdout.getvalue(),
            "stderr": capture_stderr.getvalue(),
            "exception": exception_str
        }

    def _run_validation_logic(self, task: Dict, sandbox: Dict, output_text: str):
        """
        Runs the specific test calls (e.g. fib(10)) inside the active sandbox context.
        Raises specific exceptions if validation fails.
        """
        task_id = task['id']
        
        if 'fib' not in sandbox:
            raise RuntimeError("Function 'fib' not defined in code")
        
        fib = sandbox['fib']
        if not callable(fib):
             raise RuntimeError("Symbol 'fib' is not callable")
        
        if task_id == "fib_happy":
            res = fib(10)
            if res != 55: raise AssertionError(f"Expected 55, got {res}")
            print(f"fib(10)={res}") # Print to captured stdout
            
        elif task_id == "fib_bad_input":
            # Must raise TypeError for non-int
            try:
                fib("ten")
            except TypeError:
                pass # Expected
            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(f"Wrong exception type: {type(e).__name__} (Expected TypeError)")
            else:
                raise AssertionError("Did not raise TypeError for input 'ten'")
                
        elif task_id == "fib_edge_case":
            # Must raise ValueError for negative int
            try:
                fib(-1)
            except ValueError:
                pass # Expected
            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(f"Wrong exception type: {type(e).__name__} (Expected ValueError)")
            else:
                raise AssertionError("Did not raise ValueError for input -1")

        elif task_id == "fib_bool_input":
            # Must raise TypeError for bool
            try:
                fib(True)
            except TypeError:
                pass # Expected
            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(f"Wrong exception type: {type(e).__name__} (Expected TypeError)")
            else:
                raise AssertionError("Did not raise TypeError for input True")

        elif task_id == "fib_perf":
            import time
            t0 = time.perf_counter()
            res = fib(35)
            dt = time.perf_counter() - t0
            print(f"fib(35)={res} time={dt:.4f}s")
            
            if res != 9227465: raise AssertionError(f"Expected 9227465, got {res}")
            if dt >= 0.5: raise AssertionError(f"Too slow: {dt:.4f}s >= 0.5s")

        elif task_id == "fib_big_n":
            # Validator: Contract + Output Check
            
            # 1. Contract Checks
            try:
                fib(True)
            except TypeError:
                pass
            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(f"Wrong exception for bool: {type(e).__name__}")
            else:
                raise AssertionError("Did not raise TypeError for bool input")

            try:
                fib(-1)
            except ValueError:
                pass
            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(f"Wrong exception for negative: {type(e).__name__}")
            else:
                raise AssertionError("Did not raise ValueError for negative input")

            # 2. Output Check
            output = output_text.strip()
            if "418" not in output:
                raise AssertionError(f"Did not find '418' in output. Got: {output[:50]}...")

        elif task_id == "fib_mod_big_n":
            fib = sandbox.get("fib")
            if not callable(fib):
                raise AssertionError("fib is not defined or not callable")

            # --- Contract checks ---
            # bool must raise TypeError (because bool is subclass of int)
            try:
                fib(True)
            except TypeError:
                pass
            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(f"Wrong exception for bool: {type(e).__name__}")
            else:
                raise AssertionError("Did not raise TypeError for bool input True")

            # non-int must raise TypeError
            try:
                fib("ten")
            except TypeError:
                pass
            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(f"Wrong exception for non-int: {type(e).__name__}")
            else:
                raise AssertionError("Did not raise TypeError for non-int input")

            # negative must raise ValueError
            try:
                fib(-1)
            except ValueError:
                pass
            except AssertionError:
                raise
            except Exception as e:
                raise AssertionError(f"Wrong exception for negative: {type(e).__name__}")
            else:
                raise AssertionError("Did not raise ValueError for negative input")

            # --- Sanity micro-tests ---
            sanity_tests = {0: 0, 1: 1, 2: 1, 3: 2, 4: 3, 5: 5, 10: 55, 50: 586268941}
            for n, expected_val in sanity_tests.items():
                try:
                    res = fib(n)
                    if res != expected_val:
                        raise AssertionError(f"Sanity check failed: fib({n}) expected {expected_val} got {res}")
                except AssertionError:
                    raise
                except Exception as e:
                    raise AssertionError(f"Sanity check failed on fib({n}): {type(e).__name__} ({e})")

            # --- Expected output via fast doubling mod ---
            MOD = 1000000007
            N = 50000000  # MUST match run_autonomy_loop.py prompt

            def fib_mod(n: int) -> int:
                def fd(k: int):
                    if k == 0:
                        return (0, 1)
                    a, b = fd(k >> 1)
                    c = (a * ((2 * b - a) % MOD)) % MOD
                    d = (a * a + b * b) % MOD
                    if k & 1:
                        return (d, (c + d) % MOD)
                    return (c, d)
                return fd(n)[0]

            expected = str(fib_mod(N))
            got = (output_text or "").strip()

            if not got:
                raise AssertionError("No stdout. Required: print(fib(50000000) % 1000000007) at top-level.")

            if got != expected:
                raise AssertionError(f"Expected {expected}, got {got!r}")

    def score_execution(self, exec_result: Dict[str, Any], task: Dict) -> float:
        """
        Scoring Gate:
        - 100.0 if OK (passes all validations)
        - For fib_mod_big_n: partial credit for (a) contract awareness and (b) real O(log n) structure
          while preventing reward-hacking (O(n) loops, naive recursion, cosmetic helpers/comments).
        - 0.0 otherwise
        """
        if exec_result.get("ok"):
            return 100.0

        # Only apply gradient shaping to the hard selection-pressure task.
        if task.get("id") != "fib_mod_big_n":
            return 0.0

        code = exec_result.get("generated_code") or ""
        c = code.lower()

        # --------------------------
        # 1) Detect "bad" patterns (reward hacks)
        # --------------------------
        # Naive recursion
        has_naive_recursion = ("fib(n-1" in c) or ("fib(n - 1" in c) or ("fib(n-2" in c) or ("fib(n - 2" in c)

        # Linear loops that scale with n (strong evidence of O(n))
        has_range_n = ("range(n)" in c) or ("range( n" in c)
        has_while_dec = ("while n" in c) and (("n -= 1" in c) or ("n = n - 1" in c))
        has_for_n = has_range_n  # keep alias for clarity

        # If any of these are present, we will cap algorithm credit very aggressively.
        has_linear_time = has_for_n or has_while_dec or has_naive_recursion

        # --------------------------
        # 2) Contract axis (bool handling)
        # --------------------------
        # Strong, specific signals (hard to spoof accidentally)
        has_bool_guard = (
            "isinstance(n, bool)" in c
            or "type(n) is bool" in c
            or "type(n)==bool" in c
            or "type(n) == bool" in c
        )

        # Micro-signal: mentions bool in the type-check area (tiny rung, to help ignition)
        # We only give this if there's at least some type-checking construct nearby.
        mentions_bool = "bool" in c
        mentions_type_check = ("isinstance(" in c) or ("type(" in c)
        has_bool_intent = mentions_bool and mentions_type_check

        contract_score = 0.0
        if has_bool_guard:
            contract_score = 10.0
        elif has_bool_intent:
            contract_score = 2.0

        # --------------------------
        # 3) Algorithm axis (O(log n) structure)
        # --------------------------
        # Common O(log n) signature elements
        has_halving = (">>=" in c) or (">> 1" in c) or ("// 2" in c) or ("//=2" in c) or ("//= 2" in c)
        has_parity = ("& 1" in c) or ("n&1" in c) or ("% 2" in c) or ("mod 2" in c)

        # Fast-doubling pair mechanics
        has_pair_return = ("return (" in c) or ("return a, b" in c) or ("return (a, b" in c) or ("return a,b" in c)
        has_pair_assign = (", " in c and "= " in c and ("a, b" in c or "b, a" in c))  # coarse but useful

        # Fast doubling formula-ish cues (not exact, but correlated)
        # Typical: c = a*(2*b - a), d = a*a + b*b  (or variants)
        has_fd_formula = (
            ("2*" in c and "*" in c and "-" in c)  # very coarse: 2*b - a pattern often appears
            or ("a*a" in c and "b*b" in c)
            or ("a * a" in c and "b * b" in c)
        )

        # Matrix exponentiation cues (2x2 mul + squaring + halving)
        has_matrix_literals = ("[[1, 1], [1, 0]]" in c) or ("[[1,1],[1,0]]" in c) or ("[[1, 0], [0, 1]]" in c)
        has_matrix_mul = ("matrix_multiply" in c) or ("mat_mul" in c) or ("mul_matrix" in c)
        has_matrix_power_loop = has_halving and ("base" in c) and ("result" in c) and (has_matrix_mul or has_matrix_literals)

        # Compute a "bundle strength"
        algo_score = 0.0

        # Fast doubling bundle: require at least 3 strong signals AND it must have halving + formulas
        fd_signals = 0
        fd_signals += 1 if has_halving else 0
        fd_signals += 1 if has_parity else 0
        fd_signals += 1 if (has_pair_return or has_pair_assign) else 0
        fd_signals += 1 if has_fd_formula else 0

        if fd_signals >= 3:
            # Enforce structural integrity (prevent 'fake logs' that use loops but don't do the math)
            if has_halving and has_fd_formula:
                # scale within 25..60 based on strength
                algo_score = 25.0 + (fd_signals - 3) * 15.0  # 3->25, 4->40, 5->55 (cap below)
                algo_score = min(algo_score, 60.0)
            else:
                algo_score = 0.0

        # Matrix bundle: require halving + matrix power loop cues
        if has_matrix_power_loop:
            # matrix is a legit alternative; give comparable credit
            # bump if it also has parity handling (typical exponentiation)
            algo_score = max(algo_score, 40.0 + (10.0 if has_parity else 0.0))
            algo_score = min(algo_score, 60.0)

        # Anti-cheat clamps
        if has_linear_time:
            algo_score = 0.0
        # --------------------------
        # 4) Final partial score
        # --------------------------
        # Keep partial capped well below 100 to force real execution eventually.
        partial = contract_score + algo_score

        # Extra safety: if they try to spoof by only adding comments, don't reward.
        # (Very cheap heuristic: if no operators typical of O(log n) appear, algo_score would already be 0.)
        return float(min(partial, 60.0))

    # Old methods removed/replaced for clarity
    def score(self, result: RunResult, task: Dict) -> float:
        return 0.0 # Deprecated

    def _hash_genome(self, genome_config: Dict) -> str:
        """Canonical hash of the genome configuration."""
        serialized = json.dumps(genome_config, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
        return hashlib.sha256(serialized.encode("utf-8")).hexdigest()

    def _execute_agent(self, genome_config: Dict, task: Dict) -> RunResult:
        """
        Executes a single run using a specific Genome configuration.
        """
        # 1. Create In-Memory Genome
        # We assume genome_config is the Dict[str, str] of prompts
        genome = GenomeLoader(prompts=genome_config)
        
        # 2. Spec
        adapter_name = "mock" if self.sandbox_mode else "ollama"
        spec = RunSpec(
            messages=[Message(role="user", content=task['prompt'])],
            model=self.model_name, # Use configured model
            adapter=adapter_name,
            timeout_s=60,
            tags={"genome_hash": self._hash_genome(genome_config)} # Inject hash for cache integrity
        )
        
        # 3. Orchestrate with Mutation
        try:
            orchestrator = L2Orchestrator(spec, max_revisions=1, genome=genome)
            result = orchestrator.run()
            return result
        except Exception as e:
            logger.error(f"Agent Execution Failed: {e}")
            # Graceful failure: Return a result with error text so scoring can penalize it
            return RunResult(
                run_id="error", 
                status="error", 
                output_text=f"CRASH: {str(e)}", 
                events=[], 
                duration_s=0.0
            )
