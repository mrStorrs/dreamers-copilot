---
name: dreamers-cleanup-comments
description: 'Remove or fix comments that break the Dreamers comment rules.'
argument-hint: '[--scope <path>]'
---

1. Find violations of the Dreamers comment rules in the scope, or all project source by default.
2. Show counts by type and the files affected. Get approval.
3. Edit comments only, then run the type-check.
4. Offer a `/dreamers-review --vigil`.
5. Commit as `chore: clean up comments`. Don't push.
