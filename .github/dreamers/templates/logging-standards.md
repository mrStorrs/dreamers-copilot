Use the project's logger, format, and levels. Never log secrets, tokens, personal data, or full request or response bodies.

- **ERROR:** unexpected failures, with the error and stack trace.
- **WARN:** recoverable problems and deprecations.
- **INFO:** startup and shutdown, requests and outbound calls with status and duration, auth events, key business events.
- **DEBUG:** enough to trace a run without a debugger: decisions, data-access counts, cache hits, retries, state changes, job progress. Mark logs in hot loops `// high-freq`.
