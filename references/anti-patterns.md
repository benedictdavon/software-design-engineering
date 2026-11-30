# Anti-Patterns and Fixes

## Fat route or controller

Bad:

```txt
The route validates input, queries the database, normalizes data, computes business rules, calls an external provider, and formats the response.
```

Fix:

```txt
Separate responsibilities at the smallest useful boundary. Reuse existing modules; do not automatically create a service, repository, and integration client.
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
Contain leaking details with existing boundaries or a focused concrete module. Introduce DTOs or adapter interfaces only when they reduce caller knowledge or enforce a contract.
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
Label prototypes clearly. Before relying on one in production, address its actual correctness, security, and operational risks; reuse sound code rather than automatically rebuilding it.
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

## Parallel implementations and speculative infrastructure

Search for an existing implementation or framework capability first. Do not add a second normalizer, custom cache, registry, factory, plugin system, configuration flag, or dependency for symmetry or hypothetical flexibility. Extend or replace the canonical path if warranted; check consumers before removing obsolete code.

## Defensive duplication and artificial success

Validate untrusted data at its actual entry point. Do not silently turn invariant violations, required-config failures, or unexpected exceptions into empty results or success. Handle expected failures where recovery is correct and observable. Retries require a failure model, bounded policy, and safe repeatability where relevant.

## Speculative compatibility

Preserve supported public contracts and real migration obligations. Do not add legacy branches, fallback schemas, or parallel paths for unidentified consumers.

## Scope creep and cosmetic debt

A local bug fix does not authorize unrelated renames, formatting, architecture rewrites, documentation, logging, or test additions. Report unrelated findings; update only affected artifacts. Review your own changes for temporary debugging files and obsolete task-introduced code without reverting others' work.

## Test manipulation

Do not hardcode test cases, skip failing checks, or weaken assertions to obtain a pass. Legitimate test maintenance preserves intended behavior or documents changed requirements. Investigate conflicts between tests and the request; report unresolved ones.
