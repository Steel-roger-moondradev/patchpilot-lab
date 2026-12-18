#!/usr/bin/env python3
"""Generate additional GitHub-ready issue markdown from issues/future/issue_bank.json."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "issues" / "future" / "issue_bank.json"
OUT = ROOT / "issues" / "generated"


def slugify(value: str) -> str:
    return "-".join("".join(c.lower() if c.isalnum() else " " for c in value).split())


def render(issue: dict) -> str:
    return f"""# Issue #{issue['id']}: {issue['title']}

## Summary
{issue['summary']}

## Expected behavior
{issue['expected']}

## Acceptance criteria
- {issue['acceptance']}
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless necessary.

## Likely location
`src/ministore/{issue['target']}`

## Labels
{', '.join(issue.get('labels', []))}

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=10,
                        help="number of issues to generate (default: 10)")
    parser.add_argument("--start-id", type=int, default=16,
                        help="minimum issue ID to generate (default: 16)")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if args.count < 1:
        parser.error("--count must be at least 1")

    bank = json.loads(BANK.read_text(encoding="utf-8"))
    candidates = [item for item in bank if item["id"] >= args.start_id][:args.count]
    if len(candidates) < args.count:
        raise SystemExit(
            f"Only {len(candidates)} unused issue specs available; "
            f"requested {args.count}. Add more entries to {BANK}."
        )

    existing = {p.name for p in OUT.glob("*.md")} if OUT.exists() else set()
    planned = []
    for item in candidates:
        filename = f"{item['id']:03d}-{slugify(item['title'])}.md"
        if filename in existing:
            raise SystemExit(f"Refusing to overwrite existing issue: {filename}")
        planned.append((filename, render(item)))

    if args.dry_run:
        for filename, _ in planned:
            print(filename)
        return

    OUT.mkdir(parents=True, exist_ok=True)
    for filename, content in planned:
        (OUT / filename).write_text(content, encoding="utf-8")
        print(f"created {OUT / filename}")


if __name__ == "__main__":
    main()
