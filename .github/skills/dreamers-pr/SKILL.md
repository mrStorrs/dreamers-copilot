---
name: dreamers-pr
description: 'Push the current branch and open its PR.'
argument-hint: '[--issue <number or URL>]'
---

1. Check that the worktree is clean and the commits belong to this work.
2. Push without force or skipped hooks. If rejected, fetch, rebase, and retry.
3. Open the PR with `gh`, using `~/.copilot/dreamers/templates/pr-description.md`. If an issue was given, comment the PR link on it and leave it open.
4. Move shipped plans to `.dreamers/plans/archive/feature-<slug>/`. Move the manifest with the last one.
5. Return the PR URL.
