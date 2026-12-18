# Issue #9: Quantity validation accepts zero

## Summary
`validate_quantity(0)` returns zero even though order quantities must be positive.

## Expected behavior
Require quantity to be strictly greater than zero and raise `ValueError` otherwise.

## Acceptance criteria
- Cover integer and string inputs, zero, negative values, and invalid strings.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/validation.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
