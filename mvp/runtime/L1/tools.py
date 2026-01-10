"""
L1 Tools Module

This module defines the high-level tools available to the system.
It wraps the low-level sandboxes into callable interfaces.
"""

from typing import Dict, Any, Optional
from .tool_sandbox import ToolSandbox

class PythonREPL:
    """
    A tool that executes Python code to solve mathematical or logic problems.
    It uses the ToolSandbox to ensure safety.
    """
    
    def __init__(self):
        self.sandbox = ToolSandbox()
        self.name = "python_repl"
        self.description = "Executes Python code to perform calculations or logic. Use this for math, list processing, or deterministic logic. The code must print the final result."
        self.usage = "python_repl(code='...')"

    def execute(self, code: str) -> str:
        """
        Executes the code and returns the output or error message.
        """
        result = self.sandbox.run_code(code)
        
        if result["success"]:
            # Prefer the result variable if available, else stdout
            if result["result"]:
                return f"Execution Successful. Result Variable: {result['result']}"
            elif result["output"]:
                 return f"Execution Successful. Output:\n{result['output']}"
            else:
                 return "Execution Successful (No output produced)."
        else:
            return f"Execution Failed. Error: {result['error']}"

class ToolRegistry:
    """
    Registry of all available L1 tools.
    """
    
    def __init__(self):
        self._tools: Dict[str, Any] = {
            "python_repl": PythonREPL()
        }

    def get_tool(self, tool_name: str) -> Optional[Any]:
        return self._tools.get(tool_name)

    def list_tools(self) -> str:
        """Returns a formatted list of tools for prompts."""
        definitions = []
        for name, tool in self._tools.items():
            definitions.append(f"- {name}: {tool.description} Usage: {tool.usage}")
        return "\n".join(definitions)
