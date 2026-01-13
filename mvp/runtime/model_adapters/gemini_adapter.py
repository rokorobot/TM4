import os
import requests
import json
from typing import List, Dict, Any
from ..types import Message

class GeminiAdapter:
    def __init__(self):
        self.api_key = os.environ.get("GEMINI_API_KEY")
        self.base_url = "https://generativelanguage.googleapis.com/v1beta/models"

    def generate(self, model: str, messages: List[Message], timeout_s: int = 60) -> str:
        """
        Generates a response using the Google Gemini API.
        Default model: gemini-pro
        """
        if not self.api_key:
             raise ValueError("GEMINI_API_KEY environment variable not set.")
        
        # Default fallback
        if not model or model == "default":
            model = "gemini-pro"
            
        url = f"{self.base_url}/{model}:generateContent?key={self.api_key}"
        
        headers = {
            "Content-Type": "application/json"
        }
        
        # Convert domain Message objects to Gemini 'contents' format
        # Gemini expects: { "role": "user"|"model", "parts": [{ "text": "..." }] }
        # Note: system prompts are not strictly supported in v1beta in simple Chat, 
        # but usually passed as first user message or distinct system instruction (v1beta/models/gemini-1.5-pro:generateContent supports systemInstruction)
        # For MVP, we'll flatten to user/model turns.
        
        contents = []
        for m in messages:
            role = "user" if m.role == "user" else "model"
            # If system, treat as user for now (or prepend)
            if m.role == "system":
                role = "user"
                
            contents.append({
                "role": role,
                "parts": [{"text": m.content}]
            })

        payload = {
            "contents": contents,
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 1000
            }
        }
        
        print(f"[DEBUG] Sending to Gemini: model={model}, content='{contents[0]['parts'][0]['text'][:50]}...'")
        
        try:
            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=timeout_s
            )
            
            response.raise_for_status()
            data = response.json()
            
            # extract content
            # Response structure: candidates[0].content.parts[0].text
            if "candidates" in data and len(data["candidates"]) > 0:
                 parts = data["candidates"][0]["content"]["parts"]
                 text = "".join([p["text"] for p in parts])
                 print(f"[DEBUG] Received Content ({len(text)} chars)")
                 return text
            else:
                 print(f"[DEBUG] No candidates in response: {json.dumps(data)}")
                 return ""
            
        except requests.exceptions.RequestException as e:
            error_msg = str(e)
            if hasattr(e, 'response') and e.response is not None:
                 try:
                     error_json = e.response.json()
                     error_msg = f"{e} - API Error: {json.dumps(error_json)}"
                 except:
                     pass
            raise RuntimeError(f"Gemini API Call Failed: {error_msg}")
