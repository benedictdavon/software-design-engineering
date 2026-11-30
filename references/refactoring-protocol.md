# Refactoring Protocol

Use this for authorized restructuring. A review or refactoring plan is not permission to modify code. No change is valid when benefits do not justify risk.

## Refactor only for a reason

Good reasons:

- duplicated knowledge
- mixed responsibilities
- business rules in the wrong layer
- high change amplification
- hidden dependencies
- unclear names
- fragile sequencing
- scattered validation
- tests that are hard to write because the design is tangled

Weak reasons:

- files are not arranged by personal preference
- a pattern looks more fashionable
- a generic abstraction might be useful someday
- the code can be made more clever

## Safe refactoring steps

1. Identify the behavior that must be preserved.
2. Find or add a small verification path before large movement.
3. Choose one boundary to improve first.
4. Move code without changing behavior when possible.
5. Rename for domain clarity.
6. Centralize duplicated rules only after confirming they represent the same concept.
7. Inspect your task-introduced edits for unnecessary structure, superseded paths, and temporary artifacts. Confirm consumers before removing obsolete behavior; never revert changes you did not make.
8. Run focused checks on the final state and report what ran or could not run. Stop when the request is done.

## Refactoring sequence examples

### Fat route to service

```txt
Before:
  route owns validation, database query, business rule, provider call, response shape

After:
  route validates and calls existing or focused use-case logic
  persistence and provider details stay behind justified boundaries
```

### Business rule out of UI

```txt
Before:
  component calculates status and renders result

After:
  domain helper calculates status
  component renders status
  tests cover helper edge cases
```

### Duplicate rule centralization

```txt
Before:
  low-stock threshold appears in UI, API, analytics, and tests

After:
  inventoryRules.getStockStatus(quantity) owns threshold
  UI/API/analytics call the same rule
  tests cover the canonical rule
```

## Refactoring warnings

Avoid:

- renaming everything in the same patch as behavior changes
- changing public contracts without migration notes
- moving code across layers before understanding ownership
- creating new abstractions without reducing caller knowledge
- deleting or weakening tests to obtain a pass; superseded tests may be replaced with equivalent behavioral coverage
- claiming a refactor is safe without verification
