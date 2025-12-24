import os, uuid, json
from fastapi import FastAPI
from pydantic import BaseModel
import httpx
import psycopg

DATABASE_URL = os.environ["DATABASE_URL"]
L2_URL = os.environ["L2_URL"]
L3_URL = os.environ["L3_URL"]

app = FastAPI(title="TM3 Gateway", version="0.1.0")

class RunRequest(BaseModel):
    task: str

@app.get("/health")
def health():
    return {"ok": True, "service": "gateway"}

@app.post("/run")
async def run(req: RunRequest):
    run_id = str(uuid.uuid4())

    # Create run record
    with psycopg.connect(DATABASE_URL) as conn:
        conn.execute("INSERT INTO runs(run_id, task, status) VALUES (%s, %s, %s)",
                     (run_id, req.task, "created"))
        conn.commit()

    async with httpx.AsyncClient(timeout=30) as client:
        # Ask L2 to reason + coordinate
        resp = await client.post(f"{L2_URL}/reason", json={"task": req.task, "run_id": run_id})
        resp.raise_for_status()
        result = resp.json()

        # Send minimal telemetry to L3 (observer only, no feedback loop)
        await client.post(f"{L3_URL}/telemetry", json={
            "run_id": run_id,
            "signals": result.get("signals", []),
            "raw": {"l2": result.get("l2_meta", {}), "l1": result.get("l1_meta", {})}
        })

    # Persist final output
    with psycopg.connect(DATABASE_URL) as conn:
        conn.execute("UPDATE runs SET final_output=%s, status=%s WHERE run_id=%s",
                     (result["final_output"], "completed", run_id))
        conn.commit()

    return {"run_id": run_id, "final_output": result["final_output"], "signals": result.get("signals", [])}
