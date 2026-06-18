# Code Review Rubric

Use this when asked to review code, a pull request, a patch, or an implementation plan.

## Review output format

```txt
Summary:
  One-paragraph assessment.

High-risk issues:
  Items that can cause bugs, security problems, data corruption, or major maintenance cost.

Maintainability issues:
  Boundary leaks, duplicated knowledge, unclear names, shallow abstractions, test gaps.

Recommended changes:
  Concrete edits ordered by impact.

Tests/checks:
  Existing coverage, missing coverage, commands to run.

Residual risk:
  What may still fail after the suggested change.
```

## Complexity

Check:

- Does this change create hidden dependencies?
- Are unrelated responsibilities mixed?
- Is there a simpler durable interface?
- Can a future maintainer understand the behavior without reading many files?
- Is the complexity pulled downward into the owning module instead of pushed to callers?

## Boundaries

Check:

- Are routes/controllers thin enough?
- Are UI components free of domain rules?
- Are repositories hiding persistence details?
- Are provider-specific payloads isolated?
- Are DTOs or normalized shapes used where they reduce leakage?

## Data and domain rules

Check:

- Is each important rule represented in one place?
- Are magic numbers named?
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

## Security and reliability

Check:

- Is authorization enforced at the correct boundary?
- Are inputs validated before use?
- Are secrets excluded from logs and responses?
- Are errors handled at the level where recovery is possible?
- Are retries, idempotency, and partial failures considered for external systems?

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
```
