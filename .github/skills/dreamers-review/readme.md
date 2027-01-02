# /dreamers-review

Gets read-only findings from the reviewers that fit the change. See [SKILL.md](SKILL.md) for the exact steps.

```mermaid
flowchart TD
    I["Set the scope"] --> P{"Plan given?"}
    P -->|Yes| L{"Reviewers chosen by flag, user, or plan?"}
    P -->|No| N["Infer intent, ask if unclear"]
    N --> L
    L -->|Yes| C["Use those reviewers"]
    L -->|Lite change| V["Vigil"]
    L -->|Standard change| S["Sentinel and Probe"]
    L -->|Complex change| F["Sentinel, Probe, and Hone"]
    C --> R["Run in parallel"]
    V --> R
    S --> R
    F --> R
    R --> E(["Return every finding unedited"])
```

| Flag | Effect |
|---|---|
| `--vigil` | Vigil only |
| `--full` | Sentinel, Probe, and Hone |
| `--lens <names>` | The reviewers you list, such as `vigil,hone` |
| `--branch` | Review the whole branch plus the worktree |
| `--paths <glob>` | Review matching files |

The caller decides what to fix.
