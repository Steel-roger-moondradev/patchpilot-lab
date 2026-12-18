# Issue #8: Email validator accepts malformed addresses

## Summary
Values such as `person@@example.com` and `@example.com` currently pass validation.

## Expected behavior
Reject addresses with missing local parts, multiple @ characters, or whitespace inside the address. Keep normalization separate.

## Acceptance criteria
- Add valid and invalid boundary cases; do not add third-party dependencies.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/validation.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
