---
name: dreamers-help
description: 'Read-only guide to the Dreamers system, delivery workflow, specialized skills, examples, reviewer lanes, gates, and migration choices. Use for /dreamers-help, /dreamers with no input, help, --help, -h, choosing a Dreamers command, or understanding how planning, review, gates, and PR delivery work.'
---

Resolve Dreamers resource paths relative to this file's directory. Read all rules in `../../dreamers/instructions/` before proceeding.

## Boundary

This is read-only guidance. Do not inspect or change repository, git, mailbox, filesystem, or external state. Do not start another skill unless the user explicitly chooses a next command.

## Response

Orient the user briefly: the Dreamers system combines planning, implementation and tests, structured review, targeted user gates, documentation, and PR delivery.

Explain the primary entry point with concrete examples:

- /dreamers add offline export
- /dreamers feature-search/plan-01-indexing.md
- /dreamers feature-search/manifest.md

Explain that task descriptions use /dreamers-plan to investigate code, clarify as needed, and save an approved proposal. Existing plan and manifest inputs skip planning and the implementation-start gate using the human-reviewed artifacts.

Explain adaptive review:

- lite plans use Vigil.
- standard plans use Sentinel + Probe.
- complex plans use Sentinel + Probe + Hone.

Explicit plan or user direction overrides the default reviewer lane. Reviewers deliver their findings by file and final reply. The caller accepts one complete copy, applies accepted findings, and owns revalidation.

Offer specialized choices when they fit better:

- /dreamers-plan for planning only.
- /dreamers-implement for a task or approved plan without end-to-end close-out.
- /dreamers-review for read-only audits. Use `/dreamers-review --lens probe` for test coverage and `/dreamers-review --lens hone` for simplicity.
- /dreamers-lite for task delivery without planning, with up to 2 Vigil and Hone fix cycles, docs, commit, and PR approval.
- /dreamers-issue, /dreamers-new-project, /dreamers-find-refactors, and /dreamers-explain for focused discovery or explanation.
- /dreamers-docs, /dreamers-pr, and /dreamers-pr-resolve for documentation, PR creation, or PR feedback.
- /dreamers-instructions to review project AI instructions and maintain a project architecture index or test command guide with approved edits.
- /dreamers-retro to record what went wrong during a task and propose instruction edits for approval.
- /dreamers-add-logging, /dreamers-cleanup-comments, /dreamers-cleanup-comments-branch, and /dreamers-clean-work for maintenance.
- /dreamers-update for Dreamers system-file maintenance and the approved Copilot-to-Codex transfer.

State the `/dreamers` gates: plan approval for task input, major scope expansion, triggered user testing, and final pre-PR approval.

For multi-plan deliveries, `/dreamers` checks cited paths, signatures, and acceptance criteria for drift before starting the next plan.

Explain that `/dreamers` delivers plans and `/dreamers-lite` delivers tasks without planning and that all plans use Goal and Acceptance criteria, matching GitHub issue proposals; lite, standard, and complex label complexity for review routing. The retired `/dreamers-full` command has no forwarding alias.

End with one invitation: "Describe your goal and I can suggest the next command."
