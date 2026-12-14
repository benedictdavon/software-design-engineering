# Changelog

## 1.3.0-rc.3 — local candidate

- Shorten the entry point and matching engineering defaults. Trace runtime replacement, boundary cases, ties, false values and rollback. Check public behavior before and after. Preserve UI guidance and the reference index in separate files.

- Added a read-only browser check for text outside fixed viewports or clipped by a parent. Run it on the initial and longest rendered states, then check the screenshot.
- Review state-dependent wording after interaction, including current markers, units and instructions that expire. Added a terminal-state review case.

## 1.3.0-rc.2 — local candidate

- Keep changing values, timestamps, units and status tied to the selected observation. Verify the displayed combinations through the interaction and inspect the longest result for clipping.
- Prioritize the working task over promotional headings and evaluate each independent screen on its own brief.
- Added evaluation cases for contradictory readings, fixed-viewport reveals and competing headlines.

## 1.3.0-rc.1 — local candidate

- Integrated visual design, rendered critique and data presentation guidance into the v1.2.0 workflow. The existing engineering guardrails and optional defaults remain unchanged.
- Added distinct handling for exploratory mockups, approved layouts, reviews and plans. Engineering-only tasks skip the visual guides.
- Added visual routing and behavior fixtures, including a synthetic projector replay and an engineering control.

## 1.2.0 - 2026-11-30

Minimal sufficient engineering and scope discipline.

- Condensed the core skill and reconciled optional always-on defaults with standalone guardrails.
- Made architecture layers and explicit design comparisons conditional; qualified the deletion test and abstraction criteria.
- Added safeguards for scope and mode, visible recovery, test integrity, user changes, and stopping after proportionate verification.
- Expanded agent-specific anti-patterns and consolidated reporting guidance.
- Updated evaluation fixtures to cover restraint and necessary complexity; documented a plan for a small comparative evaluation. Behavioral results have not been measured.

## 1.1.0 - 2026-06-18

Reference-routing update for the installable skill.

### Added

- Explicit reference-loading rules in `SKILL.md`.
- `references/deep-design-heuristics.md` for abstraction, interface, information-hiding, and change-amplification decisions.
- Trigger and output eval coverage for deep provider-boundary design.

### Changed

- Updated README and docs to explain how split references keep `SKILL.md` focused.
- Updated local validator to require the deep-design reference.

## 1.0.0 - 2026-06-18

Initial public release.

### Added

- Single-skill repo structure with root `SKILL.md`.
- Narrowed activation description with explicit non-trigger cases.
- Topic-specific references for boundaries, anti-patterns, review, refactoring, testing, debugging, and final reporting.
- Anonymized domain-boundary examples.
- `agents/openai.yaml` metadata.
- `assets/AGENTS-snippet.md` for always-on engineering defaults.
- Initial evals and trigger queries.
- Local validation script.
- GitHub Actions validation workflow.
- Apache-2.0 license, security notes, and contribution guide.

### Changed from source package

- Removed long book-framed reference files.
- Removed project-specific instructions from the core skill.
- Split content into smaller selectively-loadable files.
- Replaced broad invocation language with more precise routing.
