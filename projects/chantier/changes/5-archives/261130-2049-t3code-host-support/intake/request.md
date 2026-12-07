# Support T3 Code as a host alongside Claude Code and Copilot

Add **T3 Code** as a supported host (harness) in chantier, alongside Claude Code (`claude`) and Copilot (`copilot`).

Asked by the owner, 2026-11-29, verbatim: "je veux que tu ecrives une CR toute simple pour rajouter le support de t3code comme harnais, a coté de claude code et copilot".

## Trigger

When running a session inside T3 Code (for example on Antigravity / Gemini), the `chantier` skills are not discovered because chantier is currently packaged and installed only for Claude Code (`.claude-plugin/`) and Copilot (`.github/plugin/`, `com.github.copilot/`).

## Wanted

Support T3 Code as a first-class host in chantier, on par with Claude Code and Copilot:

- **Skill discovery and install:** expose chantier's skills (`chantier`, `chief-of-staff`, `griller`, `status`) so T3 Code sessions can discover and invoke them.
- **Host reference card and proofs:** add the T3 Code host capability table (`references/hosts/`) and its proof file (`docs/proofs/`), mapping chantier's host capabilities (starting/messaging nested sessions and subagents, listing sessions, setting thread title, model selection, worktrees, wakes) onto T3 Code's MCP primitives (`t3_thread_launch`, `delegate_task`, `t3_thread_send`, `t3_thread_read`, `t3_thread_list`, `t3_thread_update`, `orchestrator_capabilities`, etc.).
- **Configuration defaults:** add a T3 Code entry under `hosts:` in `config/chantier.defaults.yml` (timing and per-role models/escalation).
- **Detection, preflight, and docs:** recognize T3 Code in `chantier preflight` / `chantier host` and document it in `docs/hosts.md`.

## Open points for the grill

- Host key naming (`t3code` vs `t3-code`).
- Packaging/install path for T3 Code skills across its underlying providers (e.g. `~/.agents/skills`, `.agents/skills`, or a T3 Code native mechanism).
- Multi-provider model configuration: T3 Code orchestrates several providers (Claude, Codex, Antigravity, ...) behind one MCP toolset (`orchestrator_capabilities` + `delegate_task` `target`), so per-role defaults may need provider + model + options.
- Initial scope of modes (direct mode only vs Foreman mode via `t3_thread_launch` / `delegate_task`) and the trials required to prove each host row.

Not grilled.
