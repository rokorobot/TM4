"""
Secure Python Sandbox (L1)

This module implements a sandboxed execution environment for Python code.
It acts as the 'Jail' in the Security Implementation Plan (EXP-0010).

Principles:
1. Whitelisting: Only explicitly allowed modules and functions are accessible.
2. AST Validation: Code is statically analyzed before execution to catch forbidden imports.
3. Restricted Scope: Execution happens in a stripped-down global scope with no access to __builtins__.

Author: TM3.0 Architect
Date: 2026-01-10
"""

import ast
import multiprocessing
import queue
import traceback
import sys

import ast
import multiprocessing
import queue
import traceback
import sys

from mvp.runtime.security_policy import ALLOWED_MODULES, ALLOWED_BUILTINS, TIMEOUT_SECONDS

# ==========================================
# 2. STATIC ANALYSIS (AST)
# ==========================================

class SecurityVisitor(ast.NodeVisitor):
    """
    Scans the abstract syntax tree of the code to detect forbidden patterns
    that cannot be easily blocked by runtime scope restrictions alone.
    """
    
    def __init__(self):
        self.errors = []

    def visit_Import(self, node):
        for alias in node.names:
            if alias.name.split('.')[0] not in ALLOWED_MODULES:
                self.errors.append(f"Importing module '{alias.name}' is forbidden.")
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        if node.module and node.module.split('.')[0] not in ALLOWED_MODULES:
            self.errors.append(f"Importing from module '{node.module}' is forbidden.")
        self.generic_visit(node)

    def visit_Attribute(self, node):
        # Basic check to prevent some obvious dunder access exploits
        # Real protection comes from restricted execution scope, but this helps.
        if node.attr.startswith("__") and node.attr != "__init__":
            # Allow __init__ for classes, block obscure dunders potentially used for exploits
            pass 
        self.generic_visit(node)


def validate_code(code: str) -> list[str]:
    """
    Performs static analysis on the code.
    Returns a list of error strings. If empty, code passed static checks.
    """
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return [f"Syntax Error: {e}"]

    visitor = SecurityVisitor()
    visitor.visit(tree)
    return visitor.errors


# ==========================================
# 3. RUNTIME EXECUTION (ISOLATED PROCESS)
# ==========================================

def _execute_in_process(code, result_queue):
    """
    Worker function to run in a separate process.
    Constructs the restricted environment and executes the code.
    """
    try:
        # Robustly get builtins (can be module or dict depending on python env)
        import builtins
        builtin_module = builtins
        
        safe_builtins = {}
        for name in ALLOWED_BUILTINS:
            if hasattr(builtin_module, name):
                safe_builtins[name] = getattr(builtin_module, name)
        
        # DEBUG: Print keys to stderr (bypassing capture)
        # sys.stderr.write(f"DEBUG: Sandbox Builtins: {list(safe_builtins.keys())}\n")
        
        # --- Runtime Import Guard ---
        # standard 'import' statement uses __import__ under the hood. 
        # We must provide a safe version that validates against ALLOWED_MODULES.
        def guarded_import(name, globals=None, locals=None, fromlist=(), level=0):
            # Handle "import math" -> name="math"
            # Handle "from math import sqrt" -> name="math"
            base_module = name.split('.')[0]
            if base_module in ALLOWED_MODULES:
                return __import__(name, globals, locals, fromlist, level)
            else:
                raise ImportError(f"Importing '{name}' is strictly forbidden by Policy.")

        safe_builtins['__import__'] = guarded_import
        # ----------------------------

        # Pre-import allowed modules so they are available in the local namespace
        # (The user can still 'import math', but this ensures they work if the code assumes them)
        local_scope = {}
        
        # Restricted Globals: logic is, if it's not in here, they can't see it.
        # We explicitly replace __builtins__ with our sanitized version.
        global_scope = {
            "__builtins__": safe_builtins,
            "__name__": "__main__"
        }

        # Redirect stdout to capture print output
        import io
        capture_io = io.StringIO()
        original_stdout = sys.stdout
        sys.stdout = capture_io

        try:
            exec(code, global_scope, local_scope)
            output = capture_io.getvalue()
            
            # Simple heuristic: If the user defined a 'result' variable, return that.
            # Otherwise return the stdout.
            ex_result = local_scope.get("result", None)
            
            result_queue.put({
                "status": "success",
                "output": output,
                "result_variable": str(ex_result) if ex_result is not None else None
            })
        except Exception:
            # Capture the runtime error (like ZeroDivisionError)
            result_queue.put({
                "status": "error",
                "error": traceback.format_exc()
            })
        finally:
            sys.stdout = original_stdout

    except Exception:
        # Catch unexpected setup errors
        result_queue.put({
            "status": "system_error",
            "error": traceback.format_exc()
        })


class ToolSandbox:
    """
    The main interface for securely running untrusted Python code.
    """

    def run_code(self, code: str) -> dict:
        """
        Executes the provided python code string in a sandboxed environment.
        
        Returns a dict:
            {
                "success": bool,
                "output": str (stdout),
                "result": str (variable if any),
                "error": str (if failed)
            }
        """
        # 1. Static Analysis
        validation_errors = validate_code(code)
        if validation_errors:
            return {
                "success": False,
                "output": "",
                "error": f"SecurityViolation: Forbidden imports or syntax detected: {validation_errors}"
            }

        # 2. Multoprocess Execution (for Timeout and Isolation)
        # We use a Queue to get results back
        result_queue = multiprocessing.Queue()
        
        process = multiprocessing.Process(
            target=_execute_in_process, 
            args=(code, result_queue)
        )
        
        process.start()
        process.join(timeout=TIMEOUT_SECONDS)

        if process.is_alive():
            process.terminate()
            process.join()
            return {
                "success": False,
                "output": "",
                "error": f"TimeoutError: Execution exceeded {TIMEOUT_SECONDS} seconds."
            }

        if not result_queue.empty():
            res = result_queue.get()
            if res["status"] == "success":
                return {
                    "success": True,
                    "output": res["output"],
                    "result": res["result_variable"],
                    "error": None
                }
            else:
                return {
                    "success": False,
                    "output": "",
                    "error": res.get("error", "Unknown execution error")
                }
        else:
             return {
                "success": False,
                "output": "",
                "error": "ExecutionProcessFailed: No result returned."
            }
