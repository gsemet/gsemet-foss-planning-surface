# Investigation, CR-654 Demo driver (round 1 of 3)

Read only. Everything below comes from reading files and `git grep` in the worktree at `0290b095`
(CR-650 and CR-640 are in the base). No test, no `just` recipe and no CLI command was run.
Paths are relative to `skills/chantier/` unless they start with a repository folder.
Files I did not open: `commands/models.py`, `tests/test_roles_data.py`, `evals/SCORECARD.md`; the
value of `TOPICS_TOTAL` and `REFERENCES_TOTAL` in `test_help_topics.py` was not read either.

## 1. Files and entry points, by "What changes" section

### 1. The role

- `roles.yaml`: replace the `demo-explorer` entry (line 330) by `demo-driver`: kind `worker`,
  `started_by: [chief-of-staff]`, `writes: none`, `unit: none`, `reply: 'demo-driver.md#Demo driver'`,
  `card: demo-driver.md`, first line `chantier demo-driver for the Chief of Staff, in the project <root>.`
  (no `of batch <batch>`; the model is the spec-critic's line), `rows: [end-turn-background,
  stop-own-background-task]`, claude tools plus `TaskStop`; copilot has no stop tool (as the Verifier).
  The new first line ends ` for the Chief of Staff, in the project <root>.`, so
  `skill_roles.chief_lines` and `plugin_files.CHIEF_SUBAGENT_LINE` pick it up with no code change.
- Agent files: `agents/demo-explorer.md` becomes `agents/demo-driver.md`;
  `com.github.copilot/agents/chantier-demo-explorer.agent.md` becomes `chantier-demo-driver.agent.md`.
  Bodies identical (`scripts/roles_check.py`, `just roles`). Claude frontmatter model equals the first
  model of the defaults (a test keeps them equal): `claude-sonnet-5-5`; copilot goes from the Luna model
  to `[Claude Sonnet 5.5, claude-sonnet-5.5]` as cr-driver; add `TaskStop` to the Claude tools.
- `config/chantier.defaults.yml`: three `demo-explorer` entries (lines 53, 108, 156) become
  `demo-driver`, alphabetical place, copied from cr-driver: claude `effort: medium`, `claude-sonnet-5-5`;
  copilot `claude-sonnet-5.5` no effort; t3code `effort: medium`, `[claude-sonnet-5-5, gemini-4-carbon,
  gpt-6.1-terra]`. (`models_of: cr-driver` exists in `roles_data.py` but the spec and the agent/defaults
  equality test want explicit rows.)
- Host rows `references/hosts/claude-code.json` (~393), `copilot.json` (~388), `t3code.json` (~420):
  the `stop-own-background-task` row `roles` list gets `demo-driver` and `chief-of-staff`. Row count stays
  58 (`test_host_rows.py` `KNOWN`). Rows naming the old role: `claude-code.json:767` (write-guard
  "Not guarded: ... the Demo explorer"), `t3code.json:133` ("A worker (demo explorer too)...").
  Row `roles` must be a subset of `plugin_roles(host) | EXTRA_ROLES`.

### 2. The brief: four new facts

- Declaration: `roles_data.py` has `FIELDS` (required) and `OPTIONAL = ("session_model", "models_of",
  "study_pr", "orchestration")`, a frozen `Role` dataclass, and `_role()` refuses unknown fields. A new
  optional field (e.g. the options a role takes) goes in `OPTIONAL`, the dataclass and its validation;
  `roles.yaml` declares them for `demo-driver`. This keeps the CLI free of any role name, as the
  CONSTITUTION asks.
- Options: `declare/brief.py` (parser: `--lease`, `--cards`, `add_offered`, `add_pass`, `--points`;
  `HELP` text). `commands/registry.py:228` is `add_pass`.
- Refusals: model on `commands/brief_points.py` (`check_points_word`, `_refuse` -> `brief: ...`, exit
  `EXIT_PRECONDITION`) and `commands/brief_once.py` (`check_pass_args`, hardcodes `verifier`). The new
  check is generic, reads the role's declared options, refuses with one line: a fact missing, a CR not
  found, the options given to another role.
- Facts printed: `commands/brief.py` `_facts()`, the fall-through for `unit: none` roles
  (`lines = [*_base(repo, batch), ...]`). Add kind, CRs, full SHA, record-carrying CR and the output
  folder `work/demo/` there. `_short_prompt` fills the first-line template from `facts.fill`.
- CR folder of the record-carrying CR: in the open batch, `commands/crs.py batch_cr()` and
  `lifecycle/stages.py cr_directory()` (`c.path`). For a CR whose batch is closed, nothing finds a folder
  by CR number today: `commands/brief_folder.py cr_folder()` serves spec roles only; the archive folder is
  recorded in `5-archives/batches/*.json` (`history.py` `close_record` / `cr_entry` line 65,
  `"archive": archive_of(c)`; read by `board/archived.py`, `board/history_page.py`). The folder is
  `<YYMMDD-HHMM>-<folder name>` (`archive_name`). `lifecycle/stages.py` has `STATE_FOLDERS`,
  `stage_layout`, `cr_folders(include_archives)`, `cr_folder_arg`: the smallest change is to reuse
  `cr_folders(include_archives=True)` before writing a new finder, to be checked by the Coder.
- Brief file: `repo.git_dir/chantier/briefs/<project>/<batch or none>/<name>-<role>.md`; the role has
  `unit: none`, so the file name needs a decision (CR-less brief): the tests' `_run` and
  `batch_helpers.points_for(role)` must supply the four options for `demo-driver`.

### 3. The card

- New `references/demo-driver.md` (heading `# Demo driver`, which `roles_check` verifies against
  `reply`), replacing `references/demo-explorer.md`.
- Wrapper bodies of the two agent files point to the card with `Your card is` and `My prompt must start
  with` (checked by `roles_check`).

### 4. The environment

- Mostly card text. The `stop-own-background-task` host rows are the only mechanical part (section 1).
- `docs/demo/README.md`: its sentence "Nothing else reads it." is now false; add the section
  "A live demo" (detached worktree at the SHA, `docs/demo/` recipe, the port, the stop).
  `scripts/docs_screenshots.py` is the model for the recipe (copy `docs/demo/` to a throwaway git repo
  with a bare origin, `Cfg.demo`, a port and a clock; `just docs-screenshots`).
- Restack by `order note`: no code; card text only (`chief-of-staff` topics).

### 5. The Chief of Staff

- Rewrite `references/topics/demo.md` (1390 bytes). Trigger in `references/topics.json` line ~1845
  ("the last PR of a stack ready to merge, 'demo'") must name `stack-ready-to-merge`; line 33 lists
  `demo-explorer` in a roles list.
- Stack-ask exception after a restack: `references/topics/merge-stack-ready.md` (3935 bytes) and
  `stack-asks.md` (2068 bytes, the one-PR rule at line 7, "the one ready CR before any stack"); possibly
  `stack-final.md`.
- Other cards naming the old role or the old trigger: `orders.md` (the sentence "end the Progress report
  with the offer of a demo of what the stack delivers", it is in `topics/` or the status layout; the
  text read was the "Orders" topic), `status-layout.md:61`, `topics/direct-mode-accept.md:7` (forbids the
  demo while the batch runs), `topics/config.md:7` (own subagents list and the `demo:` pointer text),
  `topics/pr-extras.md:9`, `concepts.md:122` (first-lines table) and `:151` (roles that never escalate),
  `routing.md:29`, `chief-of-staff.md` (9299 bytes; "demo" at lines 27 (an issue-ticket demo, a different
  meaning) and 54 (rare cases)), `batch-pause.md`, `release-chief-approve.md`, `batch-close.md`,
  `factory.md` (points 9 and 10). Not every one needs an edit: the Coder greps `demo` and keeps the issue
  ticket-demo meaning (`ticket-summary*.md`, `session-shell.md`, `worker-shell.md`) untouched.

### 6. Release driver

No change (spec says so). Check only that `release-driver` has no `demo` text.

### 7. The `demo:` pointer

- `plugin_files.py`: `SECTION_POINTERS = ("planning", "release")` becomes `("planning", "release", "demo")`;
  the `review_steps()` docstring ("every `- name: ...` entry there but `planning:`, `release:` and one named
  like a role") follows.
- `AGENTS.md` `chantier` section gets `` - demo: `docs/demo/README.md`, "A live demo" `` (code, not a
  link, so `chantier rules` does not load the file). AGENTS.md is 16,764 bytes / 153 lines; cap
  500 lines / 18,000 bytes in `test_help_topics.py`; about 1,200 bytes of headroom.
- `references/topics/config.md:7` describes the pointers.

### 8. `demo-explorer` removal, C21, D24

- `git grep -n demo-explorer` list (outside records that stay): `.agents/guidelines/screenshots.guidelines.md:3`,
  `CONTRIBUTING.md:68` (card file list), `docs/agents-and-models.md:306` (table row "Investigator, Demo
  explorer"), `docs/how-chantier-works-texts.md` (3, 80, 83, 84) and `docs/how-chantier-works.svg`
  (3, 72, 75, 76) (the SVG is the generated diagram; regenerate or edit by the project's own recipe),
  `evals/copilot/RUNBOOK.md:62`, `evals/kit/audit.py:70` (comment), `evals/kit/copilot_models.py:47`
  (`ROLES`), `evals/kit/dry_run.py:1771` (`FLOOR`, rule 8: `["demo-explorer", "verifier"]`),
  `evals/quiz/demo-explorer/floor-8-demo-explorer-capture.json` (moves to `evals/quiz/demo-driver/`).
  Records stay: `docs/release-notes/`, `docs/proofs/`, `evals/results/`.
- C21 (`docs/protective-rules.md:63`, `held`) quotes `topics/demo.md` ("It never starts an implementation:
  no commit, push, PR, or write in a CR's worktree." and "Prepare any fixture outside the repository's
  tracked files and remove it at the end.") and `chief-of-staff.md` "let a subagent implement". The quotes
  must follow the new texts, and `demo-driver.md` joins as a source. No test names C21 by number
  (`git grep` found none); `test_card_homes.py` holds `STARTERS` (includes `topics/demo.md`, line 384),
  `FLOOR`, `HOMES`, `RULE_PAGES`.
- D24 (old `demo-explorer` entries in a `chantier.yaml` ignored with a warning): the hook is
  `playbook/config.py` `_roles()` (`if role not in roles: bad(rline, 'role "..." is not one of the plugin\'s
  roles: ...')`). A known-gone name must be dropped with a warning
  (`role "demo-explorer" is gone, ignored: set its models under "demo-driver"`, naming file and line), any
  other unknown name stays refused. The gone names are data: a new top-level entry in `roles.yaml`, read by
  `roles_data._load` (today it reads only `version` and `roles`) and `skill_roles._all`. The dropped role
  must also leave the merged tree before `typed` / `_model_problems`: `playbook/layers.py`
  (`read_defaults`, `read_user`, `_checked`, `merge`, `judge`, `load`, all take `roles_by_host`).
  Writers must accept a file that still holds the old key: `playbook/edit_write.py` (`models set`, board
  saves via `layers.read_text`, `_candidate`, `judge`). Warning channels: `commands/rules.py` (prints
  `timing_warnings` and `context.context_warnings`), `commands/models.py` (not read), the board
  Configuration page (`playbook/edit.py config_view`, `edit_views.context_warnings`).
  A test is `tests/test_playbook_config.py` (line 65 comment names the Demo explorer).

### 9. AGENTS.md and CONSTITUTION overlaps

- CONSTITUTION.md (39,260 bytes), `### brief` paragraph (line ~408): add the Demo driver's four facts and
  the generic declaration in `roles.yaml`; rank equal to AGENTS.md; read by section.
- AGENTS.md: only the `demo:` line (section 7). Nothing from CR-650's moved paragraphs is to be re-added to
  it. AGENTS.md "no setup" bullet: the demo environment writes nothing in the repository (detached
  worktree, outside the CR's tree), so no new written file unless `work/demo/` in the CR folder is counted:
  it is under the planning folder, already named ("chantier writes only in the planning folder"), but the
  CONSTITUTION line of what `brief` prints may need the new folder named.

### Cost code

`commands/cost/command.py` `GRILL_ROLES`, `costs/sessions.py`, `costs/transcripts.py` know only
`spec-writer` and `spec-critic`: no change.

### Tests to update (in-process pytest)

- `test_plugin_files.py`: line 42 `WORKERS` and line 234 parametrize name `demo-explorer`; `HOST_TOOLS`
  already holds `TaskStop`.
- `test_brief.py`: line 107 (roles with no unit), line 270 `ASKS_A_PATH = (*WORKERS, "demo-explorer")`;
  `_run` uses `batch_helpers.points_for(role)`, which returns args for `retro-critic` only and must supply
  the four options for `demo-driver`. New tests: facts, the three refusals, the archived CR.
- `test_brief_bytes.py`: `BRIEF_BYTES["demo-explorer"] = 3_000` renamed, new size.
- `test_model_lists.py`: `T3` (`dict.fromkeys(["investigator","demo-explorer"], LOOK)`) and `COPILOT`
  (`"gpt-5.6-luna": "demo-explorer investigator"`): `demo-driver` moves to the cr-driver groups.
- `test_help_topics.py`: `TOPICS_TOTAL`, `REFERENCES_TOTAL` (caps on `references/topics` and `references`),
  `AGENTS_LINES, AGENTS_BYTES = 500, 18_000`. A new card and a rewritten topic may force a raise of the
  caps: decide the figure from the measured total, never from a guess.
- `test_card_homes.py`, `test_host_rows.py`, `test_roles_data.py` (not read), `test_playbook_config.py`.
- `evals/quiz/`: format `evals/quiz/<role>/<id>.json`, keys `id` (= file stem), `role` (= folder), `rules`,
  `situation`, `expected`; `rules` matches `floor-(1-10)`, `R-\d{3}` or a `J\d+` row of
  `evals/SCORECARD.md` (not read). No `R-nnn` appears in the docs, so use `floor-*`.

## 2. Smallest change

1. Role data (`roles.yaml`, defaults, the two agent files, three host-row lists) and the gone-role
   declaration.
2. A generic optional `roles.yaml` field for brief options plus one check and four printed lines in
   `brief`; one finder for the archived CR's folder.
3. D24 warning in `playbook/config.py` (and the layers/edit paths that call it).
4. Cards: new `demo-driver.md`, rewritten `topics/demo.md`, short edits where the old role or trigger is
   named; `docs/demo/README.md` section; `AGENTS.md` one line; `SECTION_POINTERS`.
5. Renames in docs and evals; quiz cases; test updates.

## 3. Risks

- **Derived values.** After changing a size or a value, search for the old value. Sizes and counts that
  other code measures: `BRIEF_BYTES["demo-explorer"] = 3_000`, `TOPICS_TOTAL`, `REFERENCES_TOTAL`,
  `AGENTS_BYTES` (18,000, about 1,200 free), `KNOWN = 58` host rows, `FLOOR` rule 8 in
  `evals/kit/dry_run.py`, `evals/kit/copilot_models.py ROLES`, the model equality between agent files and
  defaults, the `how-chantier-works` text/SVG pair, the first-lines table in `concepts.md:122`.
- **Brief with no unit.** Every test that loops over all roles and calls `brief` with no unit breaks until
  `points_for` supplies the options; `Role` is frozen and `_role()` refuses extras, so the new field must be
  added in all four places (OPTIONAL, dataclass, validation, `roles_check`/`skill_roles` if they enumerate
  fields).
- **Archived CR lookup.** Nothing finds an archived CR's folder by number; `close_archive.batch_files()`
  deletes everything in `4-batch/` but the three state folders, so `4-batch/demo/` would die at close, while
  `work/demo/record.md` in the CR folder moves to `5-archives/` with it. A CR whose archive was not
  recorded (older batches) needs a one-line refusal, not a crash.
- **D24 reaches many readers.** `_roles()` is called by `layers`, `edit_write` (models set and board saves)
  and the Configuration page; a warning printed twice, or a refusal on one path only, is the likely defect.
  Warning must show once in `rules` and `models` and on the board page.
- **First line change.** The old first line carried `of batch <batch>`; the new one is batch-less, so
  `brief` must still accept a call with no open batch (`unit: none`, batch `none` folder name).
- **Do not touch the ticket-demo meaning** in `ticket-summary*.md`, `session-shell.md`, `worker-shell.md`.
- **Card sizes.** `chief-of-staff.md` is 9,299 bytes; extra text there risks the cap; put the offer in
  `topics/demo.md`.
- **Both hosts.** Agent files change on Claude and Copilot together, bodies identical.
- **`CONSTITUTION.md`** is a project rule of the same rank as AGENTS.md: the `### brief` paragraph edit is
  required, not optional (a new brief option and a new read of archived records).
- **Release driver** and **no new order kind**: the spec forbids a new command or order kind; any urge to add
  one is a spec question.

## 4. Questions only the user can answer

None. The spec's D1-D31 settle the behaviour. Two items left to the Coder and the Critic, not to the user:
the file name of a unit-less brief (decided by the existing `unit: none` pattern), and whether the
archive finder is a new function or `cr_folders(include_archives=True)` (a code choice).

## 5. Evidence plan

Kind of change: roles data, a CLI option check, a config warning, cards and docs. Mostly text and command
output; nothing to see on a page, so no screenshot (the screenshots guideline applies to a visible change,
and the Configuration page's warning line is the one candidate: show it only if the Coder wires it there).

What shows it, before and after, with the technique:

| Claim | Before | After | Technique |
|---|---|---|---|
| `brief demo-driver` prints first line, the cr-driver model lists, the `stop-own-background-task` row on the three hosts, the four facts and `work/demo/` | refused: no such role | printed output | CLI run in a prepared state, captured as text in the PR |
| Refusals: a fact missing, a CR not found, the options given to another role | none | one line each, exact text | in-process pytest (parametrized), exact text pasted |
| Output folder follows the CR through `2-actives`, `3-done`, `5-archives` | no lookup | the right folder each time | pytest on a prepared state (spec evidence 7) |
| D24: one warning in `rules`, `models`, no refusal; another unknown role still refused | refused with "not one of the plugin's roles" | warning once, run goes on | pytest on a `chantier.yaml` with `demo-explorer`; command output |
| `rules` does not load `docs/demo/README.md`; a `- demo:` line gives no review step in a Driver's brief | n/a | as said | pytest or CLI run on the repository's own AGENTS.md |
| No `demo-explorer` left outside records | grep list above | empty grep | `git grep -n demo-explorer` outside `docs/release-notes`, `docs/proofs`, `evals/results` (spec evidence 6) |
| Role wrappers and data agree | green | green | `just roles` |
| Quiz cases for the Chief of Staff and the Demo driver | none | files under `evals/quiz/chief-of-staff/` and `evals/quiz/demo-driver/` with `floor-*` rules | `just` quiz format test (a loader checks keys and rule ids) |
| A live demo follows the "A live demo" recipe from a detached worktree and the port is silent after the stop | none | the Verifier follows the section | the Verifier at the CR's head; port check before and after (spec evidence 9) |

Gates: `just check-changed <base>` for each worker; `just check` jobs of the three systems and
`just eval-dry-run` (ubuntu, Windows) at the PR head; a change to the cards or the CLI owes the long gate
`just scenario` on ubuntu, and, for the CR on top of the stack, the local Windows run
(`chantier gate <cr> scenario`). No `hooks/` or `types/` change, so no `just mod`.

What cannot be shown: a real demo on any host (the first one comes after the merge, D25); whether a host
keeps a background server alive between turns, and whether `TaskStop` or the Copilot host really stops it
(untested; say so in the PR); the cost of a demo (no cost code change, so no figure).
