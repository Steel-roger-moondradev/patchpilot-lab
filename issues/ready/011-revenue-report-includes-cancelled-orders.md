# Issue #11: Revenue report includes cancelled orders

## Summary
Cancelled orders currently contribute to the status revenue report as a normal status bucket.

## Expected behavior
Revenue reporting should exclude cancelled orders from recognized sales totals; do not mutate input orders.

## Acceptance criteria
- Cover pending, completed, and cancelled orders.
- Keep the change narrowly scoped to the reported behavior.
- Do not introduce new runtime dependencies.
- Preserve existing public function signatures unless the issue explicitly requires otherwise.

## Likely location
`src/ministore/reports.py`

## Notes for the repair agent
Treat this as a bug fix, not a refactor. Inspect callers and existing tests before changing behavior.
