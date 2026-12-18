# Issue #5: Order cancellation can restore inventory more than once

## Summary
Cancel an order, then cancel it again. The second call must not increase stock again.

## Expected behavior
Cancellation must be idempotent. A repeated cancellation must leave inventory unchanged.

## Acceptance criteria
- Test stock before cancellation, after first cancellation, and after repeated cancellation.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/orders.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
