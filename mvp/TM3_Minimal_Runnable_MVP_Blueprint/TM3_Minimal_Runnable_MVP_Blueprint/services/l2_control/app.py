import os
from fastapi import FastAPI
from pydantic import BaseModel
import httpx
import psycopg

DATABASE_URL = os.environ["DATABASE_URL"]
L1_URL = os.environ["L1_URL"]
MAX_REVISIONS = int(os.environ.get("MAX_REVISIONS", "2"))

app = FastAPI(title="TM3 L2 Cognitive Control", version="0.1.0")

class ReasonRequest(BaseModel):
    task: str
    run_id: str

@app.get("/health")
def health():
    return {"ok": True, "service": "l2_control", "max_revisions": MAX_REVISIONS}

def plan(task: str) -> str:
    # Deterministic micro-planner: produces a single prompt for L1.
    return f"Answer the user task in one sentence. Task: {task}"

def critique(output: str) -> list[str]:
    # Minimal critic: flags length and obvious placeholders.
    signals = []
    if output.startswith("MOCK_RESPONSE"):
        signals.append("critic:placeholder_response")
    if len(output) > 220:
        signals.append("critic:too_long")
    if "I can't" in output or "cannot" in output.lower():
        signals.append("critic:refusal_detected")
    return signals

@app.post("/reason")
async def reason(req: ReasonRequest):
    prompt = plan(req.task)
    revision = 0
    signals = []
    l1_meta = {}
    async with httpx.AsyncClient(timeout=30) as client:
        while True:
            r = await client.post(f"{L1_URL}/execute", json={"prompt": prompt, "run_id": req.run_id})
            r.raise_for_status()
            data = r.json()
            out = data["output"]
            l1_meta = data.get("meta", {})

            signals = critique(out)

            # bounded revision loop
            if not signals or revision >= MAX_REVISIONS:
                break

            revision += 1
            # deterministic revision prompt: "shorten" only
            prompt = f"Rewrite more concise (one sentence, <= 25 words). Original: {out}"

    # Log L2 decision facts
    with psycopg.connect(DATABASE_URL) as conn:
        conn.execute(
            "INSERT INTO telemetry(run_id, layer, kind, payload) VALUES (%s, %s, %s, %s::jsonb)",
            (req.run_id, "L2", "control", '{"revision": %d, "signals": %s}' % (revision, repr(signals)))
        )
        conn.commit()

    return {
        "final_output": out,
        "signals": signals,
        "l2_meta": {"revision_count": revision},
        "l1_meta": l1_meta
    }
