from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import json
import os
import uuid
import re
from datetime import datetime, timezone

app = FastAPI(title="TM4 Governance Dashboard")

# Configuration
STATUS_FILE = os.getenv("TM4_STATUS_FILE", "mvp/data/genome/status.json")
CONTROL_FILE = os.path.join(os.path.dirname(STATUS_FILE), "control.json")
AUDIT_FILE = os.path.join(os.path.dirname(STATUS_FILE), "control_history.jsonl")
HISTORY_RE = re.compile(r"^status_\d{8}T\d{6}Z_cycle-\d{4}\.json$")

@app.get("/favicon.ico")
async def favicon():
    """Return 204 No Content for favicon to avoid 404 logs"""
    from fastapi import Response
    return Response(status_code=204)

@app.post("/control/{action}")
async def control_action(action: str):
    intent = None
    if action == "pause":
        intent = "PAUSE"
    elif action == "halt":
        intent = "HALT"
    elif action == "resume":
        intent = "RESUME"
    else:
        raise HTTPException(status_code=400, detail="Invalid action")
        
    try:
        now_iso = datetime.now(timezone.utc).isoformat()
        nonce = str(uuid.uuid4())
        
        # Payload
        data = {
            "intent": intent, 
            "ts_utc": now_iso,
            "nonce": nonce,
            "requested_by": "local"
        }
        
        # Atomic write to control file
        temp_file = CONTROL_FILE + ".tmp"
        with open(temp_file, "w") as f:
            json.dump(data, f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp_file, CONTROL_FILE)
        
        # Immediately publish control state to status.json (operator observability)
        try:
            # Load existing status
            if os.path.exists(STATUS_FILE):
                with open(STATUS_FILE, "r") as f:
                    status = json.load(f)
            else:
                status = {}
            
            # Update ONLY control fields (runner owns the rest)
            status["control_state"] = "PAUSED" if intent == "PAUSE" else ("HALTED" if intent == "HALT" else "RUNNING")
            status["last_intent"] = intent
            status["last_intent_nonce"] = nonce
            status["last_intent_applied_at_utc"] = now_iso
            
            # Atomic write
            temp_status = STATUS_FILE + ".tmp"
            with open(temp_status, "w") as f:
                json.dump(status, f, indent=2)
                f.flush()
                os.fsync(f.fileno())
            os.replace(temp_status, STATUS_FILE)
        except Exception as e:
            print(f"[Control] Warning: Failed to update status.json: {e}")
        
        # Audit Log (non-fatal)
        try:
            audit_entry = {
                "ts_utc": now_iso,
                "action": intent,
                "by": "local",
                "nonce": nonce
            }
            with open(AUDIT_FILE, "a") as f:
                f.write(json.dumps(audit_entry) + "\n")
        except Exception:
            pass  # Don't fail command if audit fails
            
        return {"status": "ok", "intent": intent, "nonce": nonce}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/", response_class=HTMLResponse)
