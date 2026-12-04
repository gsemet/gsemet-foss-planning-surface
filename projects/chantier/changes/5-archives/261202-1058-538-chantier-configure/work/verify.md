# CR-538 verification

Head: 89aecc5600ba9e6f3a3fc5446a5d51824b6d4fab

PR https://github.com/gsemet/chantier/pull/515 (draft), `gh pr view 515 --json headRefOid` ->
`89aecc5600ba9e6f3a3fc5446a5d51824b6d4fab`, base `chantier/batch-33/cr-536-a-griller-s-brief-states-its-session-tit`.

This head is a conflict-resolved restack of the CR (patch `fd6529ab`, judged VERIFIED before) onto a new base
(`691f916c` -> `6bf92dc1`). `git range-diff fd6529ab~1..fd6529ab 89aecc56~1..89aecc56` shows the patch changed
in the cards, `test_brief_bytes.py` and `topics/config.md`; `git diff --name-only 691f916c 6bf92dc1` shows the
base brought ~150 changed files, among them `AGENTS.md`, `CONTRIBUTING.md`, `concepts.md`, `foreman.md`,
`hosts/t3code.json`, `topics/direct-mode-back.md`, `foreman-start.md`, `commands/brief.py`, `playbook/lines.py`,
`roles.yaml`, `test_brief_bytes.py`. Every claim below touches one of them, so every claim is judged again at
`89aecc56`, none is carried. Method: the worktree's CLI, `uv run --no-sync --project <worktree> chantier`
(written `chantier`), on throwaway repositories under `<CR folder>/work/scratch/v/` (removed afterwards), never
the live planning folder; host by `CHANTIER_HOST`. Worktree `git status --short` empty before and after.
`just check` ran here at the head (claim 10). Not run: `just eval-dry-run` and the long gate (the gate is waived,
O-11, stack: validated by CR-548; the dry-run log in the facts is at `fd6529a`).

## 1. The `fallback` key: accepted, refused with file, line and reason. PASS

SHA 89aecc56. Scratch external surface `s/` (project `demo`, repository layer `projects/demo/.repo/chantier.yaml`),
`chantier --project projects/demo playbook | grep ...`:

```
== claude [sonnet, haiku]  -> fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]  exit 0
== copilot [claude-sonnet-5.5, gpt-5.3-codex] -> fallback: claude-sonnet-5.5 (claude-sonnet-5.5, Claude Sonnet 5.5), gpt-5.3-codex (gpt-5.3-codex, GPT-5.3-Codex) [repository]  exit 0
== t3code [openai/gpt-5, sonnet] -> fallback: openai/gpt-5 (openai/gpt-5, openai/gpt-5), sonnet (sonnet, sonnet) [repository]  exit 0
== empty []        projects/demo/.repo/chantier.yaml:3: hosts.claude.fallback: is a list of one or more models: `[a, b]` or `- a` lines   exit 2
== scalar sonnet   projects/demo/.repo/chantier.yaml:3: hosts.claude.fallback: is a list of one or more models: `[a, b]` or `- a` lines   exit 2
== [sonnet, claude-sonnet-5-5]  projects/demo/.repo/chantier.yaml:3: hosts.claude.fallback: "claude-sonnet-5-5" is listed twice (claude-sonnet-5-5)   exit 2
== [sonnet, gpt-9] projects/demo/.repo/chantier.yaml:3: hosts.claude.fallback: model "gpt-9" is unknown on Claude Code; known: claude-opus-5-5 (Claude Opus 5.5), claude-sonnet-5-5 (Claude Sonnet 5.5), claude-haiku-5-5 (Claude Haiku 5.5)   exit 2
== t3code [inherit] projects/demo/.repo/chantier.yaml:3: hosts.t3code.fallback: "inherit" is the parent's own model on T3 Code: a fallback names another model   exit 2
== fallbacks: [sonnet] projects/demo/.repo/chantier.yaml:3: host "claude": unknown key "fallbacks": one of roles, timing, fallback   exit 2
```

## 2. Layers and `default`. PASS

SHA 89aecc56. Files: root `chantier.yaml` (surface), `projects/demo/chantier.yaml` (surface project),
`projects/demo/.repo/chantier.yaml` (repository); `CHANTIER_HOST=claude chantier --project projects/demo playbook | tail -1`:

```
one layer   root=[sonnet, haiku]                              -> fallback: sonnet (...), haiku (...) [surface]
replaced    root=[sonnet, haiku] project=[haiku]               -> fallback: haiku (claude-haiku-5-5, Claude Haiku 5.5) [surface project]
repo wins   root=[sonnet] project=[haiku] repo=[opus, sonnet]  -> fallback: opus (...), sonnet (...) [repository]
default     root=[sonnet] project=[haiku] repo=default          -> fallback: (none)
null        same with null                                      -> fallback: (none)
tilde       root=[sonnet] repo=~                                -> fallback: (none)
set after   root=[sonnet] project=default repo=[haiku]          -> fallback: haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]
host reset  root=[sonnet], repo `hosts: claude: ~`              -> fallback: (none)
```

