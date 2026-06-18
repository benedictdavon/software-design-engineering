# Anonymized Domain Boundary Examples

These examples preserve useful architecture patterns from portfolio-style projects without placing project-specific instructions in the core skill.

## AI-assisted catalog/recommendation app

Recommended boundaries:

```txt
API route/controller
  - validate query
  - call recommendation service
  - return response

Catalog data service
  - import records
  - validate required fields
  - normalize metadata
  - deduplicate records
  - generate data-quality reports

Retrieval service
  - keyword/vector/hybrid candidate retrieval
  - return candidates with evidence

Ranking service
  - combine normalized signals
  - apply domain boosts
  - return ranked candidates with score components

Explanation service
  - turn ranking evidence into user-facing explanations
  - hide prompt templates and provider payloads

Recommendation service
  - orchestrate retrieval, ranking, filtering, and explanation
```

Rules:

- Do not improve the AI layer before checking data quality when input quality is the bottleneck.
- Keep ranking formulas out of route handlers and UI components.
- Keep provider-specific LLM calls behind an adapter.
- Version or document prompt templates when outputs affect product behavior.
- Build evaluation queries before claiming recommendation quality improved.

## Inventory/sales analytics app

Recommended boundaries:

```txt
Frontend page/component
  - display data
  - collect user input
  - manage local UI state

Custom hook or client state module
  - fetch API data
  - manage page-level interaction state

Backend route/controller
  - validate request
  - enforce authorization
  - call service
  - return response

Inventory/sales service
  - enforce business rules
  - coordinate repository calls
  - define transaction intent

Repository/data access
  - execute queries
  - handle transaction mechanics

Analytics service
  - aggregate totals
  - apply date ranges and grouping rules
```

Rules:

- Keep stock status, sale totals, audit logging, and date-range logic centralized.
- Use transactions when sale creation/update/delete must stay consistent with inventory and logs.
- Keep analytics aggregation out of UI components.
- Do not duplicate payment-method, status, or date-range logic across charts.
