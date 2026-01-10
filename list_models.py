import os
import requests
import json

def list_models():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("GEMINI_API_KEY not found.")
        return

    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
    response = requests.get(url)
    
    if response.status_code == 200:
        models = response.json().get("models", [])
        for m in models:
            if "generateContent" in m.get("supportedGenerationMethods", []):
                print(f"Name: {m['name']} ({m['displayName']})")
    else:
        print(f"Error: {response.text}")

if __name__ == "__main__":
    # Load .env manually
    if os.path.exists(".env"):
        with open(".env", "r") as f:
            for line in f:
                if "GEMINI_API_KEY" in line:
                    k, v = line.strip().split("=", 1)
                    os.environ[k.strip()] = v.strip().strip('"')
    
    list_models()
