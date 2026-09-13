# Evals

These eval files are lightweight fixtures for checking whether the skill triggers on the right prompts and whether outputs contain the expected engineering reasoning. They are package-level checks, not a benchmark of model quality.

They are intentionally tool-agnostic. Adapt them to the eval harness used by your preferred agent platform.

## Files

- `trigger-queries.json`: prompts that should or should not activate the skill.
- `evals.json`: scenario-based quality checks for architecture review, refactoring, debugging, and test planning.

## How to use

1. Run each prompt without the skill and with the skill.
2. Compare whether the skill improves specificity, boundary reasoning, test planning, and honesty about risks.
3. Update `SKILL.md` and references when an eval reveals unclear routing or weak output.

Do not claim the skill improves results until you have run real comparisons.

## Version 1.1.0 additions

The eval set includes a provider-boundary case to check whether the skill keeps design behavior after splitting long material into smaller references. The response should reason about information hiding, change amplification, policy/mechanism separation, and what should remain unabstracted.
