# Validation Checklist

Use this checklist before marking a recurring lane as `completed`.

## Source Coverage

- [ ] State file exists and is parseable.
- [ ] `window_start` and `window_end` are recorded.
- [ ] Source collection covered the full window.
- [ ] Candidate ledger includes every eligible record.

## Writeback

- [ ] Every candidate has one outcome: `updated`, `not-needed`, `pending`, or `blocked`.
- [ ] Important facts are written to durable object pages, not only run logs.
- [ ] No-op decisions include evidence.
- [ ] Pending and blocked items include recovery steps.

## Validation

- [ ] Validation script or checklist was run.
- [ ] Health check has no blocking errors.
- [ ] State cursor was advanced only after full success.
- [ ] Final report lists window, counts, validation, health, state, and artifacts.

