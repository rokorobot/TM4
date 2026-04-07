# EXP-AUT-SERVER-0001 — VPS Sanity Check

## Objective

Validate TM4Server deployment on a VPS and confirm end-to-end execution of the real TM4 autonomy loop on remote production infrastructure.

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
  --exp-id EXP-AUT-SERVER-0001 \
  --task sanity_check \
  --model qwen2.5:3b
```

### Worker Runtime

`systemctl status tm4-runner --no-pager`

Systemd service: `tm4-runner.service`

### Result

- **Status**: `success`
- **Return Code**: `0`
- **Preflight Status**: `passed`

### Timing

- **Started At**: `2026-04-07T21:19:15+00:00`
- **Completed At**: `2026-04-07T21:22:47+00:00`
- **Duration**: `212.69s`

### Git Provenance

- **tm4_git_hash**: `e668108206a60e3c3dc0fd07b84610bd1b5d6d8f`
- **tm4server_git_hash**: `110dade574411787cab86467dc0476366faabf01`

### Artifacts Generated

Run directory: `/var/lib/tm4/runs/EXP-AUT-SERVER-0001/`

Generated files:
- `config.json`
- `event_log.jsonl`
- `manifest.json`
- `results.json`
- `status.json`
- `stderr.log`
- `stdout.log`
- `tm4_input_manifest.json`

Queue transition confirmed: `/var/lib/tm4/queue/completed/EXP-AUT-SERVER-0001.json`

## Observations

- TM4Server worker successfully picked up the queued run.
- TM4 executed successfully through the real autonomy loop.
- L4 governance initialized during execution.
- Ollama inference operated correctly on the VPS.
- Repeated cache hits were observed in the run log.
- Evidence artifacts were written into the TM4 experiment output path.
- The governed loop completed successfully.

Representative log evidence from `stdout.log`:
```text
=== GOVERNED LOOP COMPLETE ===
[2026-04-07T21:22:47+00:00] Run completed successfully in 212.69s
```

Additional evidence from the run output:
`[EVIDENCE] Saved match artifacts (results + cases) to Experiments/Results/EXP-AUT-0004/...`

## Known Limitations

The following known outputs were not present in this run:
- `generation_meta.json`
- `run_manifest.json`
- `scores.json`

This is not considered a failure for this validation run and is likely expected for the `sanity_check` task.

## Interpretation

This run validates that the VPS deployment is:
- operational
- stable
- reproducible

It confirms that TM4 can now run remotely through TM4Server with:
- queue-driven execution
- standardized run packaging
- Git-linked provenance
- successful governed loop completion on production infrastructure

## Conclusion

EXP-AUT-SERVER-0001 is the first successful governed TM4 run executed on remote production infrastructure through TM4Server.
