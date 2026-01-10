"""
Debug script to investigate MATH-009 instant failure.
"""
import sys
import logging
sys.path.append(r"c:\Users\Robert\Thinking Machine 3.0")

from mvp.runtime.L2.orchestrator import L2Orchestrator
from mvp.runtime.types import RunSpec, Message

# Enable Full Logging
logging.basicConfig(level=logging.DEBUG)

def debug_math_009():
    print("=== DEBUGGING MATH-009 ===")
    prompt = "What is the area of a circle with radius 5? Use pi = 3.14 and provide only the numerical answer."
    
    spec = RunSpec(
        messages=[Message(role="user", content=prompt)],
        model="qwen2.5:latest",
        adapter="ollama",
        timeout_s=60
    )
    
    print(f"Prompt: {prompt}")
    
    try:
        orchestrator = L2Orchestrator(spec, max_revisions=2)
        result = orchestrator.run()
        print("\n=== RESULT ===")
        print(result.output_text)
        print(f"Status: {result.status}")
        
    except Exception as e:
        print(f"\nCRITICAL ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_math_009()
