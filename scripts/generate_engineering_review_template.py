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

Omit sections that do not contribute to the requested review. No change needed is a valid result.

## Summary

- Requested outcome and scope:
- Verdict:

## Findings (if any)

- Evidence and location:
- Impact:
- Smallest durable remedy:

## Design considerations (if material)

- Recommendation and rationale:
- Alternatives or tradeoffs:
- Justification for material complexity:

## Verification and remaining risk

- Checks actually run and results:
- Checks not run or unresolved conflicts:
- Remaining risks:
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