## 3. `playbook`'s `fallback:` line per host, right after `escalate:`. PASS

SHA 89aecc56. Shipped defaults, no user file (`... playbook | grep -E "^(escalate|fallback)"`): claude, copilot and
t3code each print their `escalate:` line then `fallback: (none)`. With a list on each host and
`hosts.copilot.roles.coder.agent: my-coder`:

```
== claude   fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]
== copilot  coder: agent=my-coder [repository] model=(its file's)
            fallback: claude-sonnet-5.5 (...), gpt-5.3-codex (gpt-5.3-codex, GPT-5.3-Codex) [repository]; no fallback for coder: its own agent
== t3code   fallback: openai/gpt-5 (openai/gpt-5, openai/gpt-5), sonnet (sonnet, sonnet) [repository]
```

## 4. The live read: batch opened, then the list added; briefs and record unchanged. PASS

SHA 89aecc56. Scratch in-project repository `m/` with a bare origin (`CHANTIER_HOST=claude`):

```
$ chantier open --default-branch main        -> opened batch-01 on claude: no CR, paused, 4 slots, parallel, steering foreman
$ chantier order add --note .agents/changes/3-ready/001-probe --batch batch-01   -> added CR-101, queued
$ chantier foreman set probe-session --batch batch-01 --epoch 1
$ chantier take CR-101 --batch batch-01 --epoch 1   -> lease: 1 ...
$ chantier playbook --batch batch-01 | tail -1      -> fallback: (none)
$ chantier brief cr-driver CR-101 --lease 1 --batch batch-01 ; sha256sum <brief> batch.json
c9b4054bc7126d970285bfb807866f9a7ae5bf34aaf3c21de53f5123160c1e89 *.git/chantier/briefs/m/batch-01/CR-101-cr-driver.md
5b20c973755bd5ac0cf5d4d98dbb36bf23c64b51694a19a5a33486a497b30bd7 *.agents/changes/4-batch/batch.json
```

Then `chantier.yaml` = `hosts.claude.fallback: [sonnet, haiku]`:

```
$ chantier playbook --batch batch-01 | tail -1
fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]
$ chantier brief cr-driver CR-101 --lease 1 --batch batch-01 ; sha256sum ...   (the same two hashes)
$ cmp <brief> <copy before>  -> brief bytes identical
$ grep -c -i fallback .agents/changes/4-batch/batch.json -> 0
$ grep -n -i "fallback\|sonnet\|haiku" <brief> -> 42:3. No fallback but the user's own list.   (the floor only)
```

