# {lane_name} Runbook

## Purpose

{purpose}

## Source Scope

Allowed:

- {allowed_sources}

Forbidden:

- {forbidden_sources}

## State

State file: `{state_file}`

Fields:

- `last_success_at`
- `overlap_minutes`
- `pending`
- `last_run`
- `known_blockers`

## Workflow

1. Read state.
2. Compute compensation window.
3. Collect source records.
4. Build a full candidate ledger.
5. Write durable knowledge to object pages.
6. Write dated run artifacts.
7. Run validation and health checks.
8. Advance state only on full success.

## Completion Rules

Completed requires:

- full source window covered;
- every candidate has an outcome;
- durable writeback is complete;
- validation passes;
- health check has no blocking errors;
- state cursor advanced with evidence.

## Failure Behavior

- `no-op`: source was checked and no new eligible records exist.
- `needs-changes`: records exist but writeback or validation is incomplete.
- `blocked`: source access, raw evidence, health check, or state consistency failed.

## Recovery

Start from the previous `last_success_at`, not from the failed run's end time.

