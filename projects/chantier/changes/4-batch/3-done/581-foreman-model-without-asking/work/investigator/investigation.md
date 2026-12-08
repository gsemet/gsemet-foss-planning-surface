# CR-581 investigation (before round 1, head 132e222b)

Paths are relative to the worktree. `cli/` = `skills/chantier/scripts/cli/`, `src/` = `cli/src/chantier/`.
Line numbers are those of head 132e222b. Nothing below was run against changed code.

Note on "read only": I ran `uv run --locked python -c ...` in the worktree to measure card sizes. It
created `.venv/` there (gitignored). `git status --short` is empty; no tracked file changed.
`scripts/__pycache__/` is also ignored and present (origin not established).

## 1. Smallest change

### Data and CLI

- `skills/chantier/roles.yaml` (foreman entry l.320-337): one flag on `foreman` only (for example
  `session_model: true`). `src/roles_data.py` is strict (`FIELDS`, missing AND unknown fields raise),
  so the flag must be an optional field. Add it to the header comment's field list.
- A helper (in `src/skill_roles.py`, which today keeps only roles with `first`) that appends the
  flagged roles to a host's role list, only when that list is not empty. Use it in
  `src/plugin_files.py::_by_host()` (l.305) and `src/playbook/edit.py::_roles_by_host()` (l.46).
  Leave `plugin_roles(host)` unchanged: `brief`, `chief_prompt_lines`, `review_steps`, `just roles`
  and the quiz's `known_roles` must not see the Foreman as an agent. roles.yaml has only `claude` and
  `copilot` under `hosts`; the helper must serve `t3code` too.
- `src/playbook/config.py` (`_roles` l.164, `_role` l.372): a flagged role takes only `model` and
  `effort`; `agent`, `escalation`, `skills`, `tools` get one line naming file, line, role, key.
  Pass the flagged set in (roles_data imports plugin_files, which reaches config: no cycle).
  `src/playbook/escalation.py::carry_problems` would add a second line for `escalation`: avoid it.
- `src/playbook/layers.py::_model_problems` (l.309-345): for a flagged role keep a model equal to the
  default (else its layer label is lost), never turn it into `generic` on Copilot, give it its own
  `start` value.
- `foreman:` line: a new function (in `src/playbook/lines.py` or a new module): model from the user's
  record, else the shipped defaults; effort from the effort map; layer label for a user value; no
  `agent=`, never `(its file's)`. Print it from `src/commands/rules.py` (l.109-149), with and without
  `--batch`. `team_lines` (l.243) iterates `record.playbook["roles"]`: filter flagged roles there.
