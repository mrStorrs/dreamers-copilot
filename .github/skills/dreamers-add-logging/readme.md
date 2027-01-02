# /dreamers-add-logging

Adds logging where it would help debugging later. See [SKILL.md](SKILL.md) for the exact steps.

```mermaid
flowchart TD
    I["Scope, or all source"] --> F["Find missing, weak, or unsafe logs"]
    F --> A{"Changes approved?"}
    A -->|No| S(["Stop, nothing changed"])
    A -->|Yes| X["Apply, then run the type-check and tests"]
    X --> Q{"Vigil review?"}
    Q -->|Yes| V["/dreamers-review --vigil"]
    Q -->|No| C(["Commit without pushing"])
    V --> C
```

Leaked secrets and personal data come first. It uses the logger the project already has.
