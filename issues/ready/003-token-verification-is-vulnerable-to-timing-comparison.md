# Issue #3: Token verification is vulnerable to timing comparison

## Summary
`verify_token` compares digest strings with ordinary equality.

## Expected behavior
Use a constant-time comparison for digest verification without changing the hash format.

## Acceptance criteria
- Add tests for valid and invalid tokens; preserve SHA-256 digest compatibility.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/auth.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
