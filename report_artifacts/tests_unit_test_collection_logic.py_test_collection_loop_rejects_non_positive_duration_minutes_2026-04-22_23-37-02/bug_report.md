# Test Report: tests/unit/test_collection_logic.py::test_collection_loop_rejects_non_positive_duration_minutes

- Test Type: unit
- Outcome: passed

## Actions
Call main.run_collection() with a duration of zero minutes.

## Expected Result
The function should raise ValueError indicating that duration_minutes must be positive.

## Actual Result
PASS: Verified expected result. The function should raise ValueError indicating that duration_minutes must be positive.

## Application Logs
```text
No application logs were emitted during this test.
```