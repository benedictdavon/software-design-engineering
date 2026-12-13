---
name: software-design-engineering
description: Use for non-trivial software design, implementation, code review, architecture review, refactoring, root-cause debugging and test strategy. Also use for product UI design, mockups, redesigns and visual critiques of interfaces, interactive visualizations and demo websites. Do not use for obvious local fixes, formatting, prose or framework/API documentation lookup.
license: Apache-2.0
metadata:
  version: "1.3.0-rc.3"
  author: "benedictdavon"
---

# Software Design Engineering

Deliver correct, maintainable software with minimal accidental complexity. Simplicity means less total complexity and risk, not fewer lines or files. Adapt effort to the project stage and consequences of failure. This skill stands alone; the optional engineering-defaults snippet applies the same guardrails to routine coding tasks.

## Core guardrails

- Solve the request with the simplest maintainable solution that fits the repository's conventions. Look for an existing implementation or pattern before creating a new one.
- Stay within the requested scope and mode. A review, investigation, or plan is not permission to implement. Preserve unrelated behavior; report unrelated problems separately.
- Add layers, public interfaces, dependencies, configuration, or compatibility paths only for current requirements, established constraints, demonstrated risks, or concrete planned changes. Explain material additions.
- Fix root causes. Do not mask failures with fallbacks, retries, delays, or special cases. Recover only where recovery is correct and observable.
- Preserve required safeguards: boundary validation, authorization, data integrity, reliability, recovery, and compatibility for supported consumers. Rely on established internal invariants; do not repeat defensive checks without a plausible failure mode.
- Never weaken, skip, or special-case tests to obtain a pass. Edit tests for requirement changes, verified test defects, or legitimate maintenance; preserve behavioral coverage and explain material changes. Investigate and report unresolved test/requirement conflicts.
- Update affected code, documentation, types, and configuration, and nothing unrelated.
- Before finishing implementation, review changes you made in this task for unnecessary additions, superseded paths, and temporary artifacts. Remove only your own unnecessary edits; never revert changes you did not make.
- Verify in proportion to risk and report what actually ran and unresolved limitations. Stop when the request is done; no change needed is a valid review outcome.

## Engineering judgment

- Keep each important domain decision in one canonical home. Share knowledge, not merely similar-looking code.
- Prefer deep modules: simple caller-facing contracts that contain coherent behavior and hide unstable details. Separate policy from infrastructure when that improves testability or ownership.
- Treat layers as responsibility boundaries, not required folders, classes, or interfaces. Preserve a direct implementation when it meets the need.
- Justify a new abstraction with concrete evidence: duplicated domain knowledge, actual consumers or substitution needs, leaking external details, an invariant or security boundary, or an established architectural constraint. A single concrete adapter may suffice; do not invent a second implementation.
- Apply the deletion test to questionable abstractions: would removal spread complexity, expose details, increase coupling, or weaken an invariant, security, or reliability boundary? If not, prefer the simpler design.
- Compare options explicitly when the right approach is not evident and the choice has real tradeoffs or is costly to reverse; otherwise decide and move on. Consider likely changes grounded in requirements or history, not imagined requirements.
- Test observable behavior through stable contracts. Select unit, integration, contract, or end-to-end checks according to actual risk.

## Visual design decisions

Apply this section only when the task involves visual judgment. Skip it for engineering-only work, including behavior-preserving UI refactors.

- **Open design or redesign.** Use [visual design](references/visual-design.md) to translate the brief into a reading order. For each independent surface, compare two different rendered compositions at the same size and density before committing. Respect requests for one direction. For plans, describe the comparison. In working tools, give the task itself priority over slogans and decorative copy.
- **Approved designs and scoped refinements.** Preserve the specified composition and design system. Verify the affected states without reopening unrelated choices.
- **Evidence and demos.** Use [data visualization](references/data-visualization.md) for density, location and change over time. Derive every displayed value, unit, timestamp and status from the same selected record. Keep the original comparison point distinct.
- **Visual review.** Use [visual review](references/visual-review.md) to compare and verify renders. Exercise the key path. Check each reading with its labels against the source. For interactive work, transcribe the final readout, active marker and action hint from the render. Reconcile them with the available controls before reporting success. For fixed screens, check the longest result with the [frame checker](scripts/check_frame.js) when available and inspect its screenshot. Fix contradictions or clipped evidence before polishing. If rendering is unavailable, mark visual conclusions provisional.

Keep critiques and plans read-only. A mockup request authorizes the mockup, with product implementation and publication left to the user's scope. Use specialist tools only where needed.

## Workflow

1. **Orient.** Identify the requested mode, outcome, relevant constraints, and risks. Read applicable repository guidance, inspect affected code and existing patterns, and identify a verification path. State assumptions when safe to proceed; ask only when a material decision cannot be resolved from available evidence.
2. **Decide.** Choose the simplest durable approach. Use the engineering judgment above and relevant references. For reviews, ground findings in concrete code, failure modes, or change friction; recommend no change when justified.
3. **Act within scope.** Implement only when authorized. For debugging, distinguish hypotheses from confirmed causes and verify the fix rather than masking the symptom. For reviews or plans, return findings or recommendations without changing project files.
4. **Check and finish.** Do the self-review once and keep it bounded; it is not another refactoring project. Then verify final behavior, report actual checks, material tradeoffs, and remaining risks, and stop.

## References

Load only what the decision needs. Do not load all references by default.

| Task or question | Reference |
| --- | --- |
| Architecture, abstraction, interface or change amplification | [Deep design heuristics](references/deep-design-heuristics.md) |
| Ownership, data flow, validation or dependency direction | [Boundaries](references/boundaries.md) |
| Suspected complexity, duplication, fallback or scope smell | [Anti-patterns](references/anti-patterns.md) |
| Code or architecture review | [Code review rubric](references/code-review-rubric.md) |
| Behavior-preserving restructuring | [Refactoring protocol](references/refactoring-protocol.md) |
| Root-cause investigation | [Debugging protocol](references/debugging-protocol.md) |
| Verification strategy or test maintenance | [Testing strategy](references/testing-strategy.md) |
| Substantial report or unclear reporting needs | [Final reporting](references/final-reporting.md) |

For a simple decision, use the core principles without extra process. For substantial architecture audits, recent Git history can help prioritize recurring change friction; diagrams are optional when they clarify a real tradeoff. Do not create report artifacts unless requested or useful for the agreed deliverable.

Use `scripts/generate_engineering_review_template.py` only for a requested reusable Markdown review template or an agreed review artifact.
