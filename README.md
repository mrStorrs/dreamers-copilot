# Dreamers

Skills and agents that take a task from plan to PR in Copilot CLI, Claude Code, and Codex. Each skill holds only its required steps, loops, and approval gates. Your coding tool handles the rest.

```
/dreamers <task>
  plan → approval → [implement → review → fix, up to 3x → user test] → docs → approval → PR
```

Run `/dreamers help` to choose a command. In Codex, ask for a skill by name, such as `dreamers-plan`.

## Skills

| Skill | Use it to |
|---|---|
| `dreamers` | Deliver a task, plan, or manifest |
| `dreamers-lite` | Deliver without a planning phase |
| `dreamers-plan`, `dreamers-issue` | Propose a goal and acceptance criteria, then save a plan or issue |
| `dreamers-implement` | Write code with passing tests |
| `dreamers-review` | Get read-only findings |
| `dreamers-docs` | Update docs for the branch |
| `dreamers-pr`, `dreamers-pr-resolve` | Open a PR, or handle its comments |
| `dreamers-explain` | Understand anything |
| `dreamers-find-refactors` | Turn a code audit into plans |
| `dreamers-new-project` | Go from idea to repo and milestones |
| `dreamers-instructions`, `dreamers-retro` | Improve AI instructions |
| `dreamers-add-logging`, `dreamers-cleanup-comments`, `dreamers-clean-work` | Maintain a project |
| `dreamers-update` | Change Dreamers itself |

## Agents

| Agent | Role | Reviews |
|---|---|---|
| Vigil | Everything in one pass | Lite changes, reruns |
| Sentinel | Correctness, security, maintainability | Standard, complex |
| Probe | Test coverage | Standard, complex |
| Hone | Simplicity, architecture | Complex, `dreamers-lite` |
| Echo | Updates docs | |

## Install

Existing files are kept unless you force. Start a new session afterwards.

| Tool | Install | Target | Remove |
|---|---|---|---|
| Copilot | `./Install-Dreamers.ps1 -Force` | `~/.copilot` | `./Remove-Dreamers.ps1` |
| Claude Code | `python3 Install-DreamersClaude.py --force` | `~/.claude` | |
| Codex | `bash Install-DreamersCodex.sh --force` or `./Install-DreamersCodex.ps1 -Force` | `~/.codex` | `./Remove-DreamersCodex.ps1` |

Codex needs Python 3.11 or newer. Its installer adds a marked block to the global `AGENTS.md`, backs the file up first, and stops if `AGENTS.override.md` has content.

## Maintain

Edit `.github/`, which is the source for every package. Codex differences live in `adapters/codex/`. Installers only add and remove files in the current version, so delete leftovers from older versions by hand.

```bash
bash scripts/Test-DreamersCopilot.sh
bash scripts/Test-DreamersCodex.sh
```
