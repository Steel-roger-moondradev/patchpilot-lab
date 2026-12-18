# Issue #14: Date window query includes records after the end boundary

## Summary
`orders_in_window` currently includes an order exactly at `end`, making adjacent windows overlap.

## Expected behavior
Use a half-open interval: include `start`, exclude `end`.

## Acceptance criteria
- Test exact start, just before end, exact end, and reversed boundaries.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/analytics.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
