---
name: dreamers-update
description: 'Change the Dreamers system itself and validate every package.'
argument-hint: '<change>'
---

Work in the Dreamers repository.

1. Branch. Edit shared behavior in `.github/` and Codex differences in `adapters/codex/`, never generated output. Keep catalog paths stable. Add files you delete to `scripts/retired-files.txt`.
2. Cut any word that wouldn't change what the agent does.
3. Run `scripts/Test-DreamersCopilot.sh` and `scripts/Test-DreamersCodex.sh`, or their PowerShell versions.
4. Run `/dreamers-review`, fix the findings, run `/dreamers-docs`, commit, and get approval. Then run `/dreamers-pr`.
5. Back up the existing local Codex install to `.dreamers/backups/`, then refresh it with `Install-DreamersCodex.sh --force`. Report the result.
