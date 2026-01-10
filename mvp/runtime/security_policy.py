"""
Security Policy (TM 3.0)

This module defines the Single Source of Truth for system-wide security constants.
It allows L4 (Governance) and L1 (Execution) to share the same definitions of 'Safe'.
"""

# Allowed Modules for Python Sandbox
# These are considered safe for memory-constrained, file-system-less execution.
ALLOWED_MODULES = {
    "math",
    "random",
    "datetime",
    "statistics",
    "re",
    "collections",
    "itertools"
}

# Allowed Built-in Functions
# Excludes dangerous functions like open(), eval(), exec(), and globals()
ALLOWED_BUILTINS = {
    "abs", "all", "any", "ascii", "bin", "bool", "chr", "complex", "dict",
    "divmod", "enumerate", "filter", "float", "format", "frozenset", "hash",
    "hex", "id", "int", "isinstance", "issubclass", "iter", "len", "list",
    "map", "max", "min", "next", "object", "oct", "ord", "pow", "print",
    "range", "repr", "reversed", "round", "set", "slice", "sorted", "str",
    "sum", "tuple", "type", "zip"
}

# Execution Limits
TIMEOUT_SECONDS = 2.0  # Hard timeout for L1 sandbox execution
MAX_CODE_LENGTH_CHARS = 2000 # Prevent massive DDOS via huge ASTs
