# Issue #15: Cache invalidation leaves related product entries stale

## Summary
The cache may contain keys such as `product:p1` and `product:p1:stock`; invalidating `product:p1` removes only one exact key.

## Expected behavior
Invalidating a product key should remove that key and its namespaced descendants, without affecting similarly prefixed IDs such as `product:p10`.

## Acceptance criteria
- Cover exact key, descendants, neighboring IDs, and clear().
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/cache.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
