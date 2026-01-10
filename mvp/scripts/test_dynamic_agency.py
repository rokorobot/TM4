import sys
import os

sys.path.append(os.getcwd())

from mvp.runtime.L2.tools import ToolExecutor

def test_agency():
    print("=== Testing XP-040: Dynamic Agency (Hands) ===")
    
    executor = ToolExecutor()
    
    # 1. Test Python REPL
    print("[-] Testing Python REPL...")
    python_args = {"code": "result = 10 * 10"}
    output = executor.execute("run_python", python_args)
    print(f"    Output: {output}")
    if "100" in output:
        print("[PASS] Python execution successful.")
    else:
        print("[FAIL] Python execution failed.")
        
    # 2. Test File I/O (Write)
    print("[-] Testing File Write...")
    write_args = {"filename": "test_agent.txt", "content": "Hello from the Machine"}
    output = executor.execute("write_file", write_args)
    print(f"    Output: {output}")
    
    # 3. Test File I/O (Read)
    read_args = {"filename": "test_agent.txt"}
    content = executor.execute("read_file", read_args)
    print(f"    Read Content: {content}")
    
    if content == "Hello from the Machine":
        print("[PASS] File I/O successful.")
    else:
        print("[FAIL] File content mismatch.")

if __name__ == "__main__":
    test_agency()
