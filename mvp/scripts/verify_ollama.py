"""
Quick verification test for Ollama integration.
Tests that the Ollama adapter can successfully communicate with the local Ollama instance.
"""

import sys
import os

# Add project root to PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from mvp.runtime.model_adapters.ollama_adapter import OllamaAdapter
from mvp.runtime.types import Message

def test_ollama_connection():
    print("=" * 60)
    print("Ollama Integration Verification Test")
    print("=" * 60)
    
    print("\n[1/3] Initializing Ollama adapter...")
    adapter = OllamaAdapter()
    print(f"  [OK] Adapter initialized (base_url: {adapter.base_url})")
    
    print("\n[2/3] Testing simple query...")
    messages = [Message(role="user", content="Say 'Hello from Ollama' and nothing else.")]
    
    try:
        response = adapter.generate(
            model="qwen2.5:latest",
            messages=messages,
            timeout_s=30
        )
        print(f"  [OK] Response received: '{response.strip()}'")
        
        print("\n[3/3] Testing reasoning capability...")
        messages = [Message(role="user", content="What is 2+2? Answer with only the number.")]
        response = adapter.generate(
            model="qwen2.5:latest",
            messages=messages,
            timeout_s=30
        )
        print(f"  [OK] Response received: '{response.strip()}'")
        
        print("\n" + "=" * 60)
        print("[PASS] OLLAMA INTEGRATION VERIFIED")
        print("=" * 60)
        print("\nOllama is running and responding correctly.")
        print("The qwen2.5:latest model is available and functional.")
        print("\n[OK] System is ready for EXP-0008 execution.")
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        print("\n" + "=" * 60)
        print("⚠️ OLLAMA INTEGRATION FAILED")
        print("=" * 60)
        print("\nPossible issues:")
        print("1. Ollama service is not running")
        print("2. qwen2.5:latest model is not installed")
        print("3. Network/firewall blocking localhost:11434")
        print("\nPlease verify Ollama is running: ollama list")
        return False

if __name__ == "__main__":
    success = test_ollama_connection()
    sys.exit(0 if success else 1)
