# TM4 Deployment Readiness Checklist (v0.1)

This checklist validates that a TM4 runtime is deployable, observable, and recoverable
using the current systemd + bind-mounted state architecture.

---

## 0) Assumptions (baseline)
- OS: Linux with systemd (Ubuntu/Debian class)
- Code root: `/opt/tm4`
- Persistent state root: `/var/lib/tm4`
- Service user: `tm4user`
- systemd unit: `tm4-governance.service`
- Entry point: `python3 -m mvp.scripts.run_autonomy_loop`
- Autonomy loop currently runs **one cycle per process**
  (restart-driven loop via systemd)

---

## 1) Server prerequisites
- [ ] systemd present and functional
- [ ] Python 3 installed (`python3 --version`)
- [ ] `git` installed
- [ ] `sudo` available
- [ ] Outbound network access (optional, future models/deps)

---

## 2) Repository presence
- [ ] `/opt/tm4` exists
- [ ] Repo checked out at `/opt/tm4`
- [ ] `mvp/requirements.txt` exists
- [ ] `server/run_tm4_governance.sh` exists and is executable
- [ ] `server/tm4-governance.service` exists

---

## 3) Persistent state directories (must exist *before* start)

### State root
- [ ] `/var/lib/tm4` exists

### Required subdirectories
- [ ] `/var/lib/tm4/runs`
- [ ] `/var/lib/tm4/governance`
- [ ] `/var/lib/tm4/state/genome`

---

## 4) Bind mount expectations (systemd)
The following mappings must resolve at runtime:

- `/var/lib/tm4/runs` → `/opt/tm4/mvp/runs`
- `/var/lib/tm4/governance` → `/opt/tm4/Governance`
- `/var/lib/tm4/state/genome` → `/opt/tm4/mvp/data/genome`

> Note: During manual preflight (outside systemd), these may not appear as mountpoints.
> They **must** resolve correctly once the unit starts.

---

## 5) Permissions (most common failure source)
- [ ] User `tm4user` exists
- [ ] `/opt/tm4` readable by `tm4user`
- [ ] `tm4user` owns `/var/lib/tm4/**`
- [ ] All state directories writable by `tm4user`

Recommended:
```bash
sudo chown -R tm4user:tm4user /var/lib/tm4
sudo chmod -R 750 /var/lib/tm4

6) Python virtual environment

 /opt/tm4/.venv exists

 Python executable at /opt/tm4/.venv/bin/python3

 Dependencies installed from mvp/requirements.txt

7) Genome & configuration preflight

 Genome file exists:

/var/lib/tm4/state/genome/prompts.json

 Genome file readable by tm4user

 policy_config.json exists in expected location
(repo root or configured path)

⚠️ Missing genome file will cause immediate crash-loop.

8) systemd unit installation

 Unit copied to /etc/systemd/system/tm4-governance.service

 systemctl daemon-reload executed

 Service enabled:

sudo systemctl enable tm4-governance

9) Service startup validation

 Service starts without error:

sudo systemctl start tm4-governance


 Status is healthy:

sudo systemctl status tm4-governance


 Logs show one full evolution cycle:

sudo journalctl -u tm4-governance -f


Expected behavior (current design):

process starts

one evolution cycle runs

process exits cleanly

systemd restarts it

10) Crash-loop diagnostics

If repeated restarts occur:

 Inspect logs:

sudo journalctl -u tm4-governance -n 200


 Run entrypoint manually as service user:

cd /opt/tm4
sudo -u tm4user /opt/tm4/.venv/bin/python3 -m mvp.scripts.run_autonomy_loop


Most common causes:

permissions

missing genome file

missing venv

incorrect WorkingDirectory

11) Operational recommendations (v0)

 Increase restart backoff during development:

RestartSec=10

 Use ExecStartPre= with preflight_tm4.sh

 Monitor growth of /var/lib/tm4/runs

 Define log retention / pruning policy

12) Rollback safety check

Because code and state are separated:

 Stopping service does not modify state

 Replacing /opt/tm4 does not erase history

 Restart resumes from existing state

Rollback procedure:

sudo systemctl stop tm4-governance
# replace /opt/tm4
sudo systemctl start tm4-governance

Status

Checklist version: v0.1

TM4 maturity: early operational / governance runtime

Suitable for: controlled server deployment, internal evolution runs
