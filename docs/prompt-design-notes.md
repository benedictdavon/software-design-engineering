# Prompt Design Notes

The skill remains a single installable skill. Activate for non-trivial design, implementation, review, refactoring, root-cause investigation, or test strategy. Skip obvious local edits, formatting, prose, and documentation lookup. The optional engineering defaults snippet applies to routine tasks when copied into project instructions; the skill itself retains all essential guardrails.

Version 1.2.0 makes minimal sufficient engineering explicit: preserve correctness and required safeguards, inspect existing patterns, introduce only justified complexity, respect the requested mode, check task-introduced edits, verify and stop. Explicit design comparisons are conditional, not a ritual. A no-change review is valid.

The reference routing table in SKILL.md is authoritative. Load the smallest relevant set; do not load all references or require a fixed layer structure or reporting template.

When behavior falls short, update the smallest relevant instruction or reference and add an outcome-based scenario. Keep package validation distinct from live agent evaluation. See [evals](../evals/README.md) for the development comparison. No measured improvement has been established.
