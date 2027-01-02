# /dreamers-implement

Writes the code and its tests for one task or plan. See [SKILL.md](SKILL.md) for the exact steps.

```mermaid
flowchart TD
    I["Task or plan"] --> C["Write the least code that meets it"]
    C --> T["Test each requirement at the cheapest layer"]
    T --> V["Run type-check and tests"]
    V --> P{"Passing?"}
    P -->|"No, under 3 attempts"| F["Fix"]
    F --> V
    P -->|"No, 3 attempts used"| S(["Stop and report"])
    P -->|Yes| B["Record timings and stage changes"]
    B --> E(["Return each requirement with its test"])
```

It leaves committing, reviewing, and pushing to the caller.
