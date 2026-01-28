import requests
import json
import os
from typing import List, Dict, Any
from ..types import Message

class OllamaAdapter:
    def __init__(self):
        # Read base URL from env, default to localhost
        # Note: OLLAMA_BASE_URL usually comes without /api/chat, but the code expects the full endpoint or constructs it.
        # The user provided "http://localhost:11434", so we should append "/api/chat" if missing.
        base = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
        if not base.endswith("/api/chat"):
            self.endpoint = f"{base.rstrip('/')}/api/chat"
        else:
            self.endpoint = base
            
        print(f"[DEBUG] Ollama Adapter Config: BASE='{base}', ENDPOINT='{self.endpoint}'")
        self.base_url = self.endpoint

    def generate(self, model: str, messages: List[Message], timeout_s: int = 120) -> str:
        """
        Generates a response using the Local Ollama API.
        """
        # Allow env var to override default timeout (useful for CPU inference)
        env_timeout = int(os.environ.get("OLLAMA_TIMEOUT", "180"))
        if timeout_s == 120: # If default was passed, use env default
            timeout_s = env_timeout
            
        # Default fallback: Use env var or qwen2.5:3b if model is generic/missing
        default_model = os.environ.get("OLLAMA_MODEL", "qwen2.5:3b")
        
        if not model or model == "default" or "gpt" in model or "deepseek" in model or "gemini" in model:
            model = default_model
            
        # Convert domain Message objects to Ollama format
        msgs_payload = [{"role": m.role, "content": m.content} for m in messages]
        
        payload = {
            "model": model,
            "messages": msgs_payload,
            "stream": False,
            "options": {
                "temperature": 0.7
            }
        }
        
        print(f"[DEBUG] Sending to Ollama: model={model}, content='{msgs_payload[0]['content'][:50]}...'")
        
        try:
            response = requests.post(
                self.endpoint,
                json=payload,
                timeout=timeout_s
            )
            
            # Check for 404 specifically to trigger fallback
            if response.status_code == 404 and self.endpoint.endswith("/api/chat"):
                 print(f"[WARN] Ollama /api/chat 404. Falling back to /api/generate")
                 return self._generate_fallback(model, messages, timeout_s)

            response.raise_for_status()
            data = response.json()
            
            # extract content (Ollama uses .message.content)
            content = data.get("message", {}).get("content", "")
            print(f"[DEBUG] Received Content ({len(content)} chars)")
            return content
            
        except requests.exceptions.RequestException as e:
            # If connection refused or other error, we might still want to try fallback if we haven't
            raise RuntimeError(f"Ollama API Call Failed: {e}")

    def _generate_fallback(self, model: str, messages: List[Message], timeout_s: int) -> str:
        """Fallback to /api/generate if /api/chat is missing."""
        # Construct prompt from messages
        prompt = ""
        for m in messages:
            role = m.role.upper()
            prompt += f"{role}: {m.content}\n"
        prompt += "ASSISTANT: "
        
        # Base URL for generate is base without /api/chat + /api/generate
        # self.endpoint is .../api/chat
        base = self.endpoint.replace("/api/chat", "")
        generate_url = f"{base}/api/generate"
        
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0.7}
        }
        
        try:
            print(f"[DEBUG] Sending to Ollama (Fallback): {generate_url}")
            response = requests.post(generate_url, json=payload, timeout=timeout_s)
            response.raise_for_status()
            data = response.json()
            return data.get("response", "")
        except Exception as e:
            raise RuntimeError(f"Ollama Fallback Failed: {e}")
