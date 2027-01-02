# Codex runtime

- Run other named Dreamers skills in this same context.
- Spawn named agents with `spawn_agent`, using the role as `agent_type`. Start parallel reviewers together, then wait for all of them.
- Give `echo` `fork_turns: "none"`.
- If agents are unavailable, follow the role's file in `../../agents/` yourself and say so.
- Ask for approvals in chat and wait.
