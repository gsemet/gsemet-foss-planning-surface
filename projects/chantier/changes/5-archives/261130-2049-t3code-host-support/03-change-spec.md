# Change Specification: Support T3 Code (`t3code`) as a Host

## Goal

Add **T3 Code** (`t3code`) as a first-class host in chantier alongside `claude` (Claude Code) and `copilot` (GitHub Copilot), so sessions running inside T3 Code (on any provider such as Antigravity, Claude, Copilot, Codex, etc.) can discover chantier's skills, pass `preflight` in both direct and Foreman modes, take the Chief of Staff seat, steer batches through T3 Code's MCP primitives, and configure per-role models/providers in `chantier.yaml` while preserving zero-configuration defaults.

## Design Decisions

1. **Host key (`t3code-host-Q1`):** `t3code` everywhere (`CHANTIER_HOST=t3code`, `hosts.t3code`, `references/hosts/t3code.json`, `docs/proofs/t3code.md`, `chantier help --host t3code`, `chantier host`).
2. **Detection priority (`t3code-host-Q2`):** `detect_host()` checks:
   1. explicit `--host` argument or `CHANTIER_HOST` (validates against `HOSTS = ("claude", "copilot", "t3code")`);
   2. `T3CODE_THREAD_ID` → `"t3code"` (takes precedence over `CLAUDE_CODE_ENTRYPOINT` and Copilot variables when Claude or Copilot runs inside T3 Code);
   3. `CLAUDE_CODE_ENTRYPOINT` → `"claude"`;
   4. `COPILOT_CLI`, `COPILOT_AGENT_SESSION_ID`, or `AI_AGENT` starting with `github_copilot` → `"copilot"`.
   - `own_transcript("t3code")` reads `T3CODE_THREAD_ID`.
3. **Models and multi-provider configuration (`t3code-host-Q3`):**
   - Keep the existing `chantier.yaml` role schema (`agent`, `model`, `escalation`, `skills`, `tools`) unchanged.
   - `NAMED_AGENT_MODEL_AT_START["t3code"] = True` (T3 Code passes `target` directly at `delegate_task` start; roles have no separate wrapper files).
   - `config/chantier.defaults.yml` adds `hosts.t3code`:
     - `timing`: `steering_wake: 15m`, `cache_ttl: 5m`, `ci_reruns: 1`, with columns `subagent` (`cache_ttl`, `ci_reruns`) and `session` (`steering_wake`, `cache_ttl`) — matching Claude's column model without a 60m Claude cap or Copilot's whole-minute `/every` cap.
     - `roles`: all 15 plugin roles with `model: inherit` (and `escalation: inherit` on `coder`, `conflict-resolver`, `debugger`) so zero-configuration works regardless of which providers are enabled on the user's machine.
   - `playbook/models.py`: `HOST_NAMES["t3code"] = "T3 Code"`. For `t3code`, `resolve("t3code", name)` accepts:
     - `"inherit"` → `Model("inherit", "Inherit parent thread", "inherit")`;
     - any valid free-form model identifier `<model>` or `<provider>/<model>` (non-empty, contains at least one ASCII letter, no whitespace, at most one `/` with non-empty provider and model parts) → `Model(cleaned, cleaned, cleaned)`.
     - Rejects empty strings, whitespace, version-only strings (no letter), or malformed `<provider>/<model>` (empty segment or multiple slashes).
   - The web board Configuration view (`clients/web/js/views/config.js`) renders a free-text input (with placeholder `inherit` / inherited) for `model` and `escalation` when a host has an open/empty static catalog (or only `inherit`), while keeping `<select>` for `claude` and `copilot`.
4. **Agents and skills (`t3code-host-Q4`):**
   - No third agent wrapper directory: `roles_data.HOSTS` stays `("claude", "copilot")` for the hand-written wrapper check (`just roles`).
   - `plugin_roles("t3code")` reads the plugin role names (roles with `first is not None`) from `roles_data.load_roles()`, and `plugin_role_descriptions("t3code")` reads their `description` from `roles_data.load_roles()`.
   - `role_wrappers.first_line_template("t3code", role)` reads `r.first` from `roles_data.role(role)`.
   - `chief_prompt_lines("t3code", root, started_by, ...)` builds the Chief of Staff subagent first-line entries from `roles_data.load_roles()`.
   - `agent_problems("t3code")` verifies `plugin_root()` is present, `roles.yaml` loads, and `references/hosts/t3code.json` exists (no `agents/` folder check).
   - `default_agent("t3code", role)` returns `role` (used with `delegate_task` + `$CHANTIER brief <role>`).
   - Add a small helper command (`just install-t3code-skills` / `scripts/install_t3code_skills.py`) and documentation in `docs/hosts.md` and `README.md` to expose `skills/chantier`, `skills/chief-of-staff`, `skills/griller`, and `skills/status` in `~/.agents/skills/` via symlinks so `<plugin root>` (`<skill>/../..`) resolves cleanly.