Invalid list under `--batch`: `fallback: not readable: chantier.yaml:3: hosts.claude.fallback: "sonnet" is listed
twice (claude-sonnet-5-5)` and `... is a list of one or more models: ...` (exit 0 each). Without `--batch` the same
file is refused: `playbook: the configuration (chantier.yaml) is not valid (1 problems)`, exit 2.
`test_brief_bytes.py::test_a_fallback_list_adds_nothing_to_a_brief[cr-driver|foreman]` PASSED (claim 5's run).

## 5. The board's save keeps the list and judges it. PASS

SHA 89aecc56. From `skills/chantier/scripts/cli`:
`uv run --no-sync pytest -v -p no:cacheprovider -k fallback tests/test_board_config.py tests/test_playbook_edit.py ...`:

```
test_board_config.py::test_the_configuration_is_written_or_refused_through_the_cli[keeps fallback] PASSED
test_board_config.py::test_the_configuration_is_written_or_refused_through_the_cli[bad fallback] PASSED
test_playbook_edit.py::test_the_surface_file_edit_keeps_comments_and_removes_what_it_empties[start3-...fallback...] PASSED
test_playbook_edit.py::test_a_save_judges_the_fallback_list_the_file_holds_and_writes_nothing_on_a_bad_one PASSED
================ 15 passed, 83 deselected in 70.33s ================   (the -k fallback tests of five files)
```

## 6. Floor 3. PASS

SHA 89aecc56.

```
$ grep -n "^3\." skills/chantier/references/floor.md   -> 7:3. No fallback but the user's own list.
$ grep -n '3: "' skills/chantier/scripts/cli/tests/test_card_homes.py -> 18:    3: "No fallback but the user's own list.",
```

Floor 3 is in the Driver's brief (claim 4, line 42).

## 7. The rule files: no bare "No fallback" where the exception applies; "Not edited" files still say it. PASS

SHA 89aecc56.

```
AGENTS.md:377:- No fallback but the user's own `fallback` list: when a limit refuses a model, the next model of the list the user wrote ... and nothing else; no look-alike model, tool or agent chosen by chantier and no workaround ...
CONTRIBUTING.md:197:The design rule that shapes everything: **no fallback** but the user's own list. ...
docs/agents-and-models.md:3: ... the fallback models you list for a limit, and the no-fallback rule.
docs/agents-and-models.md:185:**No fallback but your own list:** if a host refuses a model, a tool or an agent, chantier stops ...
docs/agents-and-models.md:126:## Fallbacks      (docs/web-board.md links it as `agents-and-models.md#fallbacks`)
docs/protective-rules.md:116:| A10 | A second refused start of a worker is never retried without its model or with a model the user did not list. | `held` | floor 3 "No fallback but the user's own list."; `concepts.md` "never retried without the model or with another, but the user's `fallback` list, for a limit" |
```

Not edited, unchanged (`git diff --stat HEAD~1 HEAD -- review-step.md docs/hosts.md connectors/__init__.py topics/grill-critic.md topics/grill-options.md`:
empty) and still saying it: `review-step.md:5 ... No fallback.`, `connectors/__init__.py:27 ... no fallback.`,
`concepts.md:153 ... no stop, no look-alike`, `AGENTS.md:80 ... not a fallback)`.
`test_card_homes.py::test_no_fallback_states_the_users_list_where_the_exception_applies[AGENTS.md|CONTRIBUTING.md|docs/agents-and-models.md|docs/protective-rules.md|review-step.md|docs/hosts.md]` PASSED (all six).

## 8. The switch rule is in concepts.md once; host-turn-end.md and the pointer cards. PASS

SHA 89aecc56. `concepts.md` line 80 gains "but the user's `fallback` list, for a limit (below)" and lines 84-92 hold one
block: the parent-only rule, "When" (limit text only, floor 9 otherwise), "How" (`playbook`, live `fallback:` line,
first model not yet refused, list exhausted or `(none)` stops), the host failure restart that counts as the one
restart, "Said, never silent" (`note <cr> "fallback: <role> on <model as printed>; <preferred model> refused: <exact text>"`),
"The return", "The Foreman" (new Foreman of the next number, `help foreman-start`, `Resume:` line as `help direct-mode`
gives it; `topics/direct-mode-back.md:5` holds `Resume:`), "The user's own sessions ... never switch".
`topics/host-turn-end.md:15-18`: "For a limit, restart the Foreman on the next model of the user's `fallback` list ...
and tell the user afterwards; for any other error, or no list, tell the user in one line ... and start nothing.
**Unproved**."; `grep -n "nothing started or restarted"` on it: no match. `chief-of-staff.md:43`: "Your own session refused
for a limit: ... name the first model of `playbook`'s `fallback:` line in one sentence ("resume on `<model>`"); start
nothing, change no model." One sentence each in `trouble-worker.md`, `lost-restart.md`, `escalation.md`, `config.md`
(`git diff -U0`). The "When" bullet uses the new base's host-row pointer style (`$CHANTIER host fallback-start`).

## 9. The three `fallback-start` host rows. PASS

SHA 89aecc56. `CHANTIER_HOST=<h> chantier --project projects/demo host fallback-start` for claude, copilot, t3code: each
prints `fallback-start: Start the next model of the user's fallback list (untested)`, a line on how a limit reads
("no wording of it was observed here"), the start means (Claude Code: `model` of `Agent`, see `model-at-start`; Copilot:
generic agent with the start value; T3 Code: `delegate_task` `target.model` / `providerInstanceId` and `model`), the
Foreman start (`start_session` / `create_session` / `t3_thread_launch` `modelSelection`, see `start-foreman`) and ends
`This path was never tried for real here.`
`test_host_rows.py::test_the_fallback_start_row_is_on_every_host_untested_and_says_so_through_host[claude|copilot|t3code]` PASSED.

## 10. `just check` and the CR's tests at the head. PASS

SHA 89aecc56. `just check` in the worktree, log `verifier/evidence/check-89aecc5.log`:

```
ruff format --check: 824 files already formatted   |  ruff check: All checks passed!
mypy: Success: no issues found in 575 source files |  uv lock --check ok | biome: Checked 189 files. No fixes applied.
pytest -q -n auto --dist worksteal: 3250 passed, 39 skipped in 369.12s (0:06:09)
release-notes: docs/release-notes/2026-11-23-v0.15.1/release-notes.md ok
exit 0
```

`just check` ran on this machine (Windows) only.

## 11. The PR description matches the diff and its proofs name this head. PASS (re-judged, fourth pass)
SHA 89aecc56 (re-judged; the head is unchanged, `git rev-parse HEAD` and `gh pr view 515 --json headRefOid` both
`89aecc5600ba9e6f3a3fc5446a5d51824b6d4fab`; `gh run view 46826847587 --json headSha,conclusion` -> same SHA, `success`;
`gh pr checks 515`: just check on three systems, eval-dry-run and scenario all pass). The live body
(`verifier/evidence/pr-body-live2.md`) equals `work/pr-body.md` apart from one trailing blank line.

