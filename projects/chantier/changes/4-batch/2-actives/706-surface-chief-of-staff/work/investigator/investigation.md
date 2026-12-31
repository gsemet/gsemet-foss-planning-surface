# CR-706 investigation
Smallest change: rename role data, files and every printed or card text; add read-time mapping of old values at 5 places; keep internal names; no `gone:` entry, no alias.
open: Q1 two real-session pictures cannot be retaken by an agent
open: R1 agent first lines vanish silently | R2 "Site manager" from `capitalize()` | R3 stored receipt label
open: R4 brief bytes may rise | R5 eval readers of old runs | R6 sort order changes | R7 C1 traps (split lines, `cos` names)
open: R8 C4 must run on a copy of the surface | R9 second CR must narrow the old skill name

`<cli>` = `skills/chantier/scripts/cli`, `<src>` = `<cli>/src/chantier`. All paths are in the worktree. Line numbers are at the base.
Search tools (read only, `python -I <file> <worktree> ...`), beside this file:
`search.py <wt> name|cos|chief|names [count|split|lines|forms] [path-regex]`; `group.py <wt>` (counts below); `delta.py <wt>` (card bytes).

## 1. Order of work
1. `git mv`: `skills/chief-of-staff/` -> `skills/site-manager/`; `references/chief-of-staff.md` -> `site-manager.md`; 8 topics; `evals/quiz/chief-of-staff/` -> `site-manager/` (33 files, rename the case names that hold the old name).
2. A one-off replace over text files (not committed), excluding `docs/release-notes/`, `evals/results/`, the dated text of `docs/proofs/`, `evals/kit/behaviour-fixture/` inputs, `evals/kit/sandbox-crs/`.
3. By hand: split lines, joined strings, `CoS`, lone `chief`, the readers (section 3).
4. Re-run `search.py name` and `cos`; what remains goes in the PR body with its reason (C1).

Replacements: `Chief of Staff` -> `Site Manager` (French too); `chief-of-staff` -> `site-manager` (covers command, message prefixes, roles, first lines); `chief_of_staff` -> `site_manager`; `CoS` -> `SM`; "the Chief" -> "the Site Manager"; `message-chief` -> `message-site-manager`.

## 2. Files per "What changes" item
Old-name uses (split forms included; excludes release notes, results, proofs): about 2170 in about 425 files.

| area | uses / files |
|---|---|
| references: cards and topics | 266 / 96 |
| references: `hosts/*.json`, `topics.json` | 339 / 4 |
| `roles.yaml` | 32 / 1 |
| SKILL.md files, plugin json, `scripts/` | 30 / 12 |
| `agents/` + `com.github.copilot/agents/` | 36 / 18 |
| `hooks/` | 9 / 2 |
| web client | 94 / 25 |
| other CLI python | 229 / 93 |
| CLI tests | 212 / 70 |
| `scenario/` | 111 / 2 |
| `evals/quiz/` | 87 / 35 |
| other `evals/` | 139 / 19 |
| `docs/demo/` | 16 / 3 |
| docs SVG | 121 / 13 |
| docs md | 351 / 29 |
| root md | 101 / 4 |

