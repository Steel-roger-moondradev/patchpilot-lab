# Issue #12: Product stock can become negative through catalog updates

## Summary
`update_stock("p1", -10)` can leave stock below zero.

## Expected behavior
Reject stock updates that would result in negative inventory and leave the original stock unchanged.

## Acceptance criteria
- Cover exact depletion, valid restock, and rejected over-depletion.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/catalog.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
