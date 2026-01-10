import sys
sys.path.append(r"c:\Users\Robert\Thinking Machine 3.0")
from mvp.runtime.L1.tool_sandbox import ToolSandbox

sb = ToolSandbox()

print("--- TEST 1: Print ---")
code1 = "print('Hello World')"
res1 = sb.run_code(code1)
print(f"Result: {res1}")

print("\n--- TEST 2: Import Random ---")
code2 = "import random\nprint(random.randint(1,10))"
res2 = sb.run_code(code2)
print(f"Result: {res2}")
