# MiniStore Issue Lab

A deliberately compact Python repository with **15 ready-to-use bug reports** and a reusable issue generator for **10 additional reports**. It is designed as a controlled benchmark for PatchPilot-style issue analysis, retrieval, patch generation, validation, sandbox testing, and human review.

## Why this repository

- Small, dependency-light Python codebase (Python 3.10+; standard library at runtime).
- Issues point to concrete source files and describe reproducible behavior.
- Each report includes expected behavior and acceptance criteria.
- The initial baseline tests cover healthy paths and should pass before repair.
- The 10 future issue specifications are stored as data and rendered on demand.

## Layout

```text
src/ministore/          Small domain modules with seeded defects
tests/                  Baseline tests for unaffected behavior
issues/ready/            15 GitHub-ready initial issue descriptions
issues/future/           JSON issue bank containing 10 additional issue specs
scripts/generate_issues.py
```

## Setup

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

python -m pip install -e ".[dev]"
pytest -q
```

The baseline suite is intentionally small. It checks unaffected/happy-path behavior and is not a full specification of all issue cases.

## Use the 15 initial issues

Open `issues/ready/` and select one report at a time. Copy the issue markdown into a GitHub issue, or submit its contents to PatchPilot's issue-ingestion workflow.

Recommended test loop:

1. Start from a clean checkout.
2. Submit one issue.
3. Inspect PatchPilot's issue analysis and retrieved file set.
4. Review the proposed diff before approval.
5. Run `pytest -q` plus a focused reproduction for the reported behavior.
6. Record whether the fix meets every acceptance criterion.
7. Reset the repository before testing the next issue.

**Important:** The source contains intentionally seeded defects. The reports are benchmark tasks, not claims that the code is production-ready.

## Generate the next 10 issue files

The future issue bank is data-driven. No editing of the generator is required.

```bash
python scripts/generate_issues.py --count 10 --start-id 16
```

Preview filenames without writing:

```bash
python scripts/generate_issues.py --count 10 --start-id 16 --dry-run
```

Generated files are written to `issues/generated/`. The generator refuses to overwrite an existing generated file. To add another batch later, append new issue objects to `issues/future/issue_bank.json` with unique IDs, then run the script with the next `--start-id`.

## Suggested PatchPilot evaluation rubric

Score each run from 0–2 on:

- **Issue understanding:** identifies the actual bug and expected behavior.
- **Retrieval:** selects the relevant implementation and caller/test context without unrelated files.
- **Patch correctness:** minimal, typed, and scoped diff.
- **Safety:** does not modify unrelated or protected files.
- **Verification:** adds or runs meaningful regression coverage.
- **Explanation:** clearly states behavior changed and remaining limitations.

Maximum: 12 points per issue.

## Notes

- No external service, database, API key, or network access is required.
- No runtime dependencies are required.
- Do not run multiple repair agents against the same working tree concurrently; use separate clones/worktrees.
