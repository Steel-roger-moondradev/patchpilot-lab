# Issue #10: Discount code whitespace is not normalized

## Summary
`apply_discount(100, " SAVE10 ")` applies no discount.

## Expected behavior
Trim surrounding whitespace and normalize case before looking up a discount code. Unknown codes should remain a no-op.

## Acceptance criteria
- Cover lowercase, uppercase, surrounding whitespace, empty, and unknown codes.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/pricing.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
