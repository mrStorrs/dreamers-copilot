---
name: dreamers-review
description: 'Review changes with the reviewers that fit their complexity. Read-only. Use to review or audit code, tests, or simplicity.'
argument-hint: '[plan] [--vigil | --full | --lens <names>] [--branch | --paths <glob>]'
---

Change nothing.

1. **Scope:** staged and unstaged changes by default, the whole branch plus the worktree with `--branch`, or `--paths`.
2. **Intent:** use the plan. Without one, infer it from the request, PR, commits, and tests, and ask if it's unclear. Code being there doesn't mean it was requested.
3. **Reviewers:** follow the flag, user, or plan. Otherwise match the change:
   - lite: `vigil`
   - standard: `sentinel`, `probe`
   - complex or `--full`: `sentinel`, `probe`, `hone`
4. Spawn them in parallel with the scope and intent.
5. Return every finding unedited, and name any reviewer that was blocked or didn't finish. The caller decides what to fix.
