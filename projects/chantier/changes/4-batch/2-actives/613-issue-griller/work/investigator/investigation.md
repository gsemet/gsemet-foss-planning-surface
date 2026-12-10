# CR-613 investigation, before round 1

Read at `ad127fdd` (branch = main, clean). Short paths: `CLI` = `skills/chantier/scripts/cli/src/chantier`,
`T` = `skills/chantier/scripts/cli/tests`, `REF` = `skills/chantier/references`.

## 1. Files and entry points

### Code to change

| File (lines) | What it does today | Change |
|---|---|---|
| `CLI/commands/issues.py` (143) | `on`, `off`, `show`; writes `issues.json`; `_label` reads one label | labels list, cost line, allow line; the new actions go in new modules |
| `CLI/declare/issues.py` (26) | positional `on`/`off`, `--create-label`, `NO_BATCH` | `assign claim release budget sync`, `--over --raise --posted --spend` |
| `CLI/playbook/issues_check.py`, `playbook/issues.py`, `config/chantier.defaults.yml` | `owner`, `every` | `budget: 5`, positive number, wrong value warns and keeps shipped |
| `CLI/hub/listening.py` (63) | `read`/`write`/`advance` of `issues.json` under `changes_lock` | go through the new `hub/issues_file.py` |
| `CLI/hub/lock.py` (122) | file locks, `watchers(git_dir, project)` | `chantier/issues.lock` |
| `CLI/hub/issue_comments.py` (108) | `audience()` returns `["project"]` | `session:<key>` rule |
| `CLI/hub/cycle.py` `_issues` | reads listening, comments, state | passes what `audience()` needs |
| `CLI/hub/schemas_issues.py` | text ends "for the Chief of Staff: help issues" | wrong once addressed to a Griller session; reword |
| `CLI/connectors/github.py` (210) | `has_label` (one GET), `create_label` | list labels once; create each missing one with its colour |
| `CLI/hub/watch.py` (394), `watch_reads.py`, `watch_lines.py`, `watch_cmd.py` | Chief of Staff and Foreman watchers | third kind, in a new module |
| `CLI/hub/autostart.py` `not_running_line` (:166) | used by about ten commands | print nothing for a claim-holding session (one place) |
| `CLI/commands/batch_status.py` (273, `status()` ~:197), `batch_status_since.py`, `next_advice.py` `chief_view` | status, `status --since`, plain `next` | `issue: #<n> ... chantier issues sync <folder>` line |
| `CLI/commands/brief.py` (400), `brief_start.py` (94) | role briefs, `=== start` block | `issue-griller` brief; no `agent:` line |
| `CLI/commands/models.py` (134) | `models`, `models set` | "(board-griller's list)", set refusal |
| `CLI/roles_data.py` (192), `skills/chantier/roles.yaml`, `playbook/layers.py` (396) | role data, model lists per start | `models_of`, the new role |
| `CLI/commands/allow_samples.py` | 3 `issues` samples | 6 |
| `CLI/cli.py` | output cut at 10 lines; `issues` not in `FULL_OUTPUT` | add `issues` (`show`, `on`, `sync` can pass 10 lines) |

New modules the spec names: `hub/issues_file.py`, `lifecycle/issue_sync.py`. New modules the line caps
force (names are a suggestion): `commands/issues_claims.py`, `issues_budget.py`, `issues_sync.py`,
`brief_issue.py`; `costs/issue_spend.py`; `hub/watch_issue.py`; one place for "live claim" (24 h),
used by `assign`, `claim`, `audience` and the watcher.

### Cards, host rows, docs

- New `REF/issue-griller.md`; rewrite `REF/topics/issues.md` (the acknowledge-only step is lines 15-19);
  `REF/chief-of-staff.md` (lines 25, 27, 40); `REF/concepts.md` line 14; `REF/topics.json`;
  `REF/topics/titles.md`.
- `REF/hosts/{t3code,claude-code,copilot}.json` (`start-issue-griller`; t3code `run-watcher`,
  `own-session-id`, `message-chief`); `REF/hosts/claude-code.md` line 163 (allow-rules row: rules,
  "chantier's use" and "Risk").
- `docs/configuring-a-project.md` (line 63 is the acknowledgement-only sentence),
  `docs/forge-connectors.md` (line ~31 table, line ~35 label read),
  `docs/proofs/{claude-code,copilot,t3code}.md` (not named by the spec, required by a test),
  `docs/planning-folder.md` (documents `issues.json`; not named by the spec), `AGENTS.md`.
- No web client change, no `hooks/` or `types/` change (so no `just mod`): an issue Griller is a
  thread, not a spawned agent.

## 2. Smallest change, in order

1. `hub/issues_file.py` (`read`, `update(repo, fn)`, one lock, atomic replace), then move every writer to
   it, `listening.write`/`advance` included. Take one lock only; do not keep `changes_lock` around it.
