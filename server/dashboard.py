from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
import json
import os
from datetime import datetime, timezone

app = FastAPI(title="TM4 Governance Dashboard")

# Configuration
# We expect status.json to be available in the bind-mounted genome directory
STATUS_FILE = os.getenv("TM4_STATUS_FILE", "mvp/data/genome/status.json")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    status = _read_status()
    status_pretty = json.dumps(status, indent=2, ensure_ascii=False)
    
    # Stuck Detection & Time Ago
    is_stuck = False
    time_ago_str = ""
    last_update_str = status.get('ts_utc')
    if last_update_str:
        try:
            last_update = datetime.fromisoformat(last_update_str.replace("Z", "+00:00"))
            now = datetime.now(timezone.utc)
            delta = (now - last_update).total_seconds()
            time_ago_str = f'<br><span class="meta">({int(delta)} seconds ago)</span>'
            
            threshold = int(os.getenv("TM4_STUCK_THRESHOLD_S", "180"))
            if delta > threshold:
                is_stuck = True
        except Exception:
            pass

    # Decision Summary
    decision = status.get('latest_decision')
    decision_display = "N/A"
    if decision:
        d_type = decision.get('type', 'UNKNOWN')
        d_auto = decision.get('autonomy_level', 'unknown')
        decision_display = f"{d_type} &middot; <span class='meta'>autonomy: {d_auto}</span>"

    stuck_banner = ""
    if is_stuck:
        stuck_banner = f'<div class="status-card error" style="background: #ffe6e6; border-color: red;"><strong>⚠️ SYSTEM STUCK</strong>: No update for {int(delta)}s (Threshold: {threshold}s)</div><br>'

    html_content = f"""
    <html>
      <head>
        <title>TM4 Governance Dashboard</title>
        <style>
          body {{ font-family: sans-serif; max-width: 1000px; margin: 0 auto; padding: 20px; }}
          .status-card {{ border: 1px solid #ccc; padding: 20px; border-radius: 8px; margin-bottom: 20px; }}
          .ok {{ color: green; }}
          .error {{ color: red; }}
          .meta {{ color: #666; font-size: 0.9em; }}
          pre {{ background: #f6f6f6; padding: 12px; border-radius: 8px; overflow-x: auto; }}
          select {{ padding: 8px; font-size: 16px; width: 100%; margin-bottom: 10px; }}
        </style>
        <script>
            async function loadRuns() {{
                try {{
                    const response = await fetch('/runs');
                    const runs = await response.json();
                    const selector = document.getElementById('history-selector');
                    
                    // Add "Live" option
                    const liveOpt = document.createElement('option');
                    liveOpt.value = 'live';
                    liveOpt.text = 'Live Status (Current)';
                    selector.appendChild(liveOpt);
                    
                    runs.forEach(run => {{
                        const opt = document.createElement('option');
                        opt.value = run;
                        opt.text = run;
                        selector.appendChild(opt);
                    }});
                }} catch (e) {{
                    console.error("Failed to load runs", e);
                }}
            }}

            async function loadStatus(filename) {{
                const pre = document.getElementById('json-display');
                const label = document.getElementById('view-label');
                
                if (filename === 'live') {{
                    label.innerText = 'Live Status';
                    const response = await fetch('/status');
                    const data = await response.json();
                    pre.innerText = JSON.stringify(data, null, 2);
                }} else {{
                    label.innerText = 'Snapshot: ' + filename;
                    const response = await fetch('/history/' + filename);
                    const data = await response.json();
                    pre.innerText = JSON.stringify(data, null, 2);
                }}
            }}

            window.onload = function() {{
                loadRuns();
                document.getElementById('history-selector').addEventListener('change', (e) => {{
                    loadStatus(e.target.value);
                }});
            }};
        </script>
      </head>
      <body>
        <h1>Thinking Machine 4.0 Governance</h1>
        
        {stuck_banner}

        <div class="status-card">
          <h2>System Status (Live)</h2>
          <p><strong>Last Update (UTC):</strong> {status.get('ts_utc', 'Unknown')} {time_ago_str}</p>
          <p><strong>Cycle ID:</strong> {status.get('cycle_id', 'Unknown')}</p>
          <p><strong>Decision:</strong> {decision_display}</p>
          <p><strong>Consecutive Failures:</strong>
            <span class="{ 'error' if status.get('consecutive_failures', 0) > 0 else 'ok' }">
              {status.get('consecutive_failures', 0)}
            </span>
          </p>

          <hr>
          <h3>Last Run</h3>
          <p><strong>Path:</strong> {status.get('last_run_path', 'N/A')}</p>
          <p><strong>Error Summary:</strong> {status.get('last_error_summary', 'None')}</p>

          <hr>
          <p class="meta"><strong>Genome Hash:</strong> <code>{status.get('genome_hash', 'N/A')}</code></p>
          <p class="meta"><strong>Policy Hash:</strong> <code>{status.get('policy_config_hash', 'N/A')}</code></p>
        </div>

        <div class="status-card">
            <h3>History Explorer</h3>
            <select id="history-selector">
                <!-- Populated by JS -->
            </select>
            
            <h4 id="view-label">Live Status</h4>
            <pre id="json-display">{status_pretty}</pre>
        </div>

        <p><a href="/status">View Raw JSON</a></p>
      </body>
    </html>
    """
    return html_content

@app.get("/history/{filename}")
async def read_history(filename: str):
    """Reads a specific history file."""
    # Security check: filename must be simple
    if "/" in filename or "\\" in filename or not filename.startswith("status_") or not filename.endswith(".json"):
        raise HTTPException(status_code=400, detail="Invalid filename")
        
    history_dir = os.path.join(os.path.dirname(STATUS_FILE), "status_history")
    file_path = os.path.join(history_dir, filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
        
    with open(file_path, "r") as f:
        return json.load(f)

@app.get("/runs")
async def list_runs():
    """Returns a list of available history snapshots."""
    history_dir = os.path.join(os.path.dirname(STATUS_FILE), "status_history")
    if not os.path.exists(history_dir):
        return []
    
    files = sorted(
        [f for f in os.listdir(history_dir) if f.startswith("status_") and f.endswith(".json")],
        reverse=True
    )
    return files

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
