import os
import requests
import json
from typing import List, Dict, Any
from ..types import Message

class OpenAIAdapter:
    def __init__(self):
        self.api_key = os.environ.get("OPENAI_API_KEY")
        self.base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
        
        # If no key is found, we don't error immediately, but generate() will fail if needed.
        # This allows local models (which might not need a key) to work if base_url is changed.

    def generate(self, model: str, messages: List[Message], timeout_s: int = 60) -> str:
        """
        Generates a response using the OpenAI Chat Completions API.
        """
        if not self.api_key and "api.openai.com" in self.base_url:
             raise ValueError("OPENAI_API_KEY environment variable not set.")
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}" if self.api_key else ""
        }
        
        # Convert domain Message objects to dicts
        msgs_payload = [{"role": m.role, "content": m.content} for m in messages]
        
        payload = {
            "model": model,
            "messages": msgs_payload,
            "temperature": 0.7, # Default for reasoning tasks
            "max_tokens": 1000  # Reasonable limit for MVP
        }
        
        print(f"[DEBUG] Sending to OpenAI: model={model}, content='{msgs_payload[0]['content'][:50]}...'")
        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
                timeout=timeout_s
            )
            
            response.raise_for_status()
            data = response.json()
            # print(f"[DEBUG] Raw Response: {json.dumps(data)[:200]}...")
            
            # extract content
            if "choices" in data and len(data["choices"]) > 0:
                 msg = data["choices"][0].get("message", {})
                 content = msg.get("content", "")
                 if content is None:
                     content = ""
                 print(f"[DEBUG] Received Content ({len(content)} chars)")
                 return content
            else:
                 print("[DEBUG] No choices in response")
                 return ""
            
        except requests.exceptions.RequestException as e:
            # If we get an error response, try to include it
            error_msg = str(e)
            if hasattr(e, 'response') and e.response is not None:
                 try:
                     error_json = e.response.json()
                     if 'error' in error_json:
                         error_msg = f"{e} - API Error: {json.dumps(error_json['error'])}"
                 except:
                     pass
            raise RuntimeError(f"OpenAI API Call Failed: {error_msg}")
