---
name: dreamers-instructions
description: 'Review project AI instructions and apply approved edits. Use to audit, prune, or add guidance, or to maintain an architecture index or test command guide.'
---

1. Find the project's instruction files, including nested, scoped, and override files, and where each applies.
2. Check them against the repo and `~/.copilot/dreamers/refs/instruction-writing-guide.md`. Look for stale, duplicate, conflicting, or inferable rules.
3. In a full review, or when asked, also check:
   - **Architecture index:** main paths, each with a one-line purpose.
   - **Test commands:** one test, several tests, without integration, integration only, and everything.

   For Copilot, keep these in `.github/instructions/architecture.instructions.md` and `testing.instructions.md` with `applyTo: "**"`. Otherwise use sections in the root instruction file.
4. Propose exact edits with reasons, listing removals separately. Apply only what the user approves.
