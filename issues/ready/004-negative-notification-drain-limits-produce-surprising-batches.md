# Issue #4: Negative notification drain limits produce surprising batches

## Summary
Calling `drain(-1)` returns all but the last queued message and retains only the last one.

## Expected behavior
Reject negative limits with `ValueError`; `None` should still drain everything and zero should drain nothing.

## Acceptance criteria
- Cover None, zero, positive, and negative limits.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/notifications.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