### Role data, cards, skills
- `skills/chantier/roles.yaml`: the role entry (~line 338: `name`, `card`, description "Steers the user's chantier project..."), every `started_by`, `first:`, `session_first:` and description. `gone:` (line 23): add nothing.
- `references/` cards and topics, host files. Easy to miss: `configure.md`, `demo-driver.md`, `pruning-driver.md`, `researcher.md`, `spec-writer.md`, `hosts/claude-code.md`, `routing.md:25` (split).
- Topics, new ids (the spec gives none; C32 forbids keeping `chief`): `refused-push-site-manager`, `-more`, `refused-rebase-site-manager`, `release-site-manager`, `-approve`, `-after`, `-auto`, `stack-changes-site-manager`. Pointers: the card, `foreman.md`, `griller-skill.md`, `issue-griller.md`, `topics.json` (keys, paths, `roles` lists), topics `batch-pause`, `direct-mode`, `griller-worktree`, `merge-gaps`, `merge-stack-ready`, `ticket-summary-post`, `roles.yaml`, `docs/protective-rules.md`, `CONTRIBUTING.md`, and tests `test_board_restart`, `test_brief`, `test_card_homes`, `test_cards_correction_rule`, `test_cards_free_slots`, `test_grill_visuals`, `test_host_pointers`, `test_issues_griller`, `test_session_models`.
- Capability `message-chief` -> `message-site-manager`: the 3 host json, `roles.yaml` rows (~line 403), `foreman.md:9`, `griller-skill.md:45`, `issue-griller.md:16`, `docs/proofs/claude-code.md:148`, `copilot.md:144`, `t3code.md:349` (heading only; no mark changes).
- `skills/site-manager/SKILL.md` (`name:`, description, `brief site-manager`); `skills/chantier/SKILL.md`, `configure`, `griller`, `researcher`, `status`; `scripts/install_t3code_skills.py:12`; `scripts/version.py:45`; `.claude-plugin/` and `.github/plugin/` json; `docs/hosts.md`. Skill lists are alphabetical in places (README.md:343): re-sort.
- Agents: 9 files per host; keep bodies identical; `just roles`.
- `hooks/register.tsx:27-28` (`ROLE_SKILLS`, `WHO`), comment ~1075; `register.test.tsx` (`cos:` key at 1103, `RELOAD.cos` at 1127). Keep `chief_transcript(s)` at 343-344.

### CLI, Board, clients
- Actor writes: `commands/batch_status.py:92,102,312` (and prefix at 319), `opening.py:322`, `orders.py:326` (prefix 365), `seat.py:201`; `orders_handover.py:340`. Keep `b.log("chief", ...)` at `seat.py:214`.
- Role id tests: `commands/brief.py:79,297`, `brief_closing.py:15`, `brief_start.py:29`, `judge.py:177`, `issues_budget.py:17,26`, `brief_foreman.py:35`, `msg.py:1,111`, `driver_prompt.py:165`, `driver_checks.py:187-195`, `session_title.py:33` (`"CoS"` -> `"SM"`).
- Cost: `commands/cost/breakdown.py:123-134` (labels; see 3), `cost/chief.py:37-43,102-107,195,208`, `cost/command.py:39`, `cost/sessions.py:56,73,86`, `cost/shares.py:23,70,145,153`, `cost/t3rows.py:31,134`, `close_cost.py:32,68`, `closing.py:330`, `costs/sessions.py:24,77`, `costs/endings.py:111`.
- Split or joined strings: `commands/cost/command.py:120`, `core/repo.py:26`, `declare/next.py:9`, `forge/lines.py:33`, `forge/watch.py:13`, `forge/watch_lines.py:21,44,48`, `clients/web/js/model/semantics.js:222`.
- `skill_roles.py` `chief_lines` suffix (R1). `forge/*.py`, `plansync/lines.py`, `board/key_page.py` (both languages), `clients/tui/model.py:29` (and the drawing `docs/views.md:222`).
- Web: `js/i18n/{en,fr}*.js`; rename key `home.sign_cos` (C1 names it) and its use; help id `chief_of_staff` -> `site_manager` with keys `help.chief_of_staff.*` (17 per language) and `js/.../help-topics.js:63,70`. Keys like `costs.money_chief`, css `--spend-chief`, `.sp-row.chief`, `SHARES` are internal: keep. Read `clients/web/DESIGN.md` first and keep it true.
- Anchors: `docs/use-cases.md:119` heading -> `#a-site-manager-and-grillers-in-remote` (`help-topics.js:70`, `docs/use-cases-direct.md:44`); heading `docs/tutorial-claude-code.md:62` (grep links to its anchor).

