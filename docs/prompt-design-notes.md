# Prompt Design Notes

## Activation design

The skill description is intentionally narrow. It front-loads the main trigger terms:

- software design
- code review
- refactoring
- debugging
- implementation planning
- test strategy
- architecture
- maintainability
- module boundaries
- complexity
- tradeoffs

It also includes explicit non-trigger cases:

- one-line fixes
- formatting-only edits
- prose-only tasks
- framework/API documentation lookup

This reduces false positives and keeps the skill useful when many skills are installed.

## Core prompt pattern

The skill uses a repeated engineering decision frame:

```txt
Does this change make the system simpler or more complicated?
```

This is operationalized through:

- two-design comparison for non-trivial work
- boundary ownership
- information hiding
- change-amplification checks
- testing and verification expectations
- honest final reporting

## Reference loading policy

`SKILL.md` should not contain every detail. It should route the agent to specific references only when needed:

```txt
If the task is architecture or boundary design -> load boundaries.md, anti-patterns.md, and deep-design-heuristics.md.
If the task is a review -> load code-review-rubric.md, anti-patterns.md, and final-reporting.md.
If the task is a refactor -> load refactoring-protocol.md, boundaries.md, and testing-strategy.md.
If the task is debugging -> load debugging-protocol.md and testing-strategy.md.
If the task is test planning -> load testing-strategy.md.
If the task needs deeper abstraction judgment -> load deep-design-heuristics.md.
```

## Good explicit invocation examples

```txt
Use the software-design-engineering skill to review this pull request for maintainability risks.
```

```txt
Use the software-design-engineering skill to compare two designs before implementing this feature.
```

```txt
Use the software-design-engineering skill to debug the root cause and recommend regression tests.
```

## Weak invocation examples

```txt
Use this skill for coding.
```

Too broad.

```txt
Make this better.
```

Too vague. The agent may not know whether to review architecture, rewrite text, or edit code.

```txt
Fix this typo using the skill.
```

Unnecessary. The task is too small for the skill's process overhead.

## Maintenance rule

When the skill performs poorly, update the smallest relevant part:

- bad trigger -> edit `description`
- weak workflow -> edit `SKILL.md`
- weak review detail -> edit `references/code-review-rubric.md`
- weak test planning -> edit `references/testing-strategy.md`
- repeated failure mode -> add an eval

## Depth preservation update

Version 1.1.0 adds explicit reference-routing rules to `SKILL.md` and a compact `references/deep-design-heuristics.md` file. This preserves higher-level software-design judgment while keeping the main skill file small enough for reliable activation and scanning.

The intended behavior is:

- `SKILL.md` decides whether and how to apply the skill.
- Topic references provide deeper guidance only when relevant.
- `deep-design-heuristics.md` is loaded for abstraction, interface, change-amplification, and hidden-complexity decisions.
