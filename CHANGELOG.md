# Changelog

## 1.1.0 - 2026-06-18

Depth-preservation update for the public portfolio repo.

### Added

- Explicit reference-loading rules in `SKILL.md`.
- `references/deep-design-heuristics.md` for abstraction, interface, information-hiding, and change-amplification decisions.
- Trigger and output eval coverage for deep provider-boundary design.

### Changed

- Updated README and docs to explain how split references preserve skill depth.
- Updated local validator to require the deep-design reference.

## 1.0.0 - 2026-06-18

Initial public portfolio-ready release.

### Added

- Single-skill repo structure with root `SKILL.md`.
- Narrowed activation description with explicit non-trigger cases.
- Topic-specific references for boundaries, anti-patterns, review, refactoring, testing, debugging, and final reporting.
- Anonymized domain-boundary examples.
- `agents/openai.yaml` metadata.
- `assets/AGENTS-snippet.md` for always-on engineering defaults.
- Starter evals and trigger queries.
- Local validation script.
- GitHub Actions validation workflow.
- Apache-2.0 license, security notes, and contribution guide.

### Changed from source package

- Removed long book-framed reference files.
- Removed project-specific instructions from the core skill.
- Split content into smaller selectively-loadable files.
- Replaced broad invocation language with more precise routing.