### Docs, tests, evals
- `README.md`, `CONTRIBUTING.md`, `AGENTS.md`, `CONSTITUTION.md` (name only), `docs/*.md`, `docs/demo/README.md`, 13 SVGs with their `-texts.md` (also `<title>`/`<desc>` and SVG comments). New words are shorter: little layout risk, still render each.
- Demo: `docs/demo/projects/shop-api/changes/4-batch/events.jsonl` (14 `actor`), `changes/seat.json:4`; keep the `chief_transcript*` keys of `batch.json`.
- Tests: `test_brief_bytes.py` (key `"site-manager"`, docstring), title expectations in `test_brief.py:315`, `test_cli_runs.py`, `test_session_titles.py`; rename `COS`/`cos-1` in `test_msg_steering`, `test_watch_foreman`, `test_watch_idle`, `test_watch_stack`; comment `test_watch_board.py:273`.
- Evals: `evals/kit/dry_run.py` (case `audit-cos-prompt` -> `audit-sm-prompt`, lines 19,101,1077,2908), `quiz.py:11,81,296,303`, `setup.py:87-113`, `detectors.json:9`, runbooks (`real-direct/RUNBOOK.md:56` has `CoS`), `evals/README.md`, `evals/SCORECARD.md` (current doc, rename). No new permanent test for C1.

### The switch (PR body, C34)
New name and command, old ones refused; every session starts again; T3 Code users rerun `scripts/install_t3code_skills.py`; reword the planning surface's `AGENTS.md` and your own rule files (the PR does not change the surface's).

## 3. Readers of old stored data (History)
Map at read or display time; never rewrite a record. Stored text (notes, titles, "transcript not found" messages) stays as written.
1. `actor: "chief-of-staff"` (18 in the real surface): show as `site-manager` in `<src>/board/state.py:91-97` `_events` (feeds web activity and TUI) and in `commands/facts.py` `log` (~346-349). Not in `EventRecord`. Nothing compares actor values.
2. Cost row type: rows are computed from transcripts, none stored. `cost/breakdown.py:134` accepts both types in one tuple (C3).
3. Receipt `steering.label` = "Chief of Staff, steering the batch and Foreman" (2 records): map the old name in `clients/web/js/model/receipt.js:34` `steeringName`.
4. Event kind `chief`, share `chief`, `chief_transcript(s)`: unchanged internal keys; only their visible words change.
5. `evals/kit/audit.py:126-127`: `PROMPT` accepts "the Site Manager" and "the Chief of Staff"; comparisons `a.what != CHIEF` (970, 997) accept both; `agentType` (716, 862) accepts both; line 1368 matches the new `cost` label (and the old one for a recorded one).
6. `evals/kit/behaviour.py`: `CHIEF_SKILLS` (65) maps old and new skill names to `site-manager`; `CHANTIER_SKILLS`/`SKILL` (68,73) must still see reads of `skills/chief-of-staff/SKILL.md`; `regressions()` (~661) maps the old role key of a previous results file; `wake_shares` (849) new id. Comment each as reading saved runs.
7. Keep fixture inputs `behaviour-fixture/` (`s-cos.jsonl`, `previous.json`, leak and subagent transcripts) as the old saved run; change only `expected.json` (3 keys).

## Risks
### R1 agent first lines vanish silently
`<src>/skill_roles.py` `chief_lines` matches `suffix = " for the Chief of Staff, in the project <root>."` against `roles.yaml` `first:`. Change both together; check the site-manager brief lists the agents' first lines.
### R2 "Site manager" from `capitalize()`
`costs/sessions.py:77` `kind.replace("-", " ").capitalize()` gives "Site manager". Use `WHOSE` (line 24, key and value renamed) or a literal.
### R3 stored receipt label
Without reader 3 above, the Costs page keeps "Chief of Staff" for closed batches (C3).
### R4 brief bytes (C22)
`test_brief_bytes.py` `BRIEF_BYTES` are ceilings. The full name saves 2 bytes a use, but `help x-site-manager`, `message-site-manager` and "the Chief" forms add up to 8. By `delta.py` the site-manager card grows about 22 bytes; other cards shrink. Not measured: run the test with `-s -q` at base and head; if a brief passes its figure, shorten words, do not raise the figure.
### R5 eval readers of old runs
Section 3, items 5 to 7. `audit.py` reads `roles.yaml` at head, so the old role id is not in `ROLES`.
### R6 sort order changes
`site-manager` sorts far from `chief-of-staff`: `chief_lines`, quiz roles, skill and role lists, `help` listings. Update expected outputs in tests and `scenario/`.
### R7 C1 traps
47 uses are split over two lines or two string literals (`search.py <wt> name split`); a line grep misses them, `docs/forge-connectors.md:111` only that way. `CoS` hides in `sign_cos`, `audit-cos-prompt`, `s-cos.jsonl`, `COS = "cos-1"`, `journal.rescan` (en-write, fr-write). Lone `chief` (C32): about 640 matches, mostly internal names; check `search.py <wt> chief lines` on cards, topics, `topics.json`, hosts, `protective-rules.md`, i18n values, and the printed strings of `commands/`, `cost/`, `forge/autostart.py`.
### R8 C4 must run on a copy of the surface
The Board commits and pushes the planning surface, and the batch changes it meanwhile. Copy it to a temporary folder, remove the copy's remote, run base and head on the same copy; no picture of it in the PR.
### R9 second CR narrows the old skill name
The spec reads `chantier:chief-of-staff` as Site Manager only for a batch's own transcript or an older saved run. At this head the name has no other meaning, so map it without condition and say so in a comment; CR-708's spec (lines 165-167) carries the condition.

