# EXP-AUT-SERVER-0002 — VPS Reproducibility Run (Sanity Check)

## Objective

Verify that the VPS deployment and TM4Server worker setup are reproducible and stable by executing a second successful governed autonomy run on the remote production infrastructure.

## Environment

- Host Provider: Hetzner
- Host OS: Ubuntu 24.04 LTS
- Execution Mode: VPS / TM4Server worker
- TM4Server Path: `/opt/tm4server`
- TM4 Core Path: `/opt/tm4-core`
- Runtime Path: `/var/lib/tm4`
- Model: `qwen2.5:3b`
- Inference Runtime: Ollama (local, CPU mode)

## Execution

### Submission Command

```bash
cd /opt/tm4server
TM4_BASE_PATH=/var/lib/tm4 /opt/tm4server/venv/bin/python -m tm4server.submit_run \
  --exp-id EXP-AUT-SERVER-0002 \
  --task sanity_check \
  --model qwen2.5:3b
```

### Result

- **Status**: `success`
- **Return Code**: `0`
- **Preflight Status**: `passed`

## Observations

- Confirmed reproducibility of the system state across identical workloads.
- TM4Server successfully handled the queue management for the second run.
- Governance boundaries remained stable.
- All evidence artifacts successfully persisted to `/var/lib/tm4/runs/EXP-AUT-SERVER-0002/`.

## Conclusion

EXP-AUT-SERVER-0002 successfully reproduces the stabilization achieved in SERVER-0001, proving that the TM4 remote worker is ready for production research workloads.