2. `issues.budget`, labels, cost and allow lines, the three samples.
3. Claims (`assign`, `claim`, `release`), `audience()`, spend (`budget`), `issue_sync` and `sync`,
   the status/next line.
4. `models_of`: alias board-griller's models, escalation, effort (and resets) to issue-griller where
   `playbook/layers.py` builds `lists.Starts`; `config_view` and the board page then need nothing new.
5. Role, card, brief, host rows, watcher third kind, topics, docs.

Reuse for spend: `costs/transcripts.py` (`transcript_path` has an any-project glob by uuid, `PRICE`),
`costs/sessions.py` `session_costs` (main and subagents; it raises on a missing file or an empty window
unless `allow_empty`), `commands/cost/pricing.py`, `costs/t3code.open_store()` with
`commands/cost/t3rows.claude_paths` (pattern: `commands/cost/chief.py` `_t3_chief`),
`costs/copilot.copilot_session_costs`.

## 3. Traps and risks

### The spec against the checks (the Driver settles these; none needs the user)

- `T/test_host_rows.py` `MIN_MEANS=2`: the spec's claude/copilot `start-issue-griller` has "one means".
  Write it as two means.
- Same file, `test_every_copilot_row_is_untested`: the spec says the copilot row is "marked proved".
  Mark it untested, or change the test.
- t3code `run-watcher`: its Monitor way already has 4 means (`MAX_MEANS=4`), the new sentence is
  157 characters, near `MAX_LINE=160`, and a means may not hold "untested" or "(Q36)" (the HISTORY
  regex bans `#<digit>`, `batch-`, `CR-`, "proved", "untested", dates). A way's mark is per way, and
  Monitor is proved. Smallest fit: a middle, untested way between Monitor and "a background command"
  (the test pins the first and last ways only). Row means are also bounded to 2..4: check the row
  after the edit.
- Capabilities must be in the same order on the three hosts, `KNOWN=55` becomes 56, `issue-griller`
  must join the valid roles (`EXTRA_ROLES`, or it is a roles.yaml role if the test reads that), and
  each proof file needs `## start-issue-griller` at the same position.

### Code

- `listening.write` writes `{schema, listening, on_at, read_at}` whole: unchanged, the hub's next
  `advance` or an `on`/`off` erases the `issues` map. The unreadable-file rewrite must be decided too.
- `autostart.session_key()` drops every character outside `[A-Za-z0-9-]`: `mcp:abc` becomes `mcpabc`.
  The key serves the lock and the audience; `sessions[].id` keeps the full id (message sending and the
  T3 store need it). `none` is never a claim.
- `hub/issue_refs.py` scans neither `5-archives` nor `6-trash`: re-finding a CR by its `issue:` line
  and `wanted` for delivered/dropped need those two stages.
- `brief`'s folder-unit path goes through `_folder`, which accepts inbox, backlog and ready only: an
  issue Griller must also be briefable for `4-batch`, `5-archives`, `6-trash`.
- `brief_start._lines` prints `agent:` for any role not in the host's session roles: it would print one
  for `issue-griller`. The role is in no host role list (`skill_roles`), so a `chantier.yaml` entry for it
  is already refused as an unknown role.
- `brief.py` is at the 400-line cap (`T/test_code_targets.py`: 400 per file, 50 per function, no import
  cycle). Also near it: `hub/schemas.py` 399, `journal.py` 397, `layers.py` 396, `watch.py` 394,
  `lifecycle/stages.py` 398. ruff: complexity 10, 5 arguments.
- Watcher third kind: no server start, no `register`, only its session's `issue-comment@1` lines, no
  seat end, no stack look, no 2 h end, no state line. The poll's `now` is monotonic; the 24 h end needs
  the wall clock (`clock.now()`). Help text and module docstring name the kind.
- `chief_view` returns early with no running batch, and `status()` refuses without one: put the
  `issue:` reminder where both paths reach it, and not on the Foreman's `--epoch` views.
- Labels: a plain `repos/<o>/<r>/labels` is one page of 30. Use `--paginate` (with `--jq`), or the
  fifth label of a large repository reads as missing.
- The spec says `issues budget` prices the Griller's sessions only: price by recorded id, not by a time
  window over the project's transcripts.

### Values derived from sizes and counts (searched for the old values)

