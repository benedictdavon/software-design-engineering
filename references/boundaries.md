# Boundaries

Use this reference when a change touches multiple layers or when responsibilities are unclear.

## Default ownership model

```txt
UI/component:
  presentation, interaction, local UI state, accessibility, display formatting

API/controller/route:
  request parsing, validation, authorization boundary, response formatting

Service/domain:
  workflow orchestration, business rules, policy decisions, transaction intent

Repository/data-access:
  queries, persistence details, schema-specific operations, transaction mechanics

Integration/client:
  external APIs, model providers, network retries, file-system adapters

Utility/module:
  narrow reusable logic with stable inputs and outputs
```

These are examples of responsibility ownership, not a required stack of layers. A cohesive module may own several responsibilities. Add a separate layer, repository, DTO, or adapter only to solve an identified ownership, leakage, invariant, or substitution problem. Follow existing conventions rather than creating parallel architecture.

## Thin route rule

Where routes/controllers exist and orchestration is substantial, they should usually:

1. parse the request
2. validate the input
3. enforce the auth boundary
4. call a service/use-case function
5. format the response

They should not own ranking formulas, persistence details, prompt construction, business rules, transaction policy, or analytics aggregation.

## Service rule

A service/use-case module should own the workflow that makes the feature meaningful. It can coordinate repositories, domain modules, and integration clients, but it should not expose their internal details to callers.

## Repository rule

A repository should hide persistence details and return stable domain-facing shapes when possible. Avoid sending raw database rows through unrelated layers unless the codebase intentionally uses that pattern.

## Integration-client rule

Hide provider-specific request and response formats behind a small adapter. If a model provider, payment provider, search API, or file format changes, the blast radius should be small.

## DTO rule

Use DTOs or normalized shapes at boundaries when raw persistence or provider objects would leak too much detail.

Good signs:

- callers receive only fields they need
- validation is performed at the boundary
- domain code does not depend on raw API payloads
- UI code does not know database schema details

## Boundary smell checklist

Investigate when:

- a React component contains business rules
- a route performs database queries and ranking/scoring logic
- a test must mock unrelated layers to check one rule
- the same input validation appears in several places
- model-provider payloads appear outside the integration layer
- a small rule change requires edits across UI, route, service, repository, and tests
