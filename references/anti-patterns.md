# Anti-Patterns and Fixes

## Fat route or controller

Bad:

```txt
The route validates input, queries the database, normalizes data, computes business rules, calls an external provider, and formats the response.
```

Fix:

```txt
Route parses and validates. Service orchestrates. Repository handles persistence. Integration client hides provider details.
```

## Business logic in UI

Bad:

```txt
A component calculates inventory status, recommendation ranking, permissions, revenue, or audit rules.
```

Fix:

```txt
Move domain rules to a service, hook, selector, or shared module. UI receives display-ready data or calls clear domain helpers.
```

## Duplicated knowledge

Bad:

```txt
The same threshold, mapping, validation rule, date range, score weight, or status calculation appears in multiple files.
```

Fix:

```txt
Create one canonical module or constant. Reuse it everywhere.
```

## Information leakage

Bad:

```txt
Frontend depends on database row names. Prompt code depends on raw persistence models. Domain logic depends on provider-specific response fields.
```

Fix:

```txt
Use DTOs, normalization modules, repositories, and adapter interfaces.
```

## Shallow module

Bad:

```txt
A module has a complex interface but only forwards one call or performs a trivial operation.
```

Fix:

```txt
Inline it, or make the module deeper by moving real complexity behind the interface.
```

## Pass-through variable

Bad:

```txt
Many functions accept context/config/request objects only to pass them deeper.
```

Fix:

```txt
Move the operation closer to the data, narrow the argument, or expose a workflow-level operation.
```

## Temporal coupling

Bad:

```txt
Caller must remember: load(), normalize(), buildIndex(), then search().
```

Fix:

```txt
Expose an initialized object or one operation that enforces the sequence internally.
```

## Programming by coincidence

Bad:

```txt
The change works only after an arbitrary delay, copied snippet, magic threshold, or unexplained special case.
```

Fix:

```txt
Identify why it works, capture the assumption, add a test or guard, and remove accidental behavior.
```

## Prototype code becoming production

Bad:

```txt
A quick experiment enters the main path without validation, tests, cleanup, or boundaries.
```

Fix:

```txt
Label prototypes clearly. Rebuild useful findings into production-quality modules before relying on them.
```

## Fake generalization

Bad:

```txt
A generic framework is built for imaginary future requirements.
```

Fix:

```txt
Create stable seams for likely changes, but do not over-abstract without evidence.
```

## Vague final report

Bad:

```txt
Fixed stuff. Updated backend. Should work.
```

Fix:

```txt
State what changed, why, what was tested, and what risks remain.
```
