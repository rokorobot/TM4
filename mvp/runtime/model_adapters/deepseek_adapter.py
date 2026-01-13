import os
import requests
import json
from typing import List, Dict, Any
from ..types import Message

class DeepSeekAdapter:
    def __init__(self):
        # Allow either DEEPSEEK_API_KEY or DeepSeek_API_KEY (user's exact casing)
        self.api_key = os.environ.get("DEEPSEEK_API_KEY") or os.environ.get("DeepSeek_API_KEY")
        self.base_url = "https://api.deepseek.com"

    def generate(self, model: str, messages: List[Message], timeout_s: int = 60) -> str:
        """
        Generates a response using the DeepSeek API (OpenAI compatible).
        Default model: deepseek-chat
        """
        if not self.api_key:
             raise ValueError("DEEPSEEK_API_KEY environment variable not set.")
        
        # Default fallback
        if not model or model == "default" or "gpt" in model: # Overwrite user's 'gpt-3.5-turbo' default if they don't specify
            model = "deepseek-chat"
            
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        
        msgs_payload = [{"role": m.role, "content": m.content} for m in messages]
        
        payload = {
            "model": model,
            "messages": msgs_payload,
            "temperature": 0.7,
            "max_tokens": 1000
        }
        
        print(f"[DEBUG] Sending to DeepSeek: model={model}, content='{msgs_payload[0]['content'][:50]}...'")
        
        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
                timeout=timeout_s
            )
            
            response.raise_for_status()
            data = response.json()
            
            # extract content
            content = data["choices"][0]["message"]["content"]
            print(f"[DEBUG] Received Content ({len(content)} chars)")
            return content
            
        except requests.exceptions.RequestException as e:
            error_msg = str(e)
            if hasattr(e, 'response') and e.response is not None:
                 try:
                     error_json = e.response.json()
                     if 'error' in error_json:
                         error_msg = f"{e} - API Error: {json.dumps(error_json['error'])}"
                 except:
                     pass
            raise RuntimeError(f"DeepSeek API Call Failed: {error_msg}")
