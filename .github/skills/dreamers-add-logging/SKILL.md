---
name: dreamers-add-logging
description: 'Audit and improve project logging.'
argument-hint: '[--scope <path>]'
---

1. In the scope, or all project source by default, find where logging would help debugging later, using the project's logger and conventions. Flag logged secrets and personal data first.
2. Show the proposed changes by file. Get approval.
3. Apply them, then run the type-check and tests.
4. Offer a `/dreamers-review --vigil`.
5. Commit as `chore: improve logging`. Don't push.
