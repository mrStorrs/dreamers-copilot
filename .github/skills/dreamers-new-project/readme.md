# /dreamers-new-project

Takes an idea to a repo with an agreed brief. See [SKILL.md](SKILL.md) for the exact steps.

```mermaid
flowchart TD
    D["Discovery questions"] --> Q{"Research existing solutions?"}
    Q -->|Yes| R["Search and compare"]
    Q -->|No| S["Recommend a stack"]
    R --> S
    S --> SA{"Stack approved?"}
    SA -->|Revise| S
    SA -->|Yes| B["Write the brief with milestones"]
    B --> BA{"Brief approved?"}
    BA -->|Revise| B
    BA -->|Yes| G{"Repo exists?"}
    G -->|No| C["Create it, public or private"]
    G -->|Yes| P["Write project instructions"]
    C --> P
    P --> E(["Next: /dreamers-plan for the first milestone"])
```

The brief is saved to `.dreamers/atlas/project-brief.md`.