| Value | Where | Today | After |
|---|---|---|---|
| chief-of-staff brief bytes | `T/test_brief_bytes.py` | 10400, measured 10384 | the card line passes it: raise, with the docstring sentence |
| foreman brief bytes | same | 7300, measured 7231 | recheck (shared pages) |
| `issue-griller` brief bytes | same | none | new figure |
| `help issues` bytes | `T/test_help_topics.py` `TOPIC_BYTES` | 3112 | raise; any new topic needs a figure |
| role count | `T/test_roles_data.py` | `ROLE_COUNT` 18, "18 roles, 15 wrappers" | 19, 15 wrappers |
| steering roles (first None) | same | list | add `issue-griller` |
| briefed roles | `T/test_brief.py` (`_world`, names in roles.yaml order, unwrapped set, template list) | | add it; `_world` needs a folder with an `issue:` line |
| host capabilities | `T/test_host_rows.py` | 55 | 56 |
| allow line | `T/test_issues_command.py` ~:174 (rules ~:36-41, `READ` ~:22, `Gh` stand-in ~:60) | "3 of 3", one label GET | "6 of 6", list read |
| allow table | `T/test_cli_runs.py` ~:216-232 | table column equals `SAMPLES` in order | same order, each sample matching its rule in Bash and PowerShell |

No doc states the role or capability count (searched).

### The idle figure (risk to the budget, an estimate, not measured)

T3 timing gives a 5 min cache life and a 30 min Monitor expiry, so each idle wake probably rewrites the
context cache (claude-opus-5-5, $5/MTok for a 5 min write). With about 40k tokens of context that is
about $0.20 a wake, about $10 for 48 wakes: above the $5 default budget. Measure one real idle wake from
a T3 transcript before writing the figure. If the measured 48 wakes exceed the budget, tell the user
before going on.

## 4. Tests to extend

- New `T/test_issues_griller.py` (spec).
- `test_issues_command.py`, `test_issue_comments.py`, `test_playbook_config.py`, `test_models_command.py`,
  `test_roles_data.py`, `test_brief.py`, `test_brief_bytes.py`, `test_titles.py`, `test_help_topics.py`,
  `test_host_rows.py`, `test_cli_runs.py`.
- Watcher: `test_watch_{board,events,foreman,state_line,stream}.py` with `watch_fakes.py`.
- Spend fixtures: `t3_world.py`, `cost_world.py`, `test_cost_t3code.py`, `test_cost_copilot.py`.
- Run after card edits: `test_card_homes.py` (pins card rules), `test_card_names.py`,
  `test_command_names.py`, `test_doc_pages.py`, `test_help_pages.py` (every `help <topic>` and topic file),
  `test_host_pointers.py` (every `host <cap>` names a row), `just roles` (card file exists).
  Not read: `test_store_command_table.py`, `test_surface_writes.py` (check whether new writing commands
  must be listed).
- `just eval-dry-run`: its quiz builds boots for agent-file and session roles only, so `issue-griller` is
  not quizzed; `audit.py` reads the role names from roles.yaml. No change expected.

## 5. Questions for the user

None now. One conditional: the measured idle cost over the default budget (section 3).

## 6. Evidence plan

**Kind:** CLI behaviour, cards, host rows, config, docs. No board, TUI or diagram change, so no
screenshot is required by `.agents/guidelines/screenshots.guidelines.md`; text captures in the PR. If a
new line comes out coloured, that guideline's terminal technique applies. All captures on a prepared
external surface with made-up paths and a `gh` stand-in, never a real repository.

| What | Before (base) | After (head) |
|---|---|---|
| `issues on`: labels, cost line, allow rules | one label read, old cost line, 3 rules | labels missing line, `--create-label`, budget sentence, 6 rules |
| `assign`/`claim`/`release`/`budget`/`sync`, `issues` show | unknown action | outputs, refusals and exact `gh` commands, `work/issue-state.md`, `issues.json` |
| Comment routing | audience `project` | `session:<key>` live; `project` when expired or no watcher |
| `status` / `next` reminder | none | one line per out-of-step issue |
| `brief issue-griller <folder>`, `=== start` | refused | brief and start block (board-griller's list) |
| `host start-issue-griller`, `help issues`, `models` | unknown capability, old topic | printed rows and page |
| Watcher third kind | none | fake-clock test: its lines, both ends, no server start |
| Idle price | none | one idle wake priced from a T3 transcript, in the PR description |

Gates: `just check` (the Coder: `just check-changed origin/main`), long gate `scenario`.

**Matrix**

| Axis | Cases |
|---|---|
| Host | T3 Code (Griller path, T3 store spend); Claude Code and Copilot (acknowledge only, other-host cost line, their transcript pricing) |
| `issues.budget` | shipped 5; configured, e.g. 2; invalid (warning, 5 kept) |
| Listening | off; on |
| Labels | all five; some `P` missing; `chantier` missing; more than 30 labels |
| Claim | none; assigned under 15 min unclaimed; live; expired (24 h); `--over` |
| Spend | under 80%; 80%; at the limit; after `--raise`; unreadable transcript; `mcp:` thread with a subagent |
| CR stage for `sync` | inbox, backlog Pk, ready, batch, archives, trash |

**Cannot be shown:** a real `t3_thread_launch` of an issue Griller and its brief arriving; the watcher
armed again with no batch on a real thread; posting on a real labelled issue (the Chief of Staff's,
after the merge, on the user's word); Copilot untried.
