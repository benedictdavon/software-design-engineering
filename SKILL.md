---
name: software-design-engineering
description: Software design, review, debugging, refactors, tests and UI. Do not use for trivial edits.
license: Apache-2.0
metadata:
  version: "1.3.0-rc.3"
  author: "benedictdavon"
---

## Core guardrails

- Prefer direct, readable code. Preserve contracts and user work. Resolve replaceable policy at call time. Trace boundary cases, ties, falsy values and rollback. Test public behavior before and after. Never weaken tests.
- Review without editing. Return only what was requested, in the exact shape. State material limits.

[Design decisions](references/engineering.md) · [UI checks](references/ui-decisions.md)
