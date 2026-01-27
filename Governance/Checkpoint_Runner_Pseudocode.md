# Minimal Checkpoint Runner (Implementation-Agnostic)

This is **pseudocode** intended to map cleanly onto AutoGen/CrewAI/LangGraph/custom.

## Core Loop

```
initialize shared_state
initialize objective (objective_version = 1)
initialize policy + budgets + tool permissions
initialize commit_log = []
initialize checkpoint_log = []

set base_interval = 7
set K = 20  # lookback window for drift signals

while not done:
    # 1) Select next actor / agent and propose an action
    proposal = L2_propose_action(shared_state, objective, policy)

    # 2) Approval gate (optional, policy-driven)
    if proposal.risk.requires_approval:
        approved = obtain_approval(proposal)   # human or L3 regulator
        if not approved:
            record_denial(proposal)
            continue

    # 3) Execute action (tool call / API / etc.)
    result = execute(proposal)

    # 4) Emit ActionCommit
    commit = build_action_commit(proposal, result, shared_state)
    append(commit_log, commit)

    # 5) Update shared_state (apply diff) OR mark conflict
    updated, conflict_info = apply_commit(shared_state, commit)

    # 6) Evaluate checkpoint triggers
    event_triggers = detect_event_triggers(commit_log, shared_state, conflict_info)
    periodic_due = is_periodic_due(commit_log, base_interval, last_checkpoint_index)

    # 7) Compute drift score (over last K commits)
    drift = compute_drift_score(commit_log[-K:], shared_state)

    # 8) Determine whether to checkpoint now
    checkpoint_now = any(event_triggers.fired) or periodic_due or drift.value >= CRITICAL_THRESHOLD

    if checkpoint_now:
        report = L3_run_checkpoint(
            shared_state=shared_state,
            commits=recent_commits_since_last_checkpoint(),
            objective=objective,
            policy=policy,
            drift=drift,
            triggers=event_triggers + [{type:"periodic", fired:periodic_due}]
        )
        append(checkpoint_log, report)

        # 9) Enforce checkpoint decision
        if report.decision.type == "CONTINUE":
            pass

        elif report.decision.type == "REPLAN":
            objective, plan = replan(objective, shared_state, report)

        elif report.decision.type == "ROLLBACK":
            n = report.decision.rollback_actions or 3
            shared_state = rollback(shared_state, commit_log, n)

        elif report.decision.type == "DEGRADE_AUTONOMY":
            tighten_permissions(policy, report)

        elif report.decision.type == "SPLIT_AND_COMPARE":
            branches = fork(shared_state, objective)
            results = run_branches(branches)
            shared_state, objective = merge(results)

        elif report.decision.type == "ESCALATE_HUMAN":
            request_human_intervention(report)
            wait_for_human_resolution()

        # 10) Adapt cadence based on drift score
        base_interval = cadence_from_drift(drift.value)

return outputs, commit_log, checkpoint_log
```

## Notes
- `L2_propose_action` may be a planner/executor, single agent, or swarm role.
- `L3_run_checkpoint` should be deterministic where possible and must emit a `CheckpointReport`.
- `apply_commit` should be transactional: commit either applies or creates an explicit conflict.
- Store full traces, but checkpoints should read **diffs + flags** for speed.
