# Support T3 Code as a host alongside Claude Code and Copilot

## Intent

Add **T3 Code** (`t3code`) as a third supported host in chantier alongside `claude` (Claude Code) and `copilot` (GitHub Copilot), so sessions running inside T3 Code (on any underlying provider such as Antigravity, Claude, Copilot, Codex, etc.) can discover chantier's skills, pass `preflight` (direct and Foreman modes), take the Chief of Staff seat, steer batches through T3 Code's MCP orchestration primitives (`t3_thread_*`, `delegate_task`, `orchestrator_capabilities`, `schedule_task`), and configure per-role models/providers in `chantier.yaml` without breaking zero-configuration defaults.

## Decisions from the grill

- **Host key (`t3code-host-Q1`):** `t3code` everywhere (`CHANTIER_HOST=t3code`, `hosts.t3code`, `references/hosts/t3code.json`, `docs/proofs/t3code.md`).
- **Detection priority (`t3code-host-Q2`):** explicit `CHANTIER_HOST` first, then `T3CODE_THREAD_ID` (`t3code`) ahead of `CLAUDE_CODE_ENTRYPOINT` (`claude`) and Copilot variables (`copilot`).
- **Models & multi-provider (`t3code-host-Q3`):** keep the existing `model:` / `escalation:` YAML schema with no closed static whitelist on `t3code`; `inherit` is the default in `config/chantier.defaults.yml`, and `<model>` or `<provider>/<model>` is accepted in `chantier.yaml`.
- **Agents & skills (`t3code-host-Q4`):** no dedicated agent wrapper folder (roles run via `delegate_task` + `$CHANTIER brief <role>`, P4 validates CLI/skills without requiring an `agents/` directory); expose the 4 skills via `~/.agents/skills/` with documentation and an install helper/command.
- **Initial scope (`t3code-host-Q5`):** both direct and Foreman modes documented in `references/hosts/t3code.json` and supported by `preflight`; real trials executed during implementation for safe T3 MCP capabilities and recorded in `docs/proofs/t3code.md`; activity/close liveness tracked by leases (same approach as Copilot); T3 multi-provider transcript cost pricing and headless `board-griller` deferred to follow-up CRs (clean refusal/message in the CLI).
