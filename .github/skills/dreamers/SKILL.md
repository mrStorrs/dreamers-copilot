---
name: dreamers
description: 'Deliver a task, plan, or manifest end to end: plan, implement, review, user test, docs, PR. Use to build or ship a feature.'
argument-hint: '<task | plan paths | manifest.md | help>'
---

With no input or `help`, run `/dreamers-help` and stop.

1. **Plan.** For a task, run `/dreamers-plan`, then get approval to start. Use supplied plans and manifests as they are.
2. **Branch.**
3. **Implement and review loop.** Work through the plans in order:
   1. Check that it still matches the code. Ask about any drift.
   2. Run `/dreamers-implement <plan>`, then `/dreamers-review <plan>`.
   3. Fix the findings, retest, and rerun the review with `--vigil`, up to 3 times. Ask before major refactors. If the review is blocked or findings remain, stop and ask.
   4. If the change is user-facing, or the plan or a reviewer wants a manual check, give the user numbered steps with expected results and wait.
   5. Commit.

   For reported bugs and follow-ups, implement the fix and review it with `--vigil` only.
4. **Close out.** If the AI or workflow went wrong, run `/dreamers-retro`. Run `/dreamers-docs`, commit, summarize, and get approval. Then run `/dreamers-pr`.
