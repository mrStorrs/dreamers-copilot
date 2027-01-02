# /dreamers-cleanup-comments

Fixes comments that break the Dreamers comment rules. See [SKILL.md](SKILL.md) for the exact steps.

```mermaid
flowchart TD
    I["Scope, or all source"] --> F["Find violations and count by type"]
    F --> A{"Changes approved?"}
    A -->|No| S(["Stop, nothing changed"])
    A -->|Yes| X["Apply, then run the type-check"]
    X --> Q{"Vigil review?"}
    Q -->|Yes| V["/dreamers-review --vigil"]
    Q -->|No| C(["Commit without pushing"])
    V --> C
```

Only comments change, never logic.
