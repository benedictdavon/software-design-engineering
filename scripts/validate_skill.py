#!/usr/bin/env python3
"""Validate the repo's Agent Skill structure.

This script intentionally uses only the Python standard library.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "agents/openai.yaml",
    "scripts/check_frame.js",
    "assets/AGENTS-snippet.md",
    "evals/README.md",
    "references/boundaries.md",
    "references/anti-patterns.md",
    "references/code-review-rubric.md",
    "references/refactoring-protocol.md",
    "references/testing-strategy.md",
    "references/debugging-protocol.md",
    "references/final-reporting.md",
    "references/deep-design-heuristics.md",
    "references/visual-design.md",
    "references/visual-review.md",
    "references/data-visualization.md",
    "evals/trigger-queries.json",
    "evals/evals.json",
]
BANNED_PHRASES = [
    "NYCU Lib Finder",
    "StockifyX",
    "A Philosophy of Software Design",
    "The Pragmatic Programmer",
]
MAX_SKILL_LINES = 500
MAX_REFERENCE_LINES = 250


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def line_count(path: Path) -> int:
    return len(path.read_text(encoding="utf-8").splitlines())


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        fail("SKILL.md frontmatter must close with ---")
    body = text[4:end]
    parsed: dict[str, str] = {}
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or line.startswith("metadata:"):
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if match:
            parsed[match.group(1)] = match.group(2).strip().strip('"')
    return parsed


def main() -> int:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).exists():
            fail(f"Missing required file: {rel}")

    skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    metadata = parse_frontmatter(skill_text)
    if metadata.get("name") != "software-design-engineering":
        fail("SKILL.md name must be software-design-engineering")
    description = metadata.get("description", "")
    if len(description) < 80:
        fail("SKILL.md description is too short to route reliably")
    if "Do not use" not in description:
        fail("SKILL.md description should include explicit non-trigger cases")

    for ref in re.findall(r"\]\((references/[^)]+)\)", skill_text):
        if not (ROOT / ref).is_file():
            fail(f"Missing linked reference: {ref}")

    guardrails = re.search(r"^## Core guardrails\n\n((?:- .*\n)+)", skill_text, re.MULTILINE)
    snippet_text = (ROOT / "assets/AGENTS-snippet.md").read_text(encoding="utf-8")
    snippet_bullets = re.search(r"^((?:- .*\n)+)", snippet_text, re.MULTILINE)
    if not guardrails or not snippet_bullets:
        fail("Could not find guardrail bullets in SKILL.md or assets/AGENTS-snippet.md")
    if guardrails.group(1) != snippet_bullets.group(1):
        fail("assets/AGENTS-snippet.md guardrails must match SKILL.md Core guardrails")

    try:
        evals = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))
        triggers = json.loads((ROOT / "evals/trigger-queries.json").read_text(encoding="utf-8"))
        if evals["version"] != metadata.get("version"):
            fail("Eval version must match SKILL.md")
        if evals["skill_name"] != metadata.get("name"):
            fail("Eval skill name must match SKILL.md")
        for cases in (evals["evals"], triggers):
            ids = [case["id"] for case in cases]
            if not ids or len(ids) != len(set(ids)):
                fail("Eval and trigger sets must contain unique IDs")
        for case in evals["evals"]:
            if not case["prompt"] or not case["expected_output"] or not case["assertions"]:
                fail(f"Incomplete eval: {case['id']}")
        for case in triggers:
            if not case["query"] or not isinstance(case["should_trigger"], bool):
                fail(f"Invalid trigger: {case['id']}")
    except (ValueError, KeyError, TypeError) as exc:
        fail(f"Invalid evaluation fixtures: {exc}")

    skill_lines = line_count(ROOT / "SKILL.md")
    if skill_lines > MAX_SKILL_LINES:
        fail(f"SKILL.md has {skill_lines} lines; keep it under {MAX_SKILL_LINES}")

    for path in (ROOT / "references").glob("*.md"):
        lines = line_count(path)
        if lines > MAX_REFERENCE_LINES:
            fail(f"{path.relative_to(ROOT)} has {lines} lines; split it under {MAX_REFERENCE_LINES}")

    searchable_files = list(ROOT.glob("**/*.md")) + list(ROOT.glob("**/*.yaml")) + list(ROOT.glob("**/*.yml"))
    for path in searchable_files:
        if path.name == "content-audit.md":
            # The audit intentionally names removed source issues.
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for phrase in BANNED_PHRASES:
            if phrase in text:
                fail(f"Banned phrase {phrase!r} found in {path.relative_to(ROOT)}")

    print("Skill validation passed.")
    print(f"SKILL.md lines: {skill_lines}")
    for path in sorted((ROOT / "references").glob("*.md")):
        print(f"{path.relative_to(ROOT)} lines: {line_count(path)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
