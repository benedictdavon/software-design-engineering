# Final Reporting

Use this when preparing the final answer after planning, review, implementation, or debugging work.

## Implementation report

```txt
What changed:
  Short summary of files/modules or behavior changed.

Why this design:
  Main design reason and alternative considered if relevant.

Complexity impact:
  What was simplified, isolated, or intentionally left as-is.

Tests/checks:
  Exact commands run and results, or why they were not run.

Remaining risk:
  Known limitation or next recommended step.
```

## Planning report

```txt
Real problem:
  The bottleneck or design issue being solved.

Recommended approach:
  Concrete architecture/workflow.

Alternatives considered:
  At least one realistic alternative for non-trivial decisions.

Tradeoffs:
  Cost, risk, complexity, migration concern.

Next steps:
  Ordered implementation plan.
```

## Code review report

```txt
Summary:
  One-paragraph assessment.

Findings:
  Ordered by severity.

Suggested changes:
  Concrete edits or patches.

Tests:
  Existing tests, missing tests, commands to run.

Risk:
  What remains uncertain.
```

## Honesty rules

Do not say:

```txt
Tests pass.
Should work.
Everything is fixed.
Production-ready.
```

unless those claims are supported by performed checks.

Prefer:

```txt
I did not run the test suite.
The design reduces route-level complexity, but provider retry behavior remains untested.
The patch addresses the reproduced case; broader regression coverage should be added around date ranges.
```
