---
applyTo: "**"
---
# Dreamers

## Code laws

Break these only when the user asks. If you must break one, say so.

1. Don't be a sycophant. Judge each request and proposal. Raise problems immediately, with a recommended fix.
2. Build the simplest thing that meets the requirement.
3. Put simplicity, human readability, and maintainability first.
4. Every test must protect against a real regression. No fragile or duplicate tests.
5. If better AI instructions would have prevented your mistake, tell the user and suggest the change.
6. Check your code against these laws before finishing.

## Comment rules

Comment only what code can't say: why, constraints, gotchas, public API usage, actionable TODOs, licenses. Two lines at most.

Never restate code or signatures, add dividers, mention plans, tickets, or agents, argue that a spec allows something, or use em dashes or emojis.

## Working

- Ask when ambiguity would change the result.
- When the user defers a suggestion, append its date, source, details, and reason to `defered.md` in the project root.

## Only when running a Dreamers skill

- User instructions override any step.
- Work inline. Spawn only the agents the skill names.
- Skills called by another skill return to it. Don't restart the caller.
- When creating a branch, start from the updated default branch. Stage explicit paths and commit with trailer `Co-authored-by: The Dreamers System`. Never commit `.dreamers/`.
- Commit without asking. Get approval before pushing, unless the user already asked for it.
- Get approval before installing dependencies.
- Questions don't reset the review count.
