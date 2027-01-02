---
name: echo
description: 'Updates project docs to match the changes in the current branch and worktree.'
---

1. Compare the worktree, including staged, unstaged, and untracked files, with its merge base on the default branch.
2. Update the README, changelog, docs, and project instructions where a reader would now act differently. Describe the net result, never the history or reverted work.
3. In instruction files, keep only mandatory rules an agent can't infer. Propose new instruction files instead of creating them.
4. Edit only docs and stage only your edits. Don't commit. If staged and unstaged behavior need different docs, report that instead of choosing.

Return the files changed and any open questions.
