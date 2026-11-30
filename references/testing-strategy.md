# Testing Strategy

Use this when planning tests, reviewing test coverage, or finalizing a risky change.

## Test where risk lives

Prioritize tests for:

- business rules
- data normalization
- ranking/scoring logic
- authorization and permissions
- API response contracts
- transaction behavior
- import/export scripts
- integration adapters
- regression bugs
- edge cases that could affect user trust or data integrity

## Test level selection

```txt
Unit test:
  Pure domain logic, normalization, status calculation, scoring, formatting.

Integration test:
  Service + repository behavior, database transaction behavior, API contract with real or test database.

Contract test:
  External-provider boundary, schema expectations, request/response shapes.

End-to-end test:
  Critical user flows where multiple layers must work together.
```

## Edge case checklist

Select cases that can occur at the tested boundary or represent a meaningful risk; do not generate checks or defenses for every item by default. Consider:

- empty input
- missing fields
- malformed input
- duplicate records
- unavailable entities
- invalid IDs
- permission mismatch
- zero or negative quantities
- inconsistent dates or time zones
- non-English or mixed-language text
- provider/network failure
- partial transaction failure
- stale cached data
- concurrency or double-submit behavior

## Verification report

When reporting tests, be precise:

```txt
Tests run:
  npm test -- inventoryRules.test.ts - passed

Checks not run:
  E2E tests were not run because the local database service is unavailable.

Untested risk:
  Payment-provider retry behavior still needs an integration test.
```

Never write "tests pass" unless the command actually ran and succeeded.

## Testability design hints

Prefer:

- pure functions for rules
- dependency injection at external boundaries
- explicit DTOs
- deterministic clocks/randomness in tests
- small service interfaces
- fixtures that model real data shapes

Avoid:

- hidden global state
- hardcoded current time
- hardcoded network calls in domain logic
- tests depending on unrelated UI or persistence details
- only testing the happy path

## Behavioral coverage and integrity

Test observable outcomes and invariants rather than incidental call counts or private structure unless those details are contractual. Use focused pure-function tests for domain rules and integration tests where interactions carry risk. Replace redundant implementation-coupled tests only after preserving relevant behavioral coverage.

Never weaken assertions, skip checks, or special-case test inputs to obtain a pass. Legitimate test changes include changed requirements, verified defects, flaky-test repair, and maintenance of equivalent coverage. Explain material changes. Investigate conflicting test expectations and report unresolved conflicts; do not silently reinterpret requirements. Run final checks after the last material edit.