Note, no action: after the T3 Code install rerun, the old `~/.agents/skills/chief-of-staff` link stays dangling until CR-708 restores that folder.

## Questions for the user
### Q1 two real-session pictures cannot be retaken by an agent
`docs/direct-mode-session.png` (README.md:76, title bar "Chief of Staff - Batch 01") and `docs/status-report-done.png` (`docs/costs.md:40`, `docs/tutorial-claude-code.md:170`) are captures of real Claude Desktop sessions. The spec asks to retake current pictures. Options: (a, recommended) keep them in this PR, say so in it, and you retake them after the merge from a direct batch under the new name; (b) remove them from the docs; (c) replace the status one by a rendered picture of the CLI's real report on a prepared batch, and remove the other. Until answered, the Coder does (a). The `board-mod-*.png` show no role name: untouched.

## Evidence plan
Kind: a rename with visible text (CLI, Board, docs pictures) and unchanged behaviour. Work in `<work folder>/verifier/evidence/`; pairs captioned with 7-character SHAs.

| checks | what shows it |
|---|---|
| C1, C32 | `search.py name`, `cos`, `chief` at base (about 2170) and head (the listed remainder, each with its reason) |
| C2, C24 | `brief site-manager` in a test repo, first lines of its agents; `brief chief-of-staff` refused (text quoted); `seat` and direct-batch titles `· SM`, `· SM (Batch 01)` |
| C7, C8, C33 | `just roles`, `just mod`; `help <id>` for the 8 topics; `host message-site-manager` on 3 hosts; the two anchors resolve |
| C3, C5, C23 | a prepared batch in a temporary project holding old `actor`, `chief` event, share, receipt label and `chief_transcripts`: at head `status`, `cost`, Board and `live` read it and show Site Manager; take it over, close it, cost priced; the new lines say `site-manager`. The base `docs/demo/` copied aside is a ready old-name record for the Board |
| C4 | R8: batches, counts and amounts of History, Costs, Dashboard at base and head; `git -C <surface> status` unchanged by the reading |
| C6 | `behaviour.py` on the old `behaviour-fixture` at base and head: only the role label differs; `audit.py` on one saved old-name run (an earlier eval workspace, else a `dry_run` world made at base), outputs compared |
| C22 | `brief-bytes` lines of `test_brief_bytes.py`, base and head, a table in the PR |
| C9 | Board: `just docs-screenshots-pr <out> <checkout> <views>` on base (detached) and head for `home,project,help,costs,batch,batches,inbox,batch-timeline`, phone only where the name shows; commit only the `docs/chantier-web/` pictures whose content changed (retake with `just docs-screenshots`, look at each). SVG: Chromium at 2x of `git show <rev>:<path>` for each changed SVG (13) |
| C34 | the four points in the PR body |
| C21 | `check` and `eval-dry-run` jobs, `just scenario (ubuntu-latest)` green at the head; the local Windows scenario is owed by the CR above |

Cannot be shown: the two pictures of Q1; a live host session under the new name before the merge (sessions load the main checkout); Claude's Chantier Pane (hooks tests stand for it).
