---
name: dreamers-implement
description: 'Implement a task or approved plan with passing tests. Does not review, commit, or open a PR.'
argument-hint: '<task | plan path>'
---

1. Write the least code that meets the requirements. Stay in scope and follow the surrounding conventions, and add logging where it would help debugging later. Never log secrets or personal data.
2. Test each requirement at the cheapest layer that proves it, including edge and failure cases. Navigation changes need an E2E test.
3. Run the type-check and tests. After 3 failed attempts to fix them, stop and report.
4. Update root `test-benchmarks.md` for each passing test command: `Command | Last Run | Recommended Timeout` (twice the last run, at least 30s). Use its timeouts.
5. Stage the changes, but don't commit, push, or review them. Return each requirement with its test, and anything only a person can check.
