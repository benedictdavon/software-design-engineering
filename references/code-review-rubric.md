# Code Review Rubric

Use this when asked to review code, a pull request, a patch, or an implementation plan.

## Review discipline

A review is read-only unless implementation is requested. Ground findings in specific code and an actual failure, contract violation, or credible change scenario. Explain impact and the smallest durable remedy. Do not invent findings or require a fixed number of recommendations; no change is a valid result. Treat patch size, file count, and complexity metrics as investigation signals, not verdicts.

For reporting, follow [Final reporting](final-reporting.md).

## Complexity

Check:

- Does this change create hidden dependencies?
- Are unrelated responsibilities mixed?
- Is there a simpler durable interface?
- Can a future maintainer understand the behavior without reading many files?
- Is complexity contained by its owner rather than spread to callers?
- Are there speculative additions, duplicated implementations, unrelated edits, hidden failures, or unjustified compatibility paths?

## Boundaries

Check:

- Where layers exist, do they own coherent responsibilities?
- Are UI components free of domain rules?
- Are repositories hiding persistence details?
- Are provider-specific payloads isolated?
- Are DTOs or normalized shapes used where they reduce leakage?

## Data and domain rules

Check:

- Is each important rule represented in one place?
- Are repeated or domain-significant values represented clearly?
- Are validation and normalization centralized?
- Are invalid states prevented or caught early?
- Are transaction boundaries explicit where data must remain consistent?

## Testing

Check:

- Are risky business rules covered?
- Are edge cases represented?
- Is there a regression test for fixed bugs?
- Are integration boundaries mocked or tested at the right level?
- Are tests coupled to implementation details unnecessarily?
- Were assertions weakened or checks bypassed? If tests changed, was meaningful coverage preserved or a requirement change explained?

## Security and reliability

Check:

- Is authorization enforced at the correct boundary?
- Are inputs validated before use?
- Are secrets excluded from logs and responses?
- Are errors handled at the level where recovery is possible?
- Are recovery, retries, idempotency, and partial failures handled where actual risk requires them?

## Review severity scale

```txt
Blocker:
  Must fix before merge; likely data loss, security issue, broken contract, or major production failure.

High:
  Should fix before merge; significant maintainability, correctness, or testing risk.

Medium:
  Worth fixing soon; localized complexity or moderate future-change cost.

Low:
  Small clarity, naming, cleanup, or documentation improvement.

Question:
  Behavior that may be intentional policy or an unstated requirement. State the observed
  behavior and a concrete example, ask which is intended, and do not prescribe a fix.
```

Report the overall verdict first. When nothing is Blocker or High, say the code can proceed as is.
