---
name: dreamers-retro
description: 'Review what went wrong in a task and propose instruction changes that would prevent it.'
argument-hint: '[task or evidence]'
---

1. List each problem with its impact and evidence, such as user corrections, failed checks, or review findings.
2. Find the instructions that applied. If a clear rule already covered it, cite the rule and propose nothing. Otherwise propose exact wording using `~/.copilot/dreamers/refs/instruction-writing-guide.md`.
3. Save the retro in `.dreamers/retros/`. Apply only the edits the user approves.
