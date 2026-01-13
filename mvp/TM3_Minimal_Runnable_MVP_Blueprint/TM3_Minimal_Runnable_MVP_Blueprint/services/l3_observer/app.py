import os
from collections import Counter
from fastapi import FastAPI
from pydantic import BaseModel
import psycopg

DATABASE_URL = os.environ["DATABASE_URL"]

app = FastAPI(title="TM3 L3 Metacognitive Observer", version="0.1.0")

class TelemetryIn(BaseModel):
    run_id: str
    signals: list[str] = []
    raw: dict = {}

@app.get("/health")
def health():
    return {"ok": True, "service": "l3_observer"}

@app.post("/telemetry")
def ingest(t: TelemetryIn):
    # Store telemetry as evidence (no feedback loop)
    with psycopg.connect(DATABASE_URL) as conn:
        conn.execute(
            "INSERT INTO telemetry(run_id, layer, kind, payload) VALUES (%s, %s, %s, %s::jsonb)",
            (t.run_id, "L3", "observer", str({"signals": t.signals, "raw": t.raw}).replace("'", '"'))
        )
        conn.commit()
    return {"ok": True}

@app.get("/summary")
def summary(limit: int = 200):
    # Very simple pattern summary: top signals across last N runs.
    with psycopg.connect(DATABASE_URL) as conn:
        rows = conn.execute(
            "SELECT payload->>'signals' AS signals FROM telemetry WHERE layer='L3' AND kind='observer' ORDER BY id DESC LIMIT %s",
            (limit,)
        ).fetchall()

    all_sigs = []
    for (sigstr,) in rows:
        if not sigstr:
            continue
        # stored as JSON-like list string; normalize crudely for MVP
        s = sigstr.strip()
        if s.startswith("[") and s.endswith("]"):
            inner = s[1:-1].strip()
            if inner:
                parts = [p.strip().strip('"').strip("'") for p in inner.split(",")]
                all_sigs.extend([p for p in parts if p])
    counts = Counter(all_sigs)
    top = [{"signal": k, "count": v} for k, v in counts.most_common(25)]

    return {"window": limit, "top_signals": top, "note": "MVP summary only (no clustering). Replace with suite-driven analysis."}
