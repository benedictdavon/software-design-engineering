# Software Design Engineering Skill

An installable Agent Skill for software architecture, product interface design, maintainability reviews, refactoring, testing and debugging.

This repository is structured as a single-skill repo: the repository root contains `SKILL.md`, with optional `references/`, `scripts/`, `assets/`, `evals/`, and `agents/` metadata.

## Install

```bash
npx skills add benedictdavon/software-design-engineering
```

Install globally for supported agents:

```bash
npx skills add benedictdavon/software-design-engineering -g
```

Use without installing:

```bash
npx skills use benedictdavon/software-design-engineering
```

## Manual install for Codex

User-scoped install:

```bash
mkdir -p ~/.agents/skills
cp -R software-design-engineering ~/.agents/skills/software-design-engineering
```

Repo-scoped install:

```bash
mkdir -p .agents/skills
cp -R software-design-engineering .agents/skills/software-design-engineering
```

## Optional always-on defaults

Copy or adapt [assets/AGENTS-snippet.md](assets/AGENTS-snippet.md) into applicable project instructions (for example, AGENTS.md for Codex or CLAUDE.md for Claude Code). Installing the skill alone does not automatically activate the snippet. The skill is independently usable and retains the same essential guardrails.

## When to use

Use this skill when the coding agent should reason like a careful senior engineer instead of only generating code:

- architecture or design planning
- UI mockups, visual critique, interactive data presentations and redesigns
- refactoring strategy
- code review
- debugging with root-cause analysis
- testing and verification planning
- risky changes across multiple modules or layers
- service/repository/controller/component boundary decisions

Do not use it for one-line fixes, formatting-only edits, pure writing tasks, or framework/API documentation lookup.

## Visual design workflow

Version 1.3.0 adds a [visual workflow](references/ui-decisions.md) for mockups, redesigns and critiques. For engineering work, follow the [design decisions guide](references/engineering.md) to find the relevant reference.

For open design work, [visual design](references/visual-design.md) compares layouts for each screen using representative content. Keep the task prominent in working tools and preserve approved compositions. [Visual review](references/visual-review.md) checks the longest result at the requested size, including content hidden by clipping. For [interactive data](references/data-visualization.md), check the displayed value, unit, timestamp and status together at each important step.

Plans and reviews stay read-only. Backend tasks and refactors that preserve the UI skip these references.

## Example prompts

```txt
Use $software-design-engineering to mock up a projected transit demo. Compare layouts with the same station data at 1280 × 720 and show how the audience can verify the prediction.
```

```txt
Use the software-design-engineering skill to review this pull request for maintainability risks.
```

```txt
Use the software-design-engineering skill to plan a refactor for this route handler. It validates input, queries the database, calculates scores, calls an LLM, and formats the response.
```

```txt
Use the software-design-engineering skill to compare two architecture options before implementing this feature.
```

```txt
Use the software-design-engineering skill to design a test plan for this inventory transaction flow.
```

## What the skill checks

- change amplification
- cognitive load
- hidden dependencies
- duplicated knowledge
- information leakage
- shallow modules
- temporal coupling
- misplaced business rules
- fragile provider/database/file-format dependencies
- missing tests around risky behavior
- dishonest or vague final reporting
- speculative abstractions, unnecessary dependencies and compatibility paths
- hidden failures, test manipulation, scope creep, and unnecessary task-introduced edits
- valid no-change review outcomes

## Repository contents

```txt
software-design-engineering/
|-- SKILL.md
|-- README.md
|-- LICENSE
|-- SECURITY.md
|-- CHANGELOG.md
|-- CONTRIBUTING.md
|-- THIRD_PARTY_NOTICES.md
|-- AGENTS.md
|-- agents/
|   `-- openai.yaml
|-- assets/
|   |-- AGENTS-snippet.md
|   `-- engineering-review-template.md
|-- docs/
|   |-- content-audit.md
|   `-- prompt-design-notes.md
|-- evals/
|   |-- README.md
|   |-- trigger-queries.json
|   |-- visual-workflow.md
|   `-- evals.json
|-- examples/
|   `-- anonymized-domain-boundaries.md
|-- references/
|   |-- anti-patterns.md
|   |-- boundaries.md
|   |-- code-review-rubric.md
|   |-- data-visualization.md
|   |-- debugging-protocol.md
|   |-- final-reporting.md
|   |-- deep-design-heuristics.md
|   |-- refactoring-protocol.md
|   |-- testing-strategy.md
|   |-- visual-design.md
|   `-- visual-review.md
`-- scripts/
    |-- check_frame.js
    |-- generate_engineering_review_template.py
    `-- validate_skill.py
```

## Design choices

Version 1.2.0 retains one skill with selectively loaded references. It prioritizes the simplest maintainable solution, concrete justification for complexity, and proportionate verification. Reviews and plans are read-only unless implementation is requested. The original packaging decisions include:

- The main `SKILL.md` now contains the activation scope, explicit reference-routing rules, and core workflow only.
- Long reference material was split into smaller topic files.
- A compact `deep-design-heuristics.md` reference keeps design guidance out of `SKILL.md`.
- Project-specific examples were moved out of the core skill and anonymized.
- Book-framed reference files were removed and replaced with original operational guidance.
- Trigger wording was narrowed to avoid over-activating for trivial software tasks.
- Evals were added to make the expected behavior testable.
- Reference-loading rules were strengthened in v1.1 to reduce the risk that split content is ignored. In v1.2, a judgment-based routing table replaces the mandatory per-task bundles, and the essential guardrails live in `SKILL.md` itself.

See `docs/content-audit.md` for the original packaging audit and `docs/prompt-design-notes.md` for the current instruction design.

## Validation

Run the local validator:

```bash
python3 scripts/validate_skill.py
```

The validator checks required files, frontmatter, line-count budgets, reference size, and accidental inclusion of removed project/book-specific phrases.

The validator checks package structure and fixture integrity. Assess actual model behavior separately with the [development evaluation plan](evals/README.md) and [visual workflow cases](evals/visual-workflow.md).

## Safety

The optional [frame checker](scripts/check_frame.js) uses browser APIs to read text geometry in the current document. It returns coordinates and clipping flags, makes no network calls and leaves the page unchanged. See [visual review](references/visual-review.md) for use and limits.

The included Python scripts are local-only and standard-library-only. They do not access the network. The template generator writes a Markdown review template to stdout or to a user-provided output path.

## License

Apache-2.0. See `LICENSE`.
