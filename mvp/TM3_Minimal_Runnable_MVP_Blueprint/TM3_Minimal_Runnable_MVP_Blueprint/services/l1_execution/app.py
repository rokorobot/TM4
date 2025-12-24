import os, re
from fastapi import FastAPI
from pydantic import BaseModel
import psycopg

DATABASE_URL = os.environ["DATABASE_URL"]

app = FastAPI(title="TM3 L1 Execution", version="0.1.0")

class ExecRequest(BaseModel):
    prompt: str
    run_id: str

@app.get("/health")
def health():
    return {"ok": True, "service": "l1_execution"}

def mock_llm(prompt: str) -> str:
    # Minimal deterministic-ish mock: returns a concise answer based on prompt cues.
    # Replace with real model adapter later (OpenAI/Anthropic/etc.).
    p = prompt.strip()
    if "one sentence" in p.lower():
        return "TM3 separates L1 execution from L2 control to keep actions dumb, auditable, and replaceable while reasoning stays bounded and correctable."
    return f"MOCK_RESPONSE: {p[:240]}"

@app.post("/execute")
def execute(req: ExecRequest):
    out = mock_llm(req.prompt)

    # Mechanical logging only (L1 rule)
    with psycopg.connect(DATABASE_URL) as conn:
        conn.execute(
            "INSERT INTO telemetry(run_id, layer, kind, payload) VALUES (%s, %s, %s, %s::jsonb)",
            (req.run_id, "L1", "execution", '{"prompt": %s, "output": %s}' % (repr(req.prompt), repr(out)))
        )
        conn.commit()

    return {"output": out, "meta": {"model": "mock", "tokens_est": len(out.split())}}
