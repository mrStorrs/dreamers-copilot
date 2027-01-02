# /dreamers-plan

Turns a goal into saved plans. Never implements. See [SKILL.md](SKILL.md) for the exact steps.

```mermaid
flowchart TD
    I["Goal"] --> R["Read the code"]
    R --> Q["Ask about choices that matter"]
    Q --> P["Propose goal, criteria, and risks"]
    P --> A{"Approved?"}
    A -->|Revise| P
    A -->|Yes| S["Save plans, plus a manifest if several"]
    S --> E(["Return paths"])
```

Work is broken into the smallest testable chunks, one plan each.
