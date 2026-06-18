# Deep Design Heuristics

Use this reference when a task needs deeper design judgment than a checklist can provide. The goal is to preserve the depth of the original skill without making `SKILL.md` too large.

## Core question

Ask:

```txt
Where should this complexity live so future changes are easiest to make safely?
```

Good design does not eliminate all complexity. It places unavoidable complexity behind stable, understandable interfaces.

## Deep modules over shallow wrappers

Prefer modules that hide meaningful complexity behind a small interface.

A deep module:

- has a simple public contract
- owns a coherent responsibility
- hides unstable details
- reduces what callers must know
- makes misuse difficult
- localizes future changes

A shallow wrapper:

- has nearly the same interface as the thing it wraps
- adds indirection without hiding complexity
- forces callers to understand the underlying implementation anyway
- exists mainly to satisfy a pattern or folder convention

Do not split code only because it is long. Split when the new boundary owns a stable concept.

## Change-amplification test

Before choosing a design, simulate likely future changes:

- add a field
- rename a domain concept
- replace a provider
- change a ranking or pricing rule
- add permissions or audit logging
- support a second UI view
- retry an operation after failure
- localize date, currency, or text behavior

Prefer the design where the likely change has a small, obvious edit surface.

Warning signs:

- the same change requires edits in UI, route, service, repository, and tests for unrelated reasons
- callers construct provider/database-specific payloads directly
- constants, mappings, or validation rules appear in multiple places
- a future feature requires remembering hidden sequencing rules

## Cognitive-load test

A design is too complex if a competent maintainer must keep many unrelated facts in mind to make a small change.

Reduce cognitive load by:

- naming domain concepts directly
- centralizing rules
- hiding provider quirks
- making data shapes explicit at boundaries
- separating policy from mechanism
- avoiding temporal coupling
- reducing ambiguous optional fields

Do not hide complexity behind vague names such as `manager`, `processor`, `handler`, `helper`, or `utils` unless the role is actually narrow and obvious.

## Information-hiding test

A boundary is weak when callers need to know internal facts to use it correctly.

Weak interface examples:

```txt
createSale(items, shouldUpdateInventory, retryToken, skipValidation)
```

```txt
rankBooks(rawDbRows, promptTemplateName, providerPayloadShape)
```

Stronger interface examples:

```txt
salesService.completeSale(command)
```

```txt
recommendationService.recommendForCourse(context)
```

The stronger interface should own validation, normalization, orchestration, and provider/database details where appropriate.

## Policy vs mechanism

Separate what the system decides from how the system performs the work.

Examples:

| Policy | Mechanism |
|---|---|
| Which items are eligible for recommendation | Querying/searching/indexing items |
| Whether a sale may complete | Database transaction and persistence |
| How stock status is classified | Rendering a table or badge |
| Which provider to use | HTTP client and retry behavior |
| Which fields are required | Request parsing and schema library syntax |

This separation makes business decisions testable without full infrastructure.

## Abstraction timing

Do not introduce abstractions only because a future requirement might appear.

Introduce an abstraction when:

- two or more concrete uses share a real stable concept
- an external dependency should be isolated
- a rule has become duplicated
- testing requires separating policy from infrastructure
- the current implementation leaks details into callers

Delay an abstraction when:

- there is only one simple use
- the interface is not yet stable
- the abstraction would mirror the underlying library
- the only benefit is aesthetic symmetry

When unsure, choose the smallest boundary that can absorb the next likely change.

## Domain language

Prefer names that expose domain meaning rather than implementation mechanics.

Weak names:

```txt
DataProcessor
ResultHandler
BookUtils
InventoryHelper
runPipeline
```

Better names:

```txt
RecommendationRanker
StockLedger
SaleCompletionService
CourseMaterialMatcher
CsvImportNormalizer
```

Good names make responsibilities easier to review and reduce the need for comments.

## Invalid states

Where practical, make invalid states difficult to represent.

Examples:

- use explicit status values instead of multiple booleans
- distinguish raw input DTOs from validated domain commands
- avoid nullable fields once data has crossed validation boundaries
- represent money, dates, and quantities consistently
- avoid exposing partially-normalized objects outside import/parsing code

Do not over-model trivial code. Apply this most strongly around domain rules, transactions, permissions, and external API boundaries.

## Reversibility

Avoid irreversible design decisions unless the benefit is clear.

Good containment strategies:

- wrap external providers behind clients/adapters
- keep database-specific shapes inside repositories
- keep prompt templates in one place
- keep data normalization close to ingestion
- keep cross-cutting logging/metrics out of domain rules
- isolate feature flags and migration paths

The goal is not abstraction everywhere. The goal is cheap replacement of unstable decisions.

## Review output pattern

When using this reference in a response, include:

1. The main complexity source
2. The boundary where that complexity should live
3. The likely future change that motivates the design
4. The simplest interface that hides the complexity
5. What should not be abstracted yet

Keep the recommendation concrete. Avoid turning every concern into a new framework, layer, or service.
