# Contributing

Contributions should improve the skill's reliability, clarity, or portability.

## Scope

Good contributions:

- better trigger wording
- clearer workflow steps
- smaller, sharper references
- additional evals
- safer template scripts
- bug fixes in validation
- anonymized examples from real software projects

Avoid contributions that:

- add framework-specific docs better handled by another skill
- turn the skill into a general coding manifesto
- add long book summaries
- include private project details
- add dependencies without a strong reason

## Development

Run:

```bash
python3 scripts/validate_skill.py
```

Before opening a pull request, update:

- `CHANGELOG.md` for behavior changes
- `evals/` for new expected behaviors
- `docs/content-audit.md` if structure changes substantially
