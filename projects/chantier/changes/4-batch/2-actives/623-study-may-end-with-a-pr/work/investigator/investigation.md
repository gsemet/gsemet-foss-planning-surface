# CR-623 investigation (before round 1)

Read only; no test or command of the project was run. Root: `C:/Users/gaeta/Projets/chantier.worktrees/batch-35-CR-623`.
`SRC` = `skills/chantier/scripts/cli/src/chantier`, `REF` = `skills/chantier/references`, `TESTS` = `skills/chantier/scripts/cli/tests` (the tests are not in a root `tests/`).

## Smallest change

Add `says_study_pr` and `opens_pr(c)` in `SRC/core/no_pr.py`, record `study_pr` once, switch only the sites that mean "no branch, no PR" to `opens_pr`, and make the Driver table, workers line and round phase read per CR.

### Code: every study test, and what happens to it

| Site | Today | Change |
|---|---|---|
| `core/no_pr.py` l.26-42 | `STUDY_LINE`, `says_study`, `is_study`, `refuse_study` | add the marker, `says_study_pr`, `opens_pr`; new refusal text |
| `core/records.py` `CrEntry` | `kind` | `study_pr: bool = False` |
| `lifecycle/stages.py` l.139 | `PreparedCR(..., says_study)` | carry `study_pr` |
| `commands/joining.py` `join_cr` l.138-185 | two paths: `new_entry`, and `reopen`+`touch` | set `study_pr` on BOTH (reset on reopen) |
| `commands/validate.py` `findings` | no check | gap: `pr: yes` without `kind: study` |
| `commands/driver.py` l.237 (`round_`), l.297 (`handback`), `delivery.py` l.251, `gate.py` l.315, `push.py` l.30 | `refuse_study` | covered by the predicate |
| `commands/driver.py` l.246 | `phase="coder"` | `"study"` for a study |
| `commands/driver_checks.py` `handback_refusals` | | refuse a missing `04-study-report.md` for `study_pr` |
| `commands/driver_checks.py` l.56 | skips studies in `check_release_branch` | see risk 3 |
| `commands/facts.py` l.108, 148, 187, 196, 209 | `is_study` | `opens_pr`; workers line limited to two roles; branch worktree line (must match `worktree: <p> branch <b> base <x>`, which "own branch" parses) |
| `plugin_files.py` l.184-186 `archive_path` | `is_study` | `not opens_pr` |
| `commands/no_pr.py` l.29, l.75-90 `_look` | study: head, commits, worktree not read | read them for `study_pr`; add the Q8 warning |
| `commands/tidy.py` l.38 | study never kept | `opens_pr` (risk 2) |
| `status/now_next.py` l.66, and its "Round" text l.~70 | "study Driver ... no PR"; "A coder and its reviews" | `opens_pr`; own words for a study's round |
| `status/advice.py` l.189 `study_step`, `core/driver_steps.py` `STUDY_*` | two steps | PR steps for `study_pr`; "your worktree" |
| `commands/brief.py` l.142, l.174; `driver_prompt.py` `driver_row` | row per kind | row per CR |
| `core/phases.py` `PHASES` | no `study` | add (`declare/driver.py` choices follow) |

Unchanged on purpose (a study with a PR stands in no chain): `stacks.py` l.62, 208, 224, 280, 344, 365 (and l.248); `rails.py` l.108, 123, 162, 174; `board/crs.py` l.65, 75; `commands/joining.py` `refuse_study_join`; `commands/brief_folder.py`; `status/ready_line.py` l.141, `commands/no_pr.py` l.61, `core/no_pr.py` l.70-152 (no-PR records only); `commands/conflicts.py` (no study test, so it already pairs one once ready with a PR).

### Cards, wrappers, role data

- `REF/concepts.md`: Words (l.64), table row (l.140), Escalation (l.151). `REF/study-driver.md`. New `REF/topics/study-pr.md` + `REF/topics.json`.
- `skills/chantier/roles.yaml` `study-driver`: commands, `effort-at-start`, description. Wrappers `agents/study-driver.md`, `com.github.copilot/agents/chantier-study-driver.agent.md` (+`Agent`/`agent`).
- `REF/griller-skill.md` l.23, `REF/chief-of-staff.md` l.5, `REF/topics/spec-writer-extras.md` l.8, `REF/inspector.md`.
- Not in the spec's list:
  - `REF/topics/no-pr-accept.md`: the study-review ask (l.6) is worded "before `order accept`" and Findings "after `order accept`"; both need the merge case.
  - `REF/griller.md` l.11 (board Griller) also asks "whether the CR is a study".
  - `topics.json` roles: `cr-path`, `ci`, `pr-template`, `pr-extras`, `pr-images` do not list `study-driver` (`help <topic>` still prints them; `help --for` does not list them).
