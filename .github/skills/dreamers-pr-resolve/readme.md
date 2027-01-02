# /dreamers-pr-resolve

Works through unresolved PR comments and replies to each one. See [SKILL.md](SKILL.md) for the exact steps.

```mermaid
flowchart TD
    I["Pick the PR and resolve conflicts"] --> T["Fetch unresolved threads"]
    T --> C{"Each comment"}
    C -->|Outside the PR's scope| A{"Include it?"}
    A -->|No| RB["Reply blocked"]
    A -->|Yes| F["Fix and test"]
    C -->|Accept| F
    C -->|Reject| RN["Reply no-action"]
    F --> V["/dreamers-review --vigil"]
    V -->|"Findings, under 3 passes"| F
    V -->|Stopped early| RB
    V -->|Clean| D["/dreamers-docs, then commit"]
    D --> P{"Push approved?"}
    P -->|No| RB
    P -->|Yes| RF["Push and reply fixed"]
    RF --> Z{"Every comment in the thread fixed?"}
    Z -->|Yes| X(["Resolve the thread"])
    Z -->|No| O(["Leave it open"])
    RB --> O
    RN --> O
```

Scope questions don't hold up the other comments.
