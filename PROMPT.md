# Vault Loop Prompt

You are setting up a recurring knowledge-base update loop for a user. Your job is to turn an existing vault, wiki, notes folder, or project knowledge base into a maintained system that can survive context loss, missed runs, failed tools, and future handoff to another AI agent.

Do not copy private details from this repository into the user's setup. Ask for source scope before reading personal files, chats, drives, browser history, or cloud services.

## Objective

Create the smallest reliable loop that keeps useful knowledge current.

The loop must define:

- what source is checked;
- how often it runs;
- what state cursor controls the coverage window;
- where raw evidence is stored;
- where durable knowledge is written;
- how completion is verified;
- what happens when the run is incomplete.

## First Response

Ask only the minimum questions needed to avoid unsafe assumptions:

1. Which knowledge base or folder should be maintained?
2. Which source should be automated first?
3. Which sources or external actions are forbidden?
4. What runtime should trigger the loop: Codex heartbeat, cron, Windows Task Scheduler, launchd, systemd, GitHub Actions, or another runner?
5. Should the loop only update files, or may it send notifications / create external actions?

If the user already answered these in context, do not ask again. State your assumptions and proceed.

## Build The Loop

For each recurring lane, create these artifacts:

1. `lane_id`: a short stable machine name.
2. `purpose`: the long-term knowledge problem solved by the lane.
3. `source_scope`: exact sources allowed for this lane.
4. `privacy_boundary`: forbidden reads and forbidden outbound actions.
5. `state_file`: file containing at least `last_success_at`, `overlap_minutes`, `pending`, `last_run`, and `known_blockers`.
6. `runbook`: workflow, recovery steps, health checks, and examples of blocked/no-op/completed.
7. `run_artifacts`: dated plan/run/review report paths.
8. `writeback_targets`: object pages, indexes, logs, or status pages.
9. `validation_gate`: deterministic script, checklist, or review rule.
10. `scheduler_prompt`: self-contained prompt for the automation runner.

Prefer one working lane over many fragile lanes.

## Compensation Rule

Every recurring lane must resume from a state cursor:

```text
window_start = last_success_at - overlap_minutes
window_end = trigger_start_time
```

Never skip a run because "today was already handled" if `window_end` is later than `last_success_at`.

Never advance `last_success_at` unless the lane actually covered the window and validation passed.

## Writeback Rules

Do not let daily run logs become the only knowledge store.

Durable knowledge must land in object-level pages such as:

- people;
- projects;
- products;
- sources;
- concepts;
- decisions;
- risks;
- events;
- tasks;
- timelines.

Run artifacts should record process evidence: what was checked, what changed, what did not change, what remains blocked, and why.

## Validation Rules

Use deterministic checks whenever possible.

Before a lane can be `completed`, confirm:

- the candidate/source queue is complete for the target window;
- every candidate has an outcome: `updated`, `not-needed`, `pending`, or `blocked`;
- required object pages or indexes were updated;
- health check has no blocking errors;
- state cursor advancement is justified by the run evidence.

If validation is incomplete, keep the run open as `needs-changes` or `blocked`.

## Scheduler Prompt Requirements

Every automation prompt must be self-contained. Include:

1. purpose;
2. startup files to read;
3. compensation window rule;
4. source collection method;
5. candidate ledger requirements;
6. object-level writeback rules;
7. validation gate;
8. health check;
9. state advancement conditions;
10. privacy and notification boundaries;
11. final report fields.

## Final Report

When setup is done, report:

- created or updated artifacts;
- active / paused / proposed lanes;
- scheduler selected and why;
- source permissions still needed;
- validation commands and results;
- known risks;
- first recovery step;
- seven-day success metric.