- Host rows (`REF/hosts/*.json`): no change; `study-driver` is already in the start, effort, hand-back and message rows. `hooks/`: no change.

## Risks

1. **Write guard.** The hook guards an agent from the `writes:` line of its spawn prompt, which comes from `roles.yaml`. `cr-driver` there is `writes: cr-folder`; copying that to `study-driver` would refuse its own worktree writes. Keep `study-driver` `writes: none` (as `release-driver`); only the table row and the brief facts carry `writes:`. The topic must also override `cr-path`'s "`writes:`: your CR folder, nothing else".
2. **Lost commits.** `_look` and `done_kept` skip every study: a study with a PR handed back `--no-pr` after commits would have its branch removed with `git branch -D`. Both must read it.
3. **Release behind a study with a PR.** The spec says it counts at `driver_checks.py` l.56. Then a release `after` it requires the top stack branch to hold its head, which no chain can: refused until the study's PR merges, with a message that sends it to the stack driver. Either keep it skipped, or word that refusal "merge it first".
4. **Board timeline.** `board/times.py` l.108-111 turns every `round` event into `kind: coder`, so a study's round shows as "Coder" whatever the phase. Fixing it touches `clients/web` (`batch-timeline-lanes.js` step names, `i18n/en-batch.js` and `fr-batch.js`, `DESIGN.md`, `test_board_timeline_web.py`); the spec does not name it.
5. **Driver table.** `driver_row` reads `writes`/`Team` as "not none": a prose cell would give plain studies a `writes:` and `Team:`. The row needs a per-CR rule, and `TESTS/test_driver_prompt.py` l.40, 42 assert today's cells.
6. **Workers line.** It lists every role a driver starts; limit it by role data, not by names in the CLI.
7. **Spec points with no data behind them.** `judge`'s "copy's path in the PR" is not in the record (parse `## Delivered by the PR`, or word it without the path). `status` carrying the Q8 warning needs it added: `no_pr.summary()` holds no warnings.
8. **Eval kit** (`evals/kit/audit.py`): `study_write` already allows a worktree the Driver adds; the J4 "worktree created by one of its Drivers" checks (l.~1086, 1096) count only `cr-driver` and `release-driver`, so a merged study with a PR in an eval would fail. No study found in `evals/kit/sandbox-crs/`, so no change needed now.

### Derived values

| Value | Today | Measured |
|---|---|---|
| `TOPICS_TOTAL` (`TESTS/test_help_topics.py` l.31) | 364,600 | 364,545 (55 B left), CRLF counted as LF |
| `REFERENCES_TOTAL` (l.32) | 683,500 | 683,417 (83 B left) |

Both will be exceeded: raise each to the new measure rounded up to the next 100, comment naming CR-623.
Also derived: `BRIEF_BYTES` (`test_brief_bytes.py`: study-driver 4,600, inspector 5,500, chief-of-staff 11,300, griller 7,200; current sizes not measured); the old refusal text in `test_study.py`; the `Agent`-tool role set in `test_plugin_files.py` l.207-211.

## Tests to extend

`test_study.py` (parametrize plain / with PR), `test_driver_prompt.py`, `test_plugin_files.py`, `test_brief.py` (CR-103 world), `test_brief_bytes.py`, `test_help_topics.py`; `test_host_pointers.py` checks any `host X` named in the new topic; `test_board_timeline_web.py` only with risk 4.

## Long gate and eval kit

`scenario/run_scenario.py` has no study, so no scenario change is forced; the gate must still pass (CLI and cards change). batch-35 is a stack: by `AGENTS.md` only the top CR owes the local Windows `scenario` run (the spec's "Evidence" asks it of this PR); CI's `just scenario (ubuntu-latest)` must be green at the head. No eval-kit change (risk 8). No `just mod`.

## Questions for the user

One, optional (risk 3): in a stack or series, a CR or release `after` a study with a PR starts once the study is `ready`, without the study's content. Should it wait for the merge? Default if not asked: keep the spec (no CR stands on it) and fix only the release refusal's words.

## Evidence plan

- Kind: CLI behaviour and cards; one small visible part only if risk 4 is done.
- Before/after: `test_study.py` parametrized plain study vs study with a PR (the spec's "Evidence" list); command output of the refusal, `brief study-driver`, `brief inspector` and `next <cr>` on a prepared study of each kind; `just check`, `just check-changed origin/main`, the `scenario` gate.
- Technique: terminal text. For the timeline step, if changed, before/after screenshots per `.agents/guidelines/screenshots.guidelines.md`, no username or home folder.
- Cannot be shown: a real host study Driver starting an Inspector and a Verifier (out of scope in the spec).
