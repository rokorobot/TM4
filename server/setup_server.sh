#!/bin/bash
set -e

# Thinking Machine 4.0 - Server Setup Script
# This script prepares a Linux server (Ubuntu/Debian) for the TM4 Governance Service.
# It enforces the "Server Shift" architecture: separation of code and state.

echo ">>> Starting TM4 Server Setup..."

# 1. Create Users
echo "[-] Creating system users..."
# tm4: Runs the service, owns the state
if ! id "tm4" &>/dev/null; then
    sudo useradd --system --create-home --home-dir /home/tm4 --shell /usr/sbin/nologin tm4
    echo "    Created user: tm4"
else
    echo "    User tm4 already exists."
fi

# app: Read-only access (for future API/Dashboard)
if ! id "app" &>/dev/null; then
    sudo useradd --system --create-home --home-dir /home/app --shell /usr/sbin/nologin app
    echo "    Created user: app"
else
    echo "    User app already exists."
fi

# 2. Create Directory Structure
echo "[-] Creating directory structure..."

# Code Directory
sudo mkdir -p /opt/tm4

# State Directories
sudo mkdir -p /var/lib/tm4/state/genome
sudo mkdir -p /var/lib/tm4/governance/Autonomy_Tokens
sudo mkdir -p /var/lib/tm4/governance/Decisions
sudo mkdir -p /var/lib/tm4/runs

# Log Directory
sudo mkdir -p /var/log/tm4

echo "    Directories created."

# 3. Set Ownership and Permissions
echo "[-] Setting permissions..."

# tm4 owns state and logs
sudo chown -R tm4:tm4 /var/lib/tm4
sudo chown -R tm4:tm4 /var/log/tm4

# Secure permissions (750: Owner rwx, Group rx, Others none)
sudo chmod -R 750 /var/lib/tm4
sudo chmod -R 750 /var/log/tm4

# Allow 'app' user to read state (but not write)
sudo setfacl -R -m u:app:rx /var/lib/tm4/state
sudo setfacl -R -m u:app:rx /var/lib/tm4/runs

echo "    Permissions enforced."

# 4. Deployment Instructions
echo ""
echo ">>> Setup Complete. Next Steps:"
echo ""
echo "1. Clone the repository into /opt/tm4:"
echo "   sudo git clone <YOUR_REPO_URL> /opt/tm4"
echo "   sudo chown -R tm4:tm4 /opt/tm4"
echo ""
echo "2. Set up Python Virtual Environment:"
echo "   sudo -u tm4 python3 -m venv /opt/tm4/.venv"
echo "   sudo -u tm4 /opt/tm4/.venv/bin/pip install -U pip wheel"
echo "   sudo -u tm4 /opt/tm4/.venv/bin/pip install -r /opt/tm4/mvp/requirements.txt"
echo ""
echo "3. Prepare Bind Mount Points (Ensure these exist in the code repo):"
echo "   sudo -u tm4 mkdir -p /opt/tm4/mvp/runs"
echo "   sudo -u tm4 mkdir -p /opt/tm4/Governance"
echo "   sudo -u tm4 mkdir -p /opt/tm4/mvp/data/genome"
echo ""
echo "4. Install and Start Service:"
echo "   # Make wrapper executable"
echo "   sudo chmod +x /opt/tm4/server/run_tm4_governance.sh"
echo "   sudo chown tm4:tm4 /opt/tm4/server/run_tm4_governance.sh"
echo ""
echo "   # Install Service"
echo "   sudo cp /opt/tm4/server/tm4-governance.service /etc/systemd/system/"
echo "   sudo systemctl daemon-reload"
echo "   sudo systemctl enable tm4-governance"
echo "   sudo systemctl start tm4-governance

   # Install Dashboard Service
   sudo cp /opt/tm4/server/tm4-dashboard.service /etc/systemd/system/
   sudo systemctl enable tm4-dashboard
   sudo systemctl start tm4-dashboard"
echo ""
echo "5. Check Status:"
echo "   sudo systemctl status tm4-governance tm4-dashboard"
echo "   sudo journalctl -u tm4-governance -f"
