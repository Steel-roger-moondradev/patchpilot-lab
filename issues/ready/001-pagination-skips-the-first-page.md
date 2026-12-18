# Issue #1: Pagination skips the first page

## Summary
`paginate(["a", "b", "c"], page=1, page_size=2)` returns only `c`.

## Expected behavior
Page 1 must return the first `page_size` records; page 2 must return the next slice. Keep the public response shape unchanged.

## Acceptance criteria
- Add boundary coverage for first, middle, final, and out-of-range pages.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/pagination.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
