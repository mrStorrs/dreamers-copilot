# /dreamers-explain

Explains a topic, code, document, system, or decision. See [SKILL.md](SKILL.md) for the exact steps.

```mermaid
flowchart TD
    I["Question"] --> G{"What is it about?"}
    G -->|Code or a document| L["Read it"]
    G -->|Changing or disputed facts| S["Check authoritative sources"]
    G -->|Stable knowledge| A["Direct answer first"]
    L --> A
    S --> A
    A --> D["Add only what helps: model, mechanics, example, edge cases"]
    D --> H{"Difficult topic?"}
    H -->|Yes| V(["Add an HTML page with visual examples"])
    H -->|No| E(["Answer in chat with citations"])
```

Written for a smart non-specialist unless you say otherwise.
