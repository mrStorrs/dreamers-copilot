# /dreamers-lite

Use `/dreamers-lite` to deliver a task of any size or complexity without creating a plan. You can switch to `/dreamers` by explicitly requesting it. See [SKILL.md](SKILL.md) for the workflow.

```mermaid
flowchart TD
    Start(["/dreamers-lite $ARGUMENTS"]) --> Task{"Task provided?"}
    Task -->|No| Halt(["Halt + report"])
    Task -->|Yes| Branch["Create fresh fix/slug branch"]
    Branch --> Scope["Inspect scope<br/>raise ambiguities or critiques"]
    Scope --> Implement["/dreamers-implement<br/>task + agreed scope"]
    Implement --> Tests{"Validation green<br/>within 3 fix attempts?"}
    Tests -->|No| Halt
    Tests -->|Yes| Review["/dreamers-review<br/>Vigil and Hone in parallel"]
    Review --> Result{"Review result?"}
    Result -->|Blocked| Halt
    Result -->|Approved| Docs["/dreamers-docs"]
    Result -->|Findings| Major{"Major refactor?"}
    Major -->|No| Cap{"Fewer than 2<br/>review fix cycles?"}
    Major -->|Yes| Choice{"User direction"}
    Choice -->|Apply| Cap
    Choice -->|Defer| Deferred["Append root defered.md"]
    Choice -->|Other| Direction["Follow user direction"]
    Deferred --> Remaining{"Actionable findings remain?"}
    Remaining -->|Yes| Cap
    Remaining -->|No| Docs
    Cap -->|No| Halt
    Cap -->|Yes| Fix["Pass findings to /dreamers-implement<br/>apply fixes + validate"]
    Fix --> Tests
    Docs --> Existing{"Updating an open PR?"}
    Existing -->|No| Commit["Stage explicit paths<br/>commit changes"]
    Existing -->|Yes| UpdateApproval{"Commit + push approved?"}
    UpdateApproval -->|Halt| Halt
    UpdateApproval -->|Other| Direction
    UpdateApproval -->|Approved| Update["Commit + push existing PR"]
    Update --> Done
    Commit --> Approval{"PR approved?"}
    Approval -->|Halt| Halt
    Approval -->|Other| Direction
    Approval -->|Approved| PR["/dreamers-pr"]
    PR --> Done(["Return PR URL"])
    Done -.->|Related bug or correction| Implement

    classDef skill fill:#1e40af,stroke:#1e3a8a,stroke-width:2px,color:#fff
    classDef gate fill:#92400e,stroke:#78350f,stroke-width:2px,color:#fff
    classDef halt fill:#7f1d1d,stroke:#991b1b,stroke-width:2px,color:#fff
    classDef phase fill:#166534,stroke:#14532d,stroke-width:2px,color:#fff
    class Implement,Review,Fix,Docs,PR skill
    class Task,Tests,Result,Major,Choice,Remaining,Cap,Existing,UpdateApproval,Approval gate
    class Halt halt
    class Branch,Scope,Deferred,Direction,Commit,Update phase
```

1. Create a fresh `fix/<slug>` branch. Inspect the task and raise ambiguities or critiques.
2. Pass the task and agreed scope to `/dreamers-implement`; it implements, type-checks, and tests.
3. Run `/dreamers-review --branch <task>` with Vigil and Hone in parallel on every pass. For fixes from user testing or after PR creation, both reviewers check staged and unstaged changes. Apply findings through at most 2 implementation/review fix cycles. Ask before major refactors and record deferred findings in `defered.md`. Halt on blocked review or unresolved findings at the cap.
4. Update docs with `/dreamers-docs`, which includes uncommitted changes. Commit explicit paths, present the summary for approval, then invoke `/dreamers-pr` and return its URL.

When scope needs clarification or grows, Lite asks about the specific decision that needs your input. After you answer, Lite resumes the pending phase and applies the review and approval gates. You can request discussion, pause, or change direction before Lite resumes.

Related bug reports resume at step 1 of the existing `Implement and review loop`. For an open PR, Lite reuses its branch and repeats implementation, tests, parallel Vigil and Hone reviews, and docs before requesting approval to commit and push the update.

Keep one delivery todo aligned with confirmed results, reopening affected stages after changes and reconciling stale entries after detours. New corrections after completed close-out start a new capped cycle; detours within a cycle keep its review count.

Implementation validation halts after 3 failed fix attempts. User instructions can override commit or PR steps.
