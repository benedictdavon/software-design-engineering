# Repository Guidance

This repository contains one installable Agent Skill.

When modifying this repo:

- Keep `SKILL.md` focused on activation scope and core workflow.
- Move detailed guidance into `references/`.
- Keep references short enough to load selectively.
- Do not reintroduce project-specific guidance into the core skill.
- Do not include long book summaries or text derived closely from copyrighted books.
- Keep scripts standard-library-only unless there is a clear reason to add dependencies.
- Run `python3 scripts/validate_skill.py` before release.
- Update `CHANGELOG.md` for behavior changes.