Fixed since the earlier pass, checked:
- `git diff HEAD~1 HEAD -- .../test_brief_bytes.py | grep -E '^[-+] +"'`: `debugger 3_700 -> 3_800`, `verifier 5_500 ->
  5_600`, `chief-of-staff 8_900 -> 9_100`, `foreman 6_700 -> 6_800`: four ceilings, as the description now says.
- The Test plan's proofs name `89aecc5` (gates, evidence, CI) or `carried from fd6529a: <reason>` (the local dry run,
  the review); the Verified box is unchecked, pending. Known gaps still true; no `hooks/`, `types/` or `status.py` change
  in `git diff HEAD~1 HEAD --name-only`, so no screenshot owed.

RE-JUDGED (third pass), SHA 89aecc5600ba9e6f3a3fc5446a5d51824b6d4fab (head unchanged: `git rev-parse HEAD` and
`gh pr view 515 --json headRefOid --jq .headRefOid` both print it). The live body, `gh pr view 515 --json body --jq .body`,
saved to `scratch/forge-body.md`, equals `work/pr-body.md` apart from one trailing blank line (`diff` with CRs stripped).

Fixed since the second pass, checked in the live body:
- `grep -n -i "verifier\|inspector\|driver\|coder\|investigator\|debugger\|conflict.resolver\|spec-\|STALE\|UNVERIFIED\|CR-5\|batch-3"`
  on it matches only line 51 ("debugger 3,800, verifier 5,600": the `test_brief_bytes.py` ceilings are names of briefs the
  diff changes, product terms) and line 92 (Internal references: "CR-538 ... (batch-33)"). The Test plan no longer names
  the Verifier as the doer, and the parenthesis narrating the earlier pass is gone.
- Layout, proofs, Known gaps, the SHAs: unchanged and still right (sections in order, fold with blank lines, nothing after
  `</details>`, every Test plan proof names `89aecc5` or `carried from fd6529a: <reason>`, Verified box unchecked, no
  screenshot owed).

STILL FAILS (`help verifier-description`, "inconsistent with ... internal reference"; `pr-template.md` line 14: "no batch,
round or order" outside Internal references):
- Test plan, "Review" bullet (body line 86): "approved at `691f916` (round diff)". "round" is the process term the template
  forbids outside Internal references; the parenthesis adds nothing a reader of the PR needs.
The Driver drops "(round diff)" from that bullet (for example "Review: approved at `691f916`, committed as `fd6529a`; ..."),
then a later pass says VERIFIED. Claims 1 to 10 are unaffected: the head is the one they were judged at.

RE-JUDGED (fourth pass), SHA 89aecc5600ba9e6f3a3fc5446a5d51824b6d4fab. Head unchanged: `git rev-parse HEAD` and
`gh pr view 515 --json headRefOid -q .headRefOid` both print it. Live body, `gh pr view 515 --json body -q .body`
saved to `scratch/forge-body.md`; `diff` against `work/pr-body.md` with CRs stripped: only one trailing blank line.

The failing phrase is gone: `grep -c -i "round diff\|(round" scratch/forge-body.md` -> 0; `grep -n -i "round"` -> no line.
The Review bullet now reads "Review: approved at `691f916`, committed as `fd6529a`; carried from `fd6529a`: ...".
Whole description read again against `pr-template.md` ("The rules", "The audit") and `help verifier-description`:
- `grep -n -i "round|batch|order|verifier|inspector|driver|coder|foreman|chief|griller|STALE|UNVERIFIED|CR-"`: line 40
  (Chief of Staff, Griller) and line 74 (Foreman) are product terms of the change (the cards `chief-of-staff.md` and the
  foreman start/brief are in the diff, defined by their sentence); line 51 names briefs whose ceilings the diff changes;
  "batch record" (lines 37, 83) is the product's own record the feature leaves untouched (claim 4); line 92 is Internal
  references. No role is the doer of the work, no CR/batch id outside Internal references, no STALE, no UNVERIFIED mark.
- Sections in template order (Summary, Deliverables, Blast radius, Autonomous decisions, Known gaps visible; fold with
  Changes, Human decisions, Impacts, Test plan, Internal references; blank line after `</summary>` and before `</details>`,
  nothing after). Deliverables has a sequence diagram, a config sketch and the printed line; names checked in claims 1 to 10.
- Test plan proofs name `89aecc5` or `carried from fd6529a: <reason>`; Verified box unchecked; CI claim matches
  `gh pr checks 515`. Known gaps: the untried switch and the board page, both true; no image attached.

VERIFIED
