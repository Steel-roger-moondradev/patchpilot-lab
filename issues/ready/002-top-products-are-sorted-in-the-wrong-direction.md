# Issue #2: Top products are sorted in the wrong direction

## Summary
Given product counts A=8, B=2, C=5, `top_products(..., limit=2)` returns the least popular products.

## Expected behavior
Return the highest-volume products first. Ties must be deterministic by product ID ascending.

## Acceptance criteria
- Cover descending counts, ties, zero limit, and limits larger than the number of products.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/reports.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
