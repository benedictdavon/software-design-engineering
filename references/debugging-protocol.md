# Debugging Protocol

Use this for bug fixing, production issue analysis, and root-cause investigation. Investigate without editing code when the user requests diagnosis only.

## Steps

1. Reproduce or describe the failure precisely.
2. Identify the smallest failing case.
3. Determine what changed recently.
4. Check inputs before blaming downstream logic.
5. Check data quality before blaming ranking, AI/model, or presentation logic.
6. Form one hypothesis at a time.
7. Verify with logs, tests, traces, or controlled examples.
8. Fix the verified cause within scope. Do not mask it with broad exception handling, silent defaults, speculative retries, delays, or input-specific workarounds. If cause remains uncertain, state the limitation and evidence needed.
9. Verify the original failure and add focused regression coverage where risk warrants it. Recover from expected failures where recovery is correct and observable; preserve required safeguards.

## Debugging questions

Ask:

- What exactly is wrong: output, state, performance, crash, data corruption, or UX?
- Is the failure deterministic?
- Does it occur before or after a boundary crossing?
- Is the input valid and normalized?
- Is the state stale, cached, partial, or duplicated?
- Is the bug caused by implicit sequencing?
- Did a provider, schema, environment variable, or dependency change?
- What would prove the current hypothesis wrong?

## Common root causes

- raw provider or database shapes leaked across layers
- validation happens too late or in multiple inconsistent places
- tests use fixture shapes that differ from production data
- UI and backend duplicate the same rule differently
- retry or partial failure behavior was not considered
- a prototype assumption became production behavior
- time zone, locale, or date-range logic is scattered
- async sequencing relies on timing instead of explicit state

For reporting, follow [Final reporting](final-reporting.md).
