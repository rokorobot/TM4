# Status Contract v1

This document defines the human semantics for each field in `status.json`.

## Core Fields

### `status_version` (integer)
Schema version. Currently `1`. Increment on breaking changes.

### `ts_utc` (string, ISO 8601)
Timestamp of last status update. Used for stuck detection.

### `cycle_id` (integer)
Current execution cycle number. Increments with each loop iteration.

## Operator Control

### `operator_intent` (string | null)
**Deprecated.** Use `last_intent` instead. Kept for backward compatibility.

### `control_state` (string)
Current execution state: `"RUNNING"`, `"PAUSED"`, or `"HALTED"`.

### `last_intent` (string | null)
Last operator command received: `"PAUSE"`, `"HALT"`, `"RESUME"`, or `null`.

### `last_intent_nonce` (string | null)
Unique identifier for the last operator command. Used for idempotency.

### `last_intent_applied_at_utc` (string | null, ISO 8601)
Timestamp when the last intent was applied by the runner.

## Error Tracking

### `consecutive_failures` (integer)
Number of consecutive failed cycles. Resets to `0` on success.

### `last_error_summary` (string | null)
Human-readable summary of the most recent error.

### `last_error_ts_utc` (string | null, ISO 8601)
Timestamp of the most recent error.

### `last_ok_ts_utc` (string | null, ISO 8601)
Timestamp of the most recent successful cycle.

### `last_run_path` (string | null)
Path to the last execution artifact (if applicable).

## State Integrity

### `genome_hash` (string)
SHA256 hash of the current shared state. Used for state chain verification.

### `policy_config_hash` (string)
SHA256 hash of the current policy configuration.

## Governance

### `latest_decision` (object | null)
Most recent checkpoint decision. Contains:
- `type` (string): Decision type (enum: `"CONTINUE"`, `"HALT"`, `"ROLLBACK"`, `"PAUSE"`, `"REPLAN"`, `"DEGRADE_AUTONOMY"`, `"ESCALATE_HUMAN"`, `"SPLIT_AND_COMPARE"`)
- `autonomy_level` (string): Autonomy level (enum: `"low"`, `"normal"`, `"high"`, `"restricted"`)
- `next_steps` (array of strings): Recommended next actions

### `violations` (array)
List of governance violations. Each item contains:
- `severity` (string, enum: `"low"`, `"medium"`, `"high"`, `"critical"`)
- `message` (string): Human-readable violation description
- `rule_id` (string, optional): Identifier of the violated rule

### `warnings` (array)
List of non-critical warnings. Structure is flexible.

### `recommended_operator_action` (string)
Human-readable recommendation for the operator (e.g., `"Monitor"`, `"Investigate: High Failure Rate"`).

## Metrics

### `metrics` (object)
Execution metrics:
- `commit_count` (integer): Total number of commits logged
- `checkpoint_count` (integer): Total number of checkpoints executed
- `step_count` (integer): Total number of execution steps
- `uptime_s` (number, >= 0): Runner uptime in seconds

## Operational Notes

- **Atomicity**: `status.json` is written atomically (temp file + fsync + rename).
- **History**: Each status update is also written to `status_history/status_YYYYMMDDTHHMMSSZ_cycle-NNNN.json`.
- **Retention**: History is pruned to the last 200 snapshots.
- **Stuck Detection**: Dashboard alerts if `ts_utc` is older than `TM4_STUCK_THRESHOLD_S` (default: 180s).