5. **Modes, preflight, host reference, proofs, liveness, costs, and board-griller (`t3code-host-Q5`):**
   - **Preflight (`commands/preflight.py`):** P1 passes for `t3code` in both direct and Foreman modes when `T3CODE_THREAD_ID` is non-empty (fails with an explicit message if `T3CODE_THREAD_ID` is empty). P4 uses `agent_problems("t3code")`. P10 allow-rules remain Claude-only.
   - **Host rows (`skills/chantier/references/hosts/t3code.json`):** all 50 capabilities in the exact order of `claude-code.json`, each with 2–4 concise means lines (`<= 160` chars, no history words), mapping chantier capabilities onto T3 Code's MCP tools (`t3_thread_launch`, `t3_thread_send`, `t3_thread_read`, `t3_thread_list`, `t3_thread_update`, `t3_thread_interrupt`, `t3_thread_configure`, `delegate_task`, `task_status`, `task_cancel`, `orchestrator_capabilities`, `schedule_task`, `ask_question`, `send_to_user`, etc.).
   - **Proof file (`docs/proofs/t3code.md`):** all 50 `## <capability>` headings in matching order. Capabilities exercised in real trials during implementation are marked `proved` in `t3code.json` with their trial evidence recorded in `docs/proofs/t3code.md`; everything not exercised stays `untested`.
   - **Help topics (`references/topics.json`, `commands/help.py`, `declare/help.py`):** add `"t3code"` to `help.py`'s `HOSTS`, `declare/help.py`'s `--host` choices, and every host-map reading in `references/topics.json` (adding small `topics/host-*-t3code.md` files where appropriate and reusing `topics/host-claude-only.md` for Claude-only topics).
   - **Liveness, activity, close, and context:** like Copilot, T3 Code has no single per-agent transcript path read by chantier; `rails_idle.py` (`_lease_causes`), `commands/closing.py`, `commands/activity.py`, `commands/batch_status_orders.py`, `status/ready_line.py`, and `commands/driver.py` (`context_line`) use the non-Claude lease/not-measured path.
   - **Costs (`commands/cost/*`):** `cost_rows()` for `host == "t3code"` raises a clear `ChantierError` stating that T3 Code multi-provider cost pricing is not implemented yet (deferred to a follow-up CR); `chief_read()` returns `"not measured on this host"`; `batch_rows()` missing-transcript message names `$T3CODE_THREAD_ID`; `price_table()` returns `None` on `t3code`; `playbook/lines.py` notes prices are not used on T3 Code yet.
   - **Board Griller (`board/griller_host.py`):** refuses cleanly on `t3code` with `NOT_PROVED_T3CODE` (mentioning grilling in a T3 Code session with the Griller skill), and clears `T3CODE_THREAD_ID` in `CLEARED_ENV`.
   - **Docs:** update `docs/hosts.md`, `README.md`, and `AGENTS.md` (where host lists or setup notes appear).

## Verification

- All existing and new unit/structure tests pass via `just check` (`ruff format --check`, `ruff check`, `mypy`, `uv lock --check`, `biome check`, `pytest`, `release-notes`), plus `just eval-dry-run` (required by `AGENTS.md` for changes under `skills/chantier/scripts/cli/src/`).
- Dedicated tests in `skills/chantier/scripts/cli/tests/test_t3code_host.py` covering:
  - host detection precedence (`CHANTIER_HOST` > `T3CODE_THREAD_ID` > `CLAUDE_CODE_ENTRYPOINT` > Copilot);
  - `preflight` (direct and Foreman) passing with `T3CODE_THREAD_ID` and failing without it;
  - `playbook` and `models.resolve("t3code", ...)` for `inherit`, `<model>`, `<provider>/<model>`, and invalid values;
  - `brief chief-of-staff` and `host <capability>` on `t3code`;
  - `help --host t3code`;
  - lease-based liveness / `close`, `cost` clean refusal, and `board-griller` clean refusal on `t3code`;
  - `scripts/install_t3code_skills.py` symlink creation into a temp `~/.agents/skills`.
- Real T3 Code MCP trials recorded in `docs/proofs/t3code.md` match the `proved` / `untested` marks in `t3code.json`.
