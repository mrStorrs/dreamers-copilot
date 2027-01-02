---
name: dreamers-pr-resolve
description: 'Fix unresolved PR review comments, reply to each one, and resolve the fixed threads.'
argument-hint: '[PR number]'
---

1. Use the given PR or the only open one. Otherwise ask. Resolve merge conflicts.
2. Fetch every unresolved thread with GraphQL `reviewThreads`, following pagination. REST doesn't show resolution.
3. Accept or reject each comment on its merits. Ask before doing anything outside the PR's plan or issue, and continue with the rest while waiting.
4. Fix the accepted comments and run the tests. Run `/dreamers-review --vigil`, fix its findings, and retest, up to 3 times. Ask before major refactors.
5. Run `/dreamers-docs` and show the result. After approval, make one commit and push it.
6. Reply in the thread to each decided comment, linking it if the thread has several. Skip comments that already have the same outcome reply:
   - `fixed: in commit <SHA>`, only once that commit is pushed
   - `blocked: <reason>` for accepted work that isn't finished or pushed, and declined scope
   - `no-action: <reason>` for rejected comments
7. Resolve a thread only when all its comments are fixed and the replies posted. Report each outcome and any failures.

If you have to stop early or the push isn't approved, still post the replies in step 6.
