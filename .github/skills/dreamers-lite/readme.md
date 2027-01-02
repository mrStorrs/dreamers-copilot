# /dreamers-lite

Delivers a task of any size without a planning phase. See [SKILL.md](SKILL.md) for the exact steps.

```mermaid
flowchart TD
    I["/dreamers-lite task"] --> Q["Clear up ambiguity"]
    Q --> B["Create branch"]
    B --> M["/dreamers-implement"]
    M --> V["/dreamers-review with Vigil and Hone"]
    V --> F{"Findings?"}
    F -->|"Yes, under 2 fix passes"| X["Fix"]
    X --> M
    F -->|Blocked or 2 passes used| S(["Stop and report"])
    F -->|None| D["/dreamers-docs, then commit"]
    D --> A{"PR approved?"}
    A -->|Yes| PR(["/dreamers-pr"])
    A -->|No| S
```

Major refactors always need your approval. It only switches to `/dreamers` if you ask.
