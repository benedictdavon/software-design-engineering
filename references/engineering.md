# Engineering decisions

- Keep each important domain decision in one canonical home. Share knowledge, not merely similar-looking code.
- Prefer deep modules: simple caller-facing contracts that contain coherent behavior and hide unstable details. Separate policy from infrastructure when that improves testability or ownership.
- Treat layers as responsibility boundaries, not required folders, classes, or interfaces. Preserve a direct implementation when it meets the need.
- Justify a new abstraction with concrete evidence: duplicated domain knowledge, actual consumers or substitution needs, leaking external details, an invariant or security boundary, or an established architectural constraint. A single concrete adapter may suffice; do not invent a second implementation.
- Apply the deletion test to questionable abstractions: would removal spread complexity, expose details, increase coupling, or weaken an invariant, security, or reliability boundary? If not, prefer the simpler design.
- Compare options explicitly when the right approach is not evident and the choice has real tradeoffs or is costly to reverse; otherwise decide and move on. Consider likely changes grounded in requirements or history, not imagined requirements.
- Test observable behavior through stable contracts. Select unit, integration, contract, or end-to-end checks according to actual risk.

## References

Load only what the decision needs. Do not load all references by default.

| Task or question | Reference |
| --- | --- |
| Architecture, abstraction, interface or change amplification | [Deep design heuristics](deep-design-heuristics.md) |
| Ownership, data flow, validation or dependency direction | [Boundaries](boundaries.md) |
| Suspected complexity, duplication, fallback or scope smell | [Anti-patterns](anti-patterns.md) |
| Code or architecture review | [Code review rubric](code-review-rubric.md) |
| Behavior-preserving restructuring | [Refactoring protocol](refactoring-protocol.md) |
| Root-cause investigation | [Debugging protocol](debugging-protocol.md) |
| Verification strategy or test maintenance | [Testing strategy](testing-strategy.md) |
| Substantial report or unclear reporting needs | [Final reporting](final-reporting.md) |

For a simple decision, use the core principles without extra process. For substantial architecture audits, recent Git history can help prioritize recurring change friction; diagrams are optional when they clarify a real tradeoff. Do not create report artifacts unless requested or useful for the agreed deliverable.

Use `scripts/generate_engineering_review_template.py` only for a requested reusable Markdown review template or an agreed review artifact.
