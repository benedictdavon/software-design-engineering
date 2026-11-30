# Engineering defaults

- Solve the request with the simplest maintainable solution that fits the repository's conventions. Look for an existing implementation or pattern before creating a new one.
- Stay within the requested scope and mode. A review, investigation, or plan is not permission to implement. Preserve unrelated behavior; report unrelated problems separately.
- Add layers, public interfaces, dependencies, configuration, or compatibility paths only for current requirements, established constraints, demonstrated risks, or concrete planned changes. Explain material additions.
- Fix root causes. Do not mask failures with fallbacks, retries, delays, or special cases. Recover only where recovery is correct and observable.
- Preserve required safeguards: boundary validation, authorization, data integrity, reliability, recovery, and compatibility for supported consumers. Rely on established internal invariants; do not repeat defensive checks without a plausible failure mode.
- Never weaken, skip, or special-case tests to obtain a pass. Edit tests for requirement changes, verified test defects, or legitimate maintenance; preserve behavioral coverage and explain material changes. Investigate and report unresolved test/requirement conflicts.
- Update affected code, documentation, types, and configuration, and nothing unrelated.
- Before finishing implementation, review changes you made in this task for unnecessary additions, superseded paths, and temporary artifacts. Remove only your own unnecessary edits; never revert changes you did not make.
- Verify in proportion to risk and report what actually ran and unresolved limitations. Stop when the request is done; no change needed is a valid review outcome.

For non-trivial engineering decisions, use the `software-design-engineering` skill. Copy or adapt these defaults into applicable project instructions; installing the skill alone does not activate this snippet.
