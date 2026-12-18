# Issue #13: Order creation accepts fractional quantities by truncating them

## Summary
A quantity such as `1.8` is silently converted to `1`.

## Expected behavior
Reject non-integral numeric quantities instead of silently truncating them. Continue accepting integer strings.

## Acceptance criteria
- Cover int, integer string, float integer-valued, fractional float, and malformed values.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/orders.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
