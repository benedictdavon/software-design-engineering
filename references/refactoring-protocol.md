# Refactoring Protocol

Use this when the requested work includes restructuring, simplifying, or cleaning up code.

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
7. Run tests or document which checks could not be run.
8. Report changed boundaries and remaining risk.

## Refactoring sequence examples

### Fat route to service

```txt
Before:
  route owns validation, database query, business rule, provider call, response shape

After:
  route validates and calls use-case/service
  service orchestrates workflow
  repository handles queries
  provider client hides API payload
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
- deleting tests because they are inconvenient
- claiming a refactor is safe without verification