async def read_root():
    status = _read_status()
    status_pretty = json.dumps(status, indent=2, ensure_ascii=False)
    
    # Stuck Detection & Time Ago
    is_stuck = False
    time_ago_str = ""
    delta = 0
    threshold = int(os.getenv("TM4_STUCK_THRESHOLD_S", "180"))
    
    last_update_str = status.get('ts_utc')
    if last_update_str:
        try:
            last_update = datetime.fromisoformat(last_update_str.replace("Z", "+00:00"))
            now = datetime.now(timezone.utc)
            delta = (now - last_update).total_seconds()
            time_ago_str = f'<br><span class="meta">({int(delta)} seconds ago)</span>'
            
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

    # CSS and JS as separate strings to avoid f-string escaping issues
    css = """
        <style>
          body { font-family: sans-serif; max-width: 1000px; margin: 0 auto; padding: 20px; }
          .status-card { border: 1px solid #ccc; padding: 20px; border-radius: 8px; margin-bottom: 20px; }
          .ok { color: green; }
          .error { color: red; }
          .meta { color: #666; font-size: 0.9em; }
          pre { background: #f6f6f6; padding: 12px; border-radius: 8px; overflow-x: auto; }
          select { padding: 8px; font-size: 16px; width: 100%; margin-bottom: 10px; }
        </style>
    """
    
    js = """
        <script>
            let controlBusy = false;
            
            async function loadRuns() {
                const selector = document.getElementById('history-selector');
                selector.innerHTML = "";
                
                const liveOpt = document.createElement('option');
                liveOpt.value = 'live';
                liveOpt.text = 'Live Status (Current)';
                selector.appendChild(liveOpt);
                
                try {
                    const response = await fetch('/runs');
                    const runs = await response.json();
                    runs.forEach(run => {
                        const opt = document.createElement('option');
                        opt.value = run;
                        opt.text = run;
                        selector.appendChild(opt);
                    });
                } catch (e) {
                    console.error("Failed to load runs", e);
                }
                
                selector.onchange = () => loadStatus(selector.value);
            }

            async function loadStatus(filename) {
                const pre = document.getElementById('json-display');
                const label = document.getElementById('view-label');
                
                let url = '/status';
                if (filename !== 'live') {
                    url = '/history/' + encodeURIComponent(filename);
                    label.innerText = 'Snapshot: ' + filename;
                } else {
                    label.innerText = 'Live Status';
                }
                
                try {
                    const response = await fetch(url);
                    const data = await response.json();
                    pre.innerText = JSON.stringify(data, null, 2);
                } catch (e) {
                    pre.innerText = 'Error loading status: ' + e;
                }
            }
            
            async function sendControl(action) {
                if (controlBusy) return;
                controlBusy = true;
                try {
                    const res = await fetch(`/control/${action}`, { method: 'POST' });
                    const data = await res.json();
                    if (!res.ok) {
                        alert("Control failed: " + (data.detail || res.statusText));
                        return;
                    }
                    alert(`OK: ${data.intent} (${data.nonce})`);
                    await loadStatus('live');
                } catch (e) {
                    console.error(e);
                    alert('Error sending command');
                } finally {
                    controlBusy = false;
                }
            }

            window.addEventListener('load', loadRuns);
        </script>
    """

    html_content = f"""
    <html>
      <head>
        <title>TM4 Governance Dashboard</title>
        {css}
        {js}
      </head>
      <body>
        <h1>Thinking Machine 4.0 Governance</h1>
        
        {stuck_banner}

        <div class="status-card" style="background: #f0f8ff; border-color: #add8e6;">
            <h3>Operator Control</h3>
            <p>Current State: <strong>{status.get('control_state', 'RUNNING')}</strong> (Last Intent: {status.get('last_intent', 'None')})</p>
            <button onclick="sendControl('pause')" style="background: #ffcc00; padding: 10px; cursor: pointer;">PAUSE</button>
            <button onclick="sendControl('resume')" style="background: #90ee90; padding: 10px; cursor: pointer;">RESUME</button>
            <button onclick="sendControl('halt')" style="background: #ff6666; padding: 10px; cursor: pointer;">HALT</button>
        </div>

        <div class="status-card">
          <h2>System Status (Live)</h2>
          <p><strong>Last Update (UTC):</strong> {status.get('ts_utc', 'Unknown')} {time_ago_str}</p>
          <p><strong>Cycle ID:</strong> {status.get('cycle_id', 'Unknown')}</p>
          <p><strong>Decision:</strong> {decision_display}</p>
          <p><strong>Consecutive Failures:</strong>
            <span class="{'error' if status.get('consecutive_failures', 0) > 0 else 'ok'}">
              {status.get('consecutive_failures', 0)}
            </span>
          </p>

          <hr>
          <h3>Last Run</h3>
          <p><strong>Path:</strong> {status.get('last_run_path') or ''}</p>
          <p><strong>Error Summary:</strong> {status.get('last_error_summary') or ''}</p>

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
    # Security check: filename must match pattern
    if "/" in filename or "\\" in filename or not HISTORY_RE.match(filename):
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
        [f for f in os.listdir(history_dir) if HISTORY_RE.match(f)],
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
