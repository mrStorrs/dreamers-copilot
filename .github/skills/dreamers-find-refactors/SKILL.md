---
name: dreamers-find-refactors
description: 'Audit a codebase for refactoring opportunities and save them as plans. Never implements.'
argument-hint: '[scope or focus]'
---

Write only under `.dreamers/`.

1. Unless given, ask what to look for: simplification, duplication, boundaries and coupling, dead code, error handling, testability, or something else.
2. Split the code into sections by ownership, skipping generated and vendored files.
3. Spawn one `hone` agent per section, in parallel, with the section and focus.
4. Merge overlapping findings into the smallest refactors that can ship alone. Drop speculative ones and say why.
5. Present them with any blocked sections. Save the approved ones using `~/.copilot/dreamers/refs/plan-format.md`.
