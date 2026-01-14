# Server Deployment Preparation Walkthrough

## Overview
I have prepared the necessary files to deploy Thinking Machine 4.0 as a systemd service on a Linux server. This setup adheres to the "Server Shift" architecture, ensuring separation of code and state, proper user permissions, and automatic restarts.

## Created Artifacts

### 1. Systemd Service File
**File**: [tm4-governance.service](tm4-governance.service)

This file defines the `tm4-governance` service. Key features:
- **User**: Runs as `tm4` user.
- **ExecStart**: Uses the `run_tm4_governance.sh` wrapper script.
- **Restart**: Configured to `on-failure`. Normal cycling is handled by the wrapper script.
- **Shutdown**: `TimeoutStopSec=30`, `KillMode=mixed` to prevent hangs.
- **Hardening**: `ProtectSystem=strict`, `NoNewPrivileges=true`.
- **BindPaths**: Maps persistent state directories from `/var/lib/tm4` to the application's expected locations in `/opt/tm4`.
    - `/var/lib/tm4/runs` -> `/opt/tm4/mvp/runs`
    - `/var/lib/tm4/governance` -> `/opt/tm4/Governance`
    - `/var/lib/tm4/state/genome` -> `/opt/tm4/mvp/data/genome`

### 2. Wrapper Script
**File**: [run_tm4_governance.sh](run_tm4_governance.sh)

This script activates the Python virtual environment and starts the governance loop.
It includes:
1. **Preflight Checks**: Verifies bind mount writability and genome integrity.
2. **Daemon Loop**: Runs the autonomy loop continuously with configurable sleep and backoff.
3. **Signal Handling**: Gracefully stops on SIGTERM/SIGINT.

### 3. Server Dashboard
**File**: [dashboard.py](dashboard.py)
A minimal FastAPI application that serves the system status (read from `status.json`) via HTML and JSON.
- **Configurable**: Supports `TM4_DASH_HOST` and `TM4_DASH_PORT` env vars.

**File**: [tm4-dashboard.service](tm4-dashboard.service)
Systemd unit to run the dashboard as the read-only `app` user.
- **Reliability**: `Restart=on-failure`, `TimeoutStopSec=30`.

**Status Contract**: `status.json` is written **atomically** (write-fsync-rename) and includes a `schema_version`.

### 4. Server Setup Script
**File**: [setup_server.sh](setup_server.sh)

This script automates the server configuration:
- Creates `tm4` and `app` system users.
- Creates the directory structure in `/opt/tm4`, `/var/lib/tm4`, and `/var/log/tm4`.
- Sets strict ownership and permissions (750) to ensure security.
- Grants read-only access to the `app` user for state directories.

## Deployment Instructions (For Future Use)

When you are ready to deploy to a Linux server:

1.  **Copy Files**: Transfer `setup_server.sh` and `tm4-governance.service` to your server.
2.  **Run Setup**: Execute the setup script:
    ```bash
    chmod +x setup_server.sh
    ./setup_server.sh
    ```
3.  **Follow Output Instructions**: The script will output the remaining steps, which include:
    - Cloning your repository to `/opt/tm4`.
    - Installing Python dependencies.
    - Creating the empty bind mount directories in the repo.
    - Enabling and starting the systemd service.

## Verification
I have verified that the files are created in the root of your repository and contain the correct configurations based on your requirements.
