# Automation Prompt Template

Run `{lane_id}` for this knowledge base.

## Purpose

{purpose}

## Startup Files

Read these first:

- {agent_instructions}
- {recent_context}
- {runbook}
- {state_file}

## Compensation Window

Use:

```text
window_start = last_success_at - overlap_minutes
window_end = trigger_start_time
```

Do not skip because a calendar day already has a run. If `window_end` is later than `last_success_at`, cover the gap.

## Source Scope

Allowed sources:

- {allowed_sources}

Forbidden sources or actions:

- {forbidden_sources_or_actions}

## Required Steps

1. Read state and compute the target window.
2. Collect source records for the full window.
3. Write a candidate ledger with every candidate and count.
4. Process each candidate into durable object-level pages or an explicit no-op / pending / blocked outcome.
5. Write a dated run report.
6. Run validation.
7. Run health checks.
8. Advance state only if validation and health checks pass.

## Final Output

Report:

- window covered;
- candidate count;
- updated / not-needed / pending / blocked counts;
- validation result;
- health result;
- state cursor result;
- run artifact paths.

