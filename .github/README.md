# Dreamers

Dreamers coordinates planning → implementation + tests → selected review → follow-up review → docs → PR.

Start with `/dreamers <task>`, `/dreamers-plan <task>`, or `/dreamers-lite <task>`. Use `/dreamers help` or `/dreamers-help` for read-only orientation.

For Copilot CLI, Claude Code, and Codex, you can [build local plugin marketplaces](../README.md#local-plugin-marketplaces) or [install Dreamers directly](../README.md#install).

## Agents

| Agent | Type | Role |
|---|---|---|
| **Sentinel** | Subagent | Reviewer — correctness, security, maintainability. Report-only. |
| **Probe** | Subagent | Reviewer — test coverage (AC matrix, layer audit, edge + negative cases, regression risk). Report-only. |
| **Hone** | Subagent | Reviewer — over-engineering, redundancy, bad architecture. Report-only. Surfaces full-refactor recommendations without softening. |
| **Vigil** | Subagent | Single-pass reviewer for lite plans, skill-internal reviews outside `/dreamers` and `/dreamers-review`, and `/dreamers` follow-up reruns. Reviews correctness, security, maintainability, test coverage, and simplicity. Checks each acceptance criterion or agreed task requirement and returns a concise handoff. |
| **Echo** | Subagent | Documentarian — README, CHANGELOG, Echo-owned sections of project instructions. Stages edits; never commits. |

Dreamers subagents inherit the tools available in their runtime. Vigil, Sentinel, Probe, and Hone spawn through `/dreamers-review`, attempt to save their full reports under `.dreamers/reviews/`, and return the same reports in their final replies. The caller uses one complete copy per invocation and reports missing handoffs. The review skill selects Vigil for lite plans, Sentinel + Probe for standard plans, and Sentinel + Probe + Hone for complex plans unless the plan or user explicitly directs another lane. Without a plan, it infers the intended behavior from the user context, branch/PR metadata, diff, tests, and nearby code; if that evidence is ambiguous, it asks one concise question before reviewing. `/dreamers` applies findings and owns follow-up review, user-testing, and fix loops. Run `/dreamers-docs` from the target worktree. It starts a fresh Echo session. Echo reviews branch commits since divergence from the default branch, staged and unstaged changes, and new untracked files. It documents only net changes from the branch's merge base with the default branch to the current worktree.

When there are staged changes, Echo checks that the staged docs match staged behavior and the worktree docs match the behavior in the worktree. If those versions need different documentation, Echo reports the discrepancy and leaves the affected docs for the caller to resolve.

## Skills

Explicit user instructions can skip or alter skill phases/actions.

Across Dreamers skills, an explicit user choice to defer a suggested change appends a structured entry to project-root `defered.md` without overwriting prior entries.

### Pipeline

| Skill | Purpose |
|---|---|
| `/dreamers <task | plan paths | manifest>` | End-to-end pipeline: task mode invokes `/dreamers-plan`, then the implementation-start gate; plan path and manifest modes skip both using human-approved input. Per plan it invokes `/dreamers-implement`, then complexity-selected `/dreamers-review`; the orchestrator applies findings, records deferred findings in project-root `defered.md`, and preserves the original testing, close-out, approval, and PR gates. |
| `/dreamers-help` | Read-only orientation, examples, reviewer lanes, gates, specialized choices, and migration guidance. Empty or help-like `/dreamers` input routes here before repository or external inspection. |
| `/dreamers-plan <task>` | Investigates current code, asks questions as needed, and proposes concise plans with clear acceptance criteria. Surfaces concerns with suggested criteria before approval, then saves approved plans and an optional manifest. Uses the shared proposal ref; never implements. |
| `/dreamers-implement <task or plan>` | One cycle against a task or approved plan: implementation + tests → type-check + test run. Exits at green tests; `/dreamers` invokes `/dreamers-review` next. |
| `/dreamers-review` | Selects reviewers from plan complexity or explicit plan/user direction and supplies a linked or sibling verbatim Grill transcript to reviewers when present. Without a plan it infers intent from code and context, asking if unclear. Read-only. |
| `/dreamers-docs` | Spawns Echo to update project docs from branch and worktree changes. |
| `/dreamers-pr` | Pushes the branch, drafts the PR body from the template, opens the PR. |
| `/dreamers-lite <task>` | Task delivery without planning: implement + test, parallel Vigil and Hone reviews (up to 2 fix cycles), docs from branch and worktree changes, commit, then PR approval. Halt on blocked review or unresolved findings at the cap. |
| `/dreamers-find-refactors [scope or directive]` | Refactor discovery: select lenses, section the repo, run section-scoped Hone audits, synthesize findings, write Dreamers plan files, then stop. No implementation or PR. |

### Standalone reviewer audits

| Skill | Purpose |
|---|---|
| `/dreamers-review --lens probe` | Test coverage, edge cases, and regression risk. |
| `/dreamers-review --lens hone` | Simplicity, architecture, and over-engineering. |

### Utility

| Skill | Purpose |
|---|---|
| `/dreamers-pr-resolve [#PR]` | Ask before acting on out-of-scope PR feedback while continuing independent fixes. Declined requests get a `blocked` reply and their threads stay open. Vigil reviews accepted fixes, deferred findings go to `defered.md`, and `/dreamers-docs` updates affected docs before committing. Only fully fixed threads resolve. |
| `/dreamers-explain <question, topic, path, code, or URL>` | Thorough, read-only explanation with layered mental models, concrete examples, local evidence, and authoritative sources when needed. |
| `/dreamers-issue <goal>` | Investigate code and flag concerns with suggested acceptance criteria. Propose a short Goal/Acceptance criteria issue, then create it after approval (or an ADO story if specifically requested). |
| `/dreamers-new-project` | Bootstrap a new project: discovery → optional existing-solutions research → stack → brief → shell plans. |
| `/dreamers-cleanup-comments` | Project-wide comment cleanup per `comment-rules.md`. Audit → approve → apply. |
| `/dreamers-cleanup-comments-branch` | Same cleanup, scoped to the current feature-branch diff. |
| `/dreamers-instructions` | Review project AI instructions and maintain a Copilot or Codex architecture index or test command guide. Approve proposed edits and decide separately whether to prune entries. |
| `/dreamers-retro` | Record task problems, impact, and evidence in `.dreamers/retros/`. Review applicable instructions and get approval before applying any proposed edits. |
| `/dreamers-add-logging` | Phased pass to add/improve logging per `logging-standards.md`. |
| `/dreamers-clean-work` | Between-milestone maintenance: audit improvements, inspect legacy workspace files, scan for drift. |

## Delivery

`/dreamers`: plan and approve task input, or use supplied human-approved plans; implement and test, review, then complete triggered user testing, docs, commit, and PR approval. Review fixes use Vigil, with at most 3 fix cycles. A blocked review or unresolved findings at the cap stops delivery.

Use `/dreamers-lite` for a task of any size or complexity. Lite implements and tests, runs Vigil and Hone in parallel on every review pass, updates docs with `/dreamers-docs`, commits, and requests PR approval. Lite allows up to 2 review fix cycles and applies the same stop conditions. Major refactors require user direction in either workflow.

Both delivery skills resume after conversational detours and keep one todo aligned with confirmed results. Related bug reports resume the existing `Implement and review loop` at step 1 without re-invoking the delivery skill, unless the user requests discussion or says otherwise. Corrections to an open PR repeat implementation, review, and the docs check before requesting approval to commit and push the update. Short standalone helper skills have optional todos.

## `/dreamers` first delivery example

```mermaid
flowchart TD
    Start(["/dreamers task, plans, or manifest"]) --> ModeCheck{"Input type?"}
    ModeCheck -->|Empty or help| Help["/dreamers-help"]
    Help --> HelpEnd(["Return guidance"])
    ModeCheck -->|Task description| InvokePlan["Invoke /dreamers-plan"]
    ModeCheck -->|Plan paths| Plans["Read human-approved plans"]
    ModeCheck -->|Manifest| Manifest["Read human-approved plans<br/>and shared context"]

    InvokePlan --> PlanResult{"Plans returned?"}
    PlanResult -->|No| Halt(["Halt + report"])
    PlanResult -->|Yes| PlanGate{"Human plan review<br/>and start approval"}
    PlanGate -->|Revise| Revise["Revise plans"]
    Revise --> PlanGate
    PlanGate -->|Halt| Halt
    PlanGate -->|Approved, with strategy| Branch["Create feature branch"]
    Plans --> Branch
    Manifest --> Branch

    Branch --> Implement["Invoke /dreamers-implement<br/>implement + tests"]
    Implement --> Tests{"Validation green<br/>within fix limit?"}
    Tests -->|No| Halt
    Tests -->|Yes| Review["Invoke /dreamers-review<br/>lane selected from plan or user direction"]
    Review --> Result{"Review result?"}
    Result -->|Blocked| Halt
    Result -->|Approved| UserTesting{"User testing triggered?"}
    Result -->|Findings| Major{"Major refactor?"}
    Major -->|Yes| Choice{"User direction"}
    Choice -->|Apply| Cap
    Choice -->|Defer| Deferred["Append root defered.md"]
    Choice -->|Other| Direction["Follow user direction"]
    Major -->|No| Cap{"Fewer than 3<br/>review fix cycles?"}
    Deferred --> Remaining{"Actionable findings remain?"}
    Remaining -->|Yes| Cap
    Remaining -->|No| UserTesting
    Cap -->|No| Halt
    Cap -->|Yes| Fix["Apply findings<br/>implement + validate"]
    Fix --> FixTests{"Validation green?"}
    FixTests -->|No| Halt
    FixTests -->|Yes| Vigil["Invoke /dreamers-review --vigil"]
    Vigil --> Result

    UserTesting -->|No| MorePlans{"More plans?"}
    UserTesting -->|Yes| TestGate{"User-testing gate"}
    TestGate -->|Approved| MorePlans
    TestGate -->|Bug found| BugFix["Fix bug + automated validation"]
    TestGate -->|Other| Direction
    BugFix --> BugTests{"Validation green?"}
    BugTests -->|No| Halt
    BugTests -->|Yes| Vigil

    MorePlans -->|Yes| Drift["Check next-plan drift<br/>resolve with user when needed"]
    Drift --> Strategy{"Ship strategy?"}
    Strategy -->|ATOMIC| Atomic["Commit plan; do not push"]
    Atomic --> Implement
    Strategy -->|INCREMENTAL| Incremental["Update docs if needed<br/>commit plan"]
    Incremental --> IncrGate{"PR approved?"}
    IncrGate -->|Halt| Halt
    IncrGate -->|Other| Direction
    IncrGate -->|Approved| IncrPR["Invoke /dreamers-pr"]
    IncrPR --> Merge["Wait for user to confirm merge"]
    Merge --> Branch

    MorePlans -->|No| RetroNeeded{"AI or workflow problem?"}
    RetroNeeded -->|Yes| Retro["Invoke /dreamers-retro<br/>resolve proposed edits with the user"]
    RetroNeeded -->|No| Docs["Invoke /dreamers-docs"]
    Retro --> Docs
    Docs --> Commit["Stage explicit paths<br/>commit remaining changes"]
    Commit --> PRGate{"Final PR approved?"}
    PRGate -->|Halt| Halt
    PRGate -->|Other| Direction
    PRGate -->|Approved| PR["Invoke /dreamers-pr"]
    PR --> Done(["Return PR URL"])

    classDef skill fill:#1e40af,stroke:#1e3a8a,stroke-width:2px,color:#fff
    classDef gate fill:#92400e,stroke:#78350f,stroke-width:2px,color:#fff
    classDef halt fill:#7f1d1d,stroke:#991b1b,stroke-width:2px,color:#fff
    classDef phase fill:#166534,stroke:#14532d,stroke-width:2px,color:#fff
    class Help,InvokePlan,Implement,Review,Vigil,IncrPR,Retro,Docs,PR skill
    class ModeCheck,PlanResult,PlanGate,Tests,Result,Major,Choice,Cap,Remaining,FixTests,UserTesting,TestGate,BugTests,MorePlans,Strategy,IncrGate,RetroNeeded,PRGate gate
    class Halt halt
    class Plans,Manifest,Revise,Branch,Deferred,Direction,Fix,BugFix,Drift,Atomic,Incremental,Merge,Commit phase
```
