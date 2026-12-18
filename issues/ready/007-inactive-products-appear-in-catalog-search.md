# Issue #7: Inactive products appear in catalog search

## Summary
`search()` returns inactive products even though `list_active()` excludes them.

## Expected behavior
Search should return active products only; preserve case-insensitive substring matching.

## Acceptance criteria
- Cover active/inactive matches and case-insensitive queries.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/catalog.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
