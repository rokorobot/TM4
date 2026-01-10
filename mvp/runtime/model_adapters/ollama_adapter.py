import requests
import json
from typing import List, Dict, Any
from ..types import Message

class OllamaAdapter:
    def __init__(self):
        self.base_url = "http://localhost:11434/api/chat"

    def generate(self, model: str, messages: List[Message], timeout_s: int = 120) -> str:
        """
        Generates a response using the Local Ollama API.
        """
        # Default fallback
        if not model or model == "default" or "gpt" in model or "deepseek" in model or "gemini" in model:
            model = "qwen2.5"
            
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
                self.base_url,
                json=payload,
                timeout=timeout_s
            )
            
            response.raise_for_status()
            data = response.json()
            
            # extract content (Ollama uses .message.content)
            content = data.get("message", {}).get("content", "")
            print(f"[DEBUG] Received Content ({len(content)} chars)")
            return content
            
        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"Ollama API Call Failed: {e}")
