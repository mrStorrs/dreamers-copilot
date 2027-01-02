# /dreamers-find-refactors

Audits existing code and saves the refactors you approve as plans. See [SKILL.md](SKILL.md) for the exact steps.

```mermaid
flowchart TD
    I["Choose what to look for"] --> S["Split the code into sections"]
    S --> H["One Hone audit per section, in parallel"]
    H --> M["Merge findings, drop speculative ones"]
    M --> A{"Which are approved?"}
    A -->|Some or all| P(["Save as plans"])
    A -->|None| E(["Stop"])
```

It writes only under `.dreamers/` and never implements.
