---
name: software-design-engineering
description: Software design, review, debugging, refactors, tests and UI. Do not use for trivial edits.
license: Apache-2.0
metadata:
  version: "1.3.0-rc.3"
  author: "benedictdavon"
---

## Core guardrails

- Trace callers and keep policy in one place. Resolve replaceable dependencies at call time. Preserve public contracts, safeguards and user edits.
- Test public behavior before and after. Check missing versus false values, ties and partial failure. Stage atomic writes until every step succeeds. Never weaken tests.
- Keep reviews read-only. Verify each finding. Give only the simplest readable deliverable and material limitations.

For complex decisions use [engineering](references/engineering.md). For visual work follow [UI checks](references/ui-decisions.md).
