#!/usr/bin/env python3
"""Generate a Markdown engineering review template.

Usage:
    python3 scripts/generate_engineering_review_template.py
    python3 scripts/generate_engineering_review_template.py --output engineering-review.md
"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path


def build_template(today: str) -> str:
    return f"""# Engineering Review

Date: {today}

## 1. Change Summary

- What changed:
- Files/modules touched:
- User-facing impact:

## 2. Design Rationale

- Real problem/bottleneck:
- Alternatives considered:
- Chosen design:
- Why this design is simpler or more durable:

## 3. Complexity Review

- Change amplification risk:
- Cognitive load risk:
- Hidden dependency risk:
- Information leakage risk:
- Duplicated knowledge risk:

## 4. Boundary Review

- UI/component boundary:
- API/controller/route boundary:
- Service/domain boundary:
- Repository/data-access boundary:
- Integration/client boundary:

## 5. Testing and Verification

- Tests added/updated:
- Commands run:
- Edge cases checked:
- Untested risks:

## 6. Remaining Risks

- Known limitations:
- Follow-up recommendations:
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate an engineering review Markdown template.")
    parser.add_argument("--output", "-o", type=Path, help="Optional output path. Defaults to stdout.")
    args = parser.parse_args()

    template = build_template(date.today().isoformat())
    if args.output:
        args.output.write_text(template, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        print(template, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
