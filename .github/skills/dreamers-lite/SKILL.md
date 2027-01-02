---
name: dreamers-lite
description: 'Deliver a task without a planning phase: implement, test, review, docs, PR.'
argument-hint: '<task>'
---

Use this for any size of task. Switch to `/dreamers` only if the user asks.

1. Clear up any ambiguity, then branch.
2. **Implement and review loop.** Run `/dreamers-implement <task>`, then `/dreamers-review --lens vigil,hone`. Fix the findings and repeat, up to 2 times. Ask before major refactors. If the review is blocked or findings remain, stop and report.
3. Run `/dreamers-docs`, commit, summarize, and get approval. Then run `/dreamers-pr`.
