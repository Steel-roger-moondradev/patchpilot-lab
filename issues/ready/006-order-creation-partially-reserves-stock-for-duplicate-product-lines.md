# Issue #6: Order creation partially reserves stock for duplicate product lines

## Summary
Create an order with two lines for the same product where each line individually fits stock but their combined quantity does not.

## Expected behavior
Aggregate requested quantities by product before reserving inventory. Failed order creation must not mutate stock.

## Acceptance criteria
- Test duplicate lines, insufficient combined stock, and successful aggregated reservation.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/orders.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
