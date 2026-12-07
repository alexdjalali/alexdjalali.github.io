---
paths:
  - "tests/**/*.py"
---

## Tests in Tally

- Failing test first for new behavior. Bug fixes: fix first, then the reproducing test,
  then prove it: revert the fix (test fails), re-apply (test passes).
- Every test has a docstring with "Why this test is important" and "What it tests".
- Unit tests mock external boundaries only (HTTP, clock, file system), where they are
  imported. Never mock Tally's own modules. A unit test over 1 second is doing real I/O.
- Test behavior through public functions, not private helpers.
