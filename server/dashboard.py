from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
import json
import os
from datetime import datetime

app = FastAPI(title="TM4 Governance Dashboard")

# Configuration
# We expect status.json to be available in the bind-mounted genome directory
STATUS_FILE = os.getenv("TM4_STATUS_FILE", "/opt/tm4/mvp/data/genome/status.json")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    """
    Simple HTML view of the current status.
    """
    status = _read_status()
    
    html_content = f"""
    <html>
        <head>
            <title>TM4 Governance Dashboard</title>
            <style>
                body {{ font-family: sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }}
                .status-card {{ border: 1px solid #ccc; padding: 20px; border-radius: 8px; }}
                .ok {{ color: green; }}
                .error {{ color: red; }}
                .meta {{ color: #666; font-size: 0.9em; }}
            </style>
        </head>
        <body>
            <h1>Thinking Machine 4.0 Governance</h1>
            <div class="status-card">
                <h2>System Status</h2>
                <p><strong>Last Update (UTC):</strong> {status.get('ts_utc', 'Unknown')}</p>
                <p><strong>Cycle ID:</strong> {status.get('cycle_id', 'Unknown')}</p>
                <p><strong>Consecutive Failures:</strong> <span class="{ 'error' if status.get('consecutive_failures', 0) > 0 else 'ok' }">{status.get('consecutive_failures', 0)}</span></p>
                <hr>
                <h3>Last Run</h3>
                <p><strong>Path:</strong> {status.get('last_run_path', 'N/A')}</p>
                <p><strong>Error Summary:</strong> {status.get('last_error_summary', 'None')}</p>
                <hr>
                <p class="meta"><strong>Genome Hash:</strong> {status.get('genome_hash', 'N/A')}</p>
                <p class="meta"><strong>Policy Hash:</strong> {status.get('policy_config_hash', 'N/A')}</p>
            </div>
            <p><a href="/status">View Raw JSON</a></p>
        </body>
    </html>
    """
    return html_content

@app.get("/status")
async def read_status():
    """
    Returns the raw status JSON.
    """
    return _read_status()

def _read_status():
    if not os.path.exists(STATUS_FILE):
        return {
            "ts_utc": datetime.utcnow().isoformat(),
            "error": "Status file not found. System may be starting up."
        }
    
    try:
        with open(STATUS_FILE, "r") as f:
            return json.load(f)
    except Exception as e:
        return {
            "ts_utc": datetime.utcnow().isoformat(),
            "error": f"Failed to read status file: {str(e)}"
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=os.getenv("TM4_DASH_HOST", "127.0.0.1"),
                port=int(os.getenv("TM4_DASH_PORT", "8000")))
