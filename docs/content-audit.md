# Content Audit

This historical document records how the original uploaded skill package was prepared for this GitHub repository (v1.0–v1.1). For the current v1.2 instruction design, see [Prompt Design Notes](prompt-design-notes.md).

## Source package findings

| Area | Finding | Decision |
|---|---|---|
| Folder/name alignment | Source folder was named `software-design-engineering-skill` while the skill name was `software-design-engineering`. | Repo root is now `software-design-engineering`, matching the skill name. |
| `SKILL.md` size | Source `SKILL.md` was 516 lines. | Condensed below the 500-line budget and focused on routing + core workflow. |
| Trigger description | Source description activated for nearly every software task. | Narrowed to non-trivial design/review/refactor/debug/test tasks and added explicit non-trigger cases. |
| Long references | Two reference files were roughly 2,700 and 3,100 lines. | Removed and replaced with smaller topic-specific references under 250 lines each. |
| Book-framed content | Two files were explicitly framed around named books. | Replaced with original operational guidance to reduce licensing and distribution risk. |
| Project-specific examples | Core skill mentioned specific project names and guidance. | Removed from core skill; useful patterns were anonymized in `examples/`. |
| Prompt behavior | Source prompt had strong engineering principles but less explicit output structure. | Added operating workflow, rubric, explicit reference-loading rules, deep-design heuristics, and final response formats. |
| Public repo metadata | Source repo lacked license, security, changelog, contribution guide, evals, and validation. | Added all of them. |

## Splitting decision

The content should be split. A single long skill file makes routing and usage worse because agents first need a concise trigger and then selectively load detail.

Current split:

| File | Purpose |
|---|---|
| `SKILL.md` | Activation scope, core workflow, final output expectations. |
| `references/engineering.md` | Engineering decisions and routing to specialized references. |
| `references/ui-decisions.md` | Guidance for mockups, approved designs, data presentations and rendered reviews. |
| `references/boundaries.md` | Layer ownership and data-flow decisions. |
| `references/anti-patterns.md` | Common design smells and direct fixes. |
| `references/code-review-rubric.md` | Detailed review checklist and severity scale. |
| `references/refactoring-protocol.md` | Safe refactoring procedure. |
| `references/testing-strategy.md` | Test targeting and verification reporting. |
| `references/debugging-protocol.md` | Root-cause debugging workflow. |
| `references/final-reporting.md` | Final answer formats and honesty rules. |
| `references/deep-design-heuristics.md` | Abstraction, interface, information-hiding, and change-amplification heuristics. |
| `assets/AGENTS-snippet.md` | Always-on engineering defaults users can copy into projects. |
| `examples/anonymized-domain-boundaries.md` | Anonymized domain-boundary examples without core-skill coupling. |

## Prompt evaluation

### Original prompt strengths

- Strong maintainability orientation.
- Clear attention to boundaries, tests, and honest reporting.
- Useful anti-patterns: fat routes, duplicated knowledge, shallow modules, temporal coupling.
- Good fit for coding-agent work rather than general writing.

### Original prompt risks

- Trigger scope was too broad; it could activate for trivial tasks.
- Long references increased maintenance and licensing risk.
- Project-specific content reduced portability.
- Some guidance was always-on engineering style rather than skill-specific procedure.
- Large book-framed files made the repository harder to publish.

### Revised prompt behavior

The revised skill should activate for prompts involving:

- architecture
- maintainability
- refactoring
- code review
- debugging with root-cause analysis
- test strategy
- multi-layer implementation plans

It should avoid activating for:

- one-line fixes
- formatting-only work
- prose editing
- framework docs lookup
- simple local code edits

## Repository readiness evaluation

Current repository state:

| Category | Status |
|---|---|
| Installable skill shape | Ready |
| README | Ready with owner-specific install commands |
| License | Ready, Apache-2.0 |
| Security notes | Ready |
| Evals | Initial evals included |
| CI validation | Included |
| Content split | Completed; design guidance lives in a compact optional reference |
| Project leakage | Removed from core, anonymized in examples |
| Copyright-risk framing | Removed from shipped references |
| Remaining action | Publish the repository, then test installation from a clean directory and tag a release when the owner is ready. |

## Recommended next improvements

1. Run real output comparisons with and without the skill.
2. Add 5-10 more evals from real projects, anonymized if public.
3. Add screenshots or terminal recordings after publishing.
4. Tag the first GitHub release as `v1.1.0`.
