# /dreamers

Takes a task, plan, or manifest all the way to a PR. See [SKILL.md](SKILL.md) for the exact steps.

```mermaid
flowchart TD
    I["/dreamers input"] --> K{"What kind?"}
    K -->|Empty or help| H(["/dreamers-help"])
    K -->|Task| P["/dreamers-plan"]
    P --> G{"Approved to start?"}
    G -->|Revise| P
    G -->|Yes| B["Create branch"]
    K -->|Plans or manifest| B
    B --> D["Next plan: check it still matches the code"]
    D --> M["/dreamers-implement"]
    M --> V["/dreamers-review"]
    V --> F{"Findings?"}
    F -->|"Yes, under 3 passes"| X["Fix and retest"]
    X --> VG["/dreamers-review --vigil"]
    VG --> F
    F -->|Blocked or 3 passes used| S(["Stop and ask"])
    F -->|None| U{"Manual check needed?"}
    U -->|Yes| T["User tests"]
    T -->|Bug| X
    T -->|Approved| C["Commit"]
    U -->|No| C
    C -->|More plans| D
    C -->|Done| R["/dreamers-retro if something went wrong"]
    R --> O["/dreamers-docs, then commit"]
    O --> A{"PR approved?"}
    A -->|Yes| PR(["/dreamers-pr"])
    A -->|No| S
```

Major refactors always need your approval. Follow-up fixes get a Vigil review only.
