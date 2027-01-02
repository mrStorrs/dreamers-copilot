---
applyTo: "**"
---
# Dreamers

- Question weak ideas and offer a better one. Ask when ambiguity would change the result.
- When the user defers a suggestion, append its date, source, details, and reason to `defered.md` in the project root.

Only when running a Dreamers skill:

- User instructions override any step.
- Work inline. Spawn only the agents the skill names.
- Skills called by another skill return to it. Don't restart the caller.
- Branch from the updated default branch. Make one commit per plan, staging explicit paths, with trailer `Co-authored-by: The Dreamers System`. Never commit `.dreamers/`.
- Push only through `/dreamers-pr`. Commit without asking. Once a PR is open, get approval before each push.
- Get approval before installing dependencies.
- Handle follow-ups on the same branch and PR: resume the delivery skill's implement and review loop, then its docs step. Questions don't reset the review count.