- `src/playbook/effort.py` already refuses `effort` on Copilot for any role: no change expected.
- `config/chantier.defaults.yml`: `foreman` under the three hosts (claude and t3code
  `claude-sonnet-5-5` + `effort: medium`; copilot `claude-sonnet-5.5`, no effort). Header l.7 ("the
  exact identifier the role's agent file declares") and l.5 gain the session exception.

### Board

- `src/playbook/edit.py::_row` (l.144-177): for a flagged role, no agent fields (null), a data field
  the page can test (for example `session: true`), its own start word. Escalation already comes out
  `{"allowed": false}`. The row needs a `description` (take it from roles.yaml):
  `cli/tests/test_board_config.py` l.207-209 asserts every row has one.
- `src/clients/web/js/views/config.js`: `agentCell` (l.126) empty for that row; `startWord` (l.131)
  gets the new key in `js/i18n/en-board.js` (l.38) and `fr-board.js` (l.37). The page names no role.
- `src/clients/web/DESIGN.md` l.620-629 (read it first, per AGENTS.md). Addition only to the view:
  protocol 1 holds; `edit_text.py` and `board/config_api.py` already work by row name.

### Cards, host rows, docs

- `references/topics/foreman-start.md` step 4; `references/chief-of-staff.md` ("Asks first", l.12-17;
  l.22); `references/concepts.md` "Starting an agent" (l.73-128, and l.91 on the fallback restart);
  `references/foreman.md` "Starting Drivers" (l.13).
- `references/hosts/{claude-code,copilot,t3code}.json`: `start-foreman` (no model id left) and
  `models` rows (claude-code l.414). `fallback-start` unchanged.
- `docs/proofs/t3code.md` `## start-foreman` (l.8-17) was proved on 2026-12-02 with `title`,
  `message`, `workspaceStrategy` only. With `modelSelection` required, the row becomes `untested`
  unless a real start with the new parameters is seen.
- `docs/agents-and-models.md` l.222-260 (table l.234, Copilot cell), `docs/web-board.md` l.126,
  `CONTRIBUTING.md` l.179-182 (says the Foreman's model is in the host row `start-foreman`).
- Not named by the spec: `docs/tutorial-claude-code.md` l.246 ("a session of its own, which chantier
  cannot configure", about autocompact) becomes misleading: reword it.

### Eval kit (breaks without a change)

- `evals/kit/quiz.py::shipped_models()` (l.141-157) builds its own `roles_by_host` from the agent
  folders and calls `layers.read_defaults(DEFAULTS, ...)`. A shipped `foreman` entry raises
  "the shipped defaults do not read": every quiz run stops. Use the same helper.
- Then the foreman has a shipped model: l.727-737 refuses `--model` for it. Update the docstring
  (l.10-12), `SESSION_ROLES` use (l.79), `evals/kit/dry_run.py` (l.1756, l.1946-1953, l.1983-1985:
  move the `--model` cases to `chief-of-staff` or `griller`) and `evals/README.md` (~l.571-575).

### Tests

- `cli/tests/test_playbook_layers.py` l.48-91 (roles = agent files plus Foreman; shipped medium =
  four Drivers plus Foreman on claude and t3code; the Foreman has no agent file to read) and
  l.133-160 (`_efforts` also matches the `foreman:` line).
- `cli/tests/test_playbook_timing.py` l.67-68 and l.171 (`plugin_roles` + `read_defaults` would
  refuse `foreman`).
- `cli/tests/test_t3code_host.py` l.106 (view rows == `plugin_roles("t3code")`). Its l.125 "(proved)"
  is `own-session-id`, not affected.
- New, few and parametrized: the line per host default/configured; the refused keys; the view row;
  the cards hold the rule and no `start-foreman` row names a model id.

## 2. Risks and derived values

- Line limit (400, CONTRIBUTING.md l.378): `plugin_files.py` and `playbook/edit.py` are at 400,
  `config.py` 391, `layers.py` 384, `lines.py` 374. Edits there must be net-neutral or move code out.
- Byte figures: `foreman-start=2630` (`test_help_topics.py` l.57; the file is 2520 bytes LF);
  `BRIEF_BYTES` chief-of-staff 9_600 and foreman 7_000 (`test_brief_bytes.py`; each raise is recorded
  in its docstring with the CR). Cards now: chief-of-staff.md 7367, foreman.md 5040,
  concepts.md 30898 bytes LF. The owner's standing goal is less text read: keep the rule short.
- Role count: whatever counts or lists "the plugin's roles" from `roles_by_host` now holds 16:
  the refusal text listing allowed roles, the board view, the tests above, the quiz. Preflight P12
  counts configured roles only; cost and the board's Griller are not affected (read in the code).
- `test_card_homes.py` (~l.296) and `test_host_rows.py` (l.54, 99, 210-216) hold card and row
  sentences: re-run after the card edits.
- T3 rule clash: row `effort-at-start` says "start without it" when the provider has no effort
  option; spec section 3 says for the Foreman "start nothing". `start-foreman` must state its own
  rule and which provider a bare model id uses.
- T3 with no Claude provider: the shipped `claude-sonnet-5-5` is absent, so the Foreman does not
  start until configured. By design of the spec; name it in the PR.
- Claude Code: the printed start value is the alias `sonnet`; the row today passes the full id, and
  whether `start_session` takes the alias is not proved.
- A reused stopped Foreman session keeps its old model; no recorded means changes it. The card must
  say what to do when it differs (start a new one, or ask).
- A batch opened before this change (batch-34 itself) recorded no foreman effort: `playbook --batch`
  prints the model (read from the shipped defaults) and no effort. This follows "as the batch opened
  with them"; the Coder must keep that case from raising, and the card from inventing an effort.
- An older build refuses a `chantier.yaml` that holds `hosts.<host>.roles.foreman`. The running CLI
  is the main checkout's: never write the key into the real surface's configuration before the merge.
- The fallback restart sentence (concepts.md l.91, foreman-start) must agree with "model of the
  `foreman:` line": a fallback model is already a yes and replaces it. Same care for the "yes in
  this turn" heading of "Asks first" against the three cases that are already a yes.

## 3. Questions only the user can answer

None found. The specification says none is open.

## 4. Evidence plan

Kind: CLI output and configuration checks, card and host-row text, one board page row.

Before (132e222b, read from the code, to capture with the same commands): `playbook` prints no
`foreman:` line; a `chantier.yaml` with `hosts.<host>.roles.foreman` is refused as not one of the
plugin's agents.

Technique: run the worktree's code (`uv run --project "<worktree>" chantier ...`; the brief's `cli:`
line runs the main checkout), `playbook --host <host>`, against a throwaway project under the CR's
`work/scratch` (never the real surface configuration; this setup was not tried here). One log in
`evidence/`, each `foreman:` line quoted with its head SHA, paths free of the user name.

| Host | Shipped default (no key) | Configured in chantier.yaml |
|---|---|---|
| claude | `model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) effort=medium` | written model and effort, with the layer |
| t3code | `model=claude-sonnet-5-5 (claude-sonnet-5-5, claude-sonnet-5-5) effort=medium` | `<provider>/<model>`, and `inherit`, each with the layer |
| copilot | `model=claude-sonnet-5.5 (claude-sonnet-5.5, Claude Sonnet 5.5)`, no effort | written model with the layer; `effort` refused (exact line) |

Beside the table: the one-line refusals of `agent`, `escalation`, `skills`, `tools` under `foreman`;
`default` taking the value back; a user value equal to the shipped one still labelled with its layer;
`playbook --batch` of a batch opened after the change (test or scenario state) and of one opened
before; a Driver's `team:` lines unchanged.

Board: the `config.get` row for `foreman` per host, a `config.put` of its model with the written
`chantier.yaml` and `config@1` line, and a screenshot of the Models tab checked against that data
(no user name or home folder visible).

Gates (AGENTS.md): `just check`; `just eval-dry-run` (CLI `src/` and eval kit change); the pipeline's
`just scenario (ubuntu-latest)` at the PR head; the local `scenario` gate only if this CR is the top
of its part of the stack. `just mod` and the pane screenshot are not owed (no `hooks/` or `types/`).

Cannot be shown (PR Known gaps): that a Chief of Staff follows the rule; that a host honours model
and effort at a real Foreman start, unless one is seen. CI covers Linux, macOS and Windows; locally
only Windows.
