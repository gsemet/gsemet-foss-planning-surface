# Investigation CR-671 (before round 1, base 19ec4d0d)

Smallest change: `core/no_pr.in_no_chain` is false for a study or pruning CR that is `stacked` with a `pr`; chain, bases, push, forge-stack, words and board follow. Then 2 lines in `driver_checks`, `stack` marks only placeable CRs and prints the recorded order, the `not in the chain:` lines, the `ship` refusal text, the overdue stop, cards.
Questions for the user: none (02-answers.md: Q1-Q3 taken as written by the Chief of Staff, to list in the PR).
Risks:
- R1 `stacks.py` is at 400 of 400 lines.
- R2 `stack` must decide what is placeable before marking.
- R3 the overdue stop: compare by event order, and keep `since`, or `stack_upkeep` breaks.
- R4 card byte totals have 261 / 271 bytes of headroom.
- R5 the scenario case must run through on the unfixed code.
- R6 `stack` unit time (598 s and 532 s measured, budget 750 s).

## Files and entry points

Under `skills/chantier/scripts/cli/src/chantier/`.

| Place | Change |
| --- | --- |
| `core/no_pr.py` `in_no_chain` | `(is_study(c) or is_pruning(c)) and not (c.stacked and c.pr)`; docstring |
| `commands/driver_checks.py:61` | `is_study(x)` becomes `is_study(x) and in_no_chain(x)`; leave pruning as today |
| `commands/driver_checks.py:91` `_check_studies_merged` | add `and in_no_chain(x)`; docstring "no chain" becomes "not placed"; message unchanged; import `in_no_chain` |
| `commands/delivery.py` `stack` (232-265) | a `why_not(c)` for named CRs: ended, `fix_apart`, `merged_release`, study/pruning with no `pr`. Only the others go in `place`, `_check_place`, `refuse_wrong_side`, the `stacked=True` loop, the log and `rebase_messages`. Print `[x.id for x in chain(b.record) if x.id in place]`, then `not in the chain: <cr> (<why>)`. Compare normalized ids (`b.cr(x).id`), `args.crs` is as typed |
| `commands/stack_rows.py` `stack_lines` | one line per open, not held/parked, study/pruning with a `pr` and `in_no_chain`; serves `stack` and `take stack` (`driver.stack_block`, `facts` re-export) |
| `commands/delivery.py` `_refuse_foreign` (148-163) | pass `d`; stack mode, `c.stacked`, every foreign CR below `c` in `chain(d)`: the draft, `stack --draft`, ship, `forge-stack rebuild`/`create` text; else today's |
| `stack_upkeep.py` `overdue`, `status_lines` | new `not_formed(events, due)`; `overdue` returns None then; `status` prints `stack not formed: ...` (reuse `_named`, `clock.local_hhmm`). `forge/watch_stack.py` unchanged |
| docstrings only | `stacks.py` `in_order`, `start_on_for`, `start_base`; `rails.py` `_open_owner`/`candidates`/`series_predecessor`; `board/crs.py` `base_of` |

Follow with no edit: `stacks.py` 208/224/248/280/344/365, `commands/push.py:76`, `commands/forge_stack.py` `_plan`, `stack_words.py`, `board/crs.py:65`. Study wording in `status/judge_words.py`, `advice.py`, `ready_line.py` says nothing about the default branch: no edit.

Cards and docs: `references/topics/study-pr.md`, `references/pruning-driver.md`, `references/topics/stack-restack.md` ("Ordering", says "every CR with a PR"), `references/topics/watcher-events.md:10`, `CONSTITUTION.md` near line 252, `scenario/README.md` "Coverage" (line 76; bullet ends `(unit: stack)` and/or `(test: file::test)` that exist).

## Line headroom (400 per file, 50 per function; `tests/test_code_targets.py`)

`stacks.py` 400 (0), `rails.py` 395 (5), `commands/driver_checks.py` 389 (11), `commands/delivery.py` 339 (61), `stack_upkeep.py` 227, `core/no_pr.py` 239, `board/crs.py` 215, `stack_rows.py` 76. `stack` is near 30 lines: put the `why_not` helper beside `_check_place`.

## Risks

- R1: docstring edits in `stacks.py` are net zero lines or fewer; in `rails.py` too.
- R2: a named study is not yet `stacked` when `rest`, `_check_place` and `refuse_wrong_side` run, so it is not in `chain` there. Do not mark then unmark: that would clear an ended CR's old mark. `refuse_out_of_stack` already refuses held, parked and findings CRs.
- R3: in the scenario's `stack_upkeep` (run_scenario.py 8321) `take stack` (8376) precedes CR four's hand-back; the helper backdates the ready and clearing events by 40 min, not the take, nor four's `ship`. So: "after the take" = position in `events.jsonl`, not `t`; suppress only when a clearing follows the take and no due CR has a ready `handback` or `ship` after it. "Counts again from that moment": move `since` only for a CR the take left (ready before it) and then re-handed or re-shipped, or one newly ready (its ready time); never from the `ship` of a CR first ready after the take, or the existing CR-553 check reads not late.
- R4: `test_help_topics.py` TOPICS_TOTAL 382_900 (size 382,639), REFERENCES_TOTAL 722_800 (size 722,529). Likely passed: raise to the next 100 with a `# CR-671 ...` comment line, say so in the PR. A CR below in the stack may move the same lines.
- R5: the case uses `expect=None` on every step the fix changes (`stack`, `push --unit stack`, `stack --out-of-draft`, `ship`, `forge-stack`), and takes branches from `w.cr()`, not from CLI output, so a failing step does not stop the unit. A failing `w.sh` does stop it.
- R6: the new case adds to the unit; state the measured time in the PR.

## Tests to reuse

In `skills/chantier/scripts/cli/tests/`:

- `test_study_stack.py`: `entry`, `batch`, `SHIPPED`; add `stacked: True` cases (study and pruning) and placed/not placed release cases (the placed one needs a recorded head that git's branch holds). Existing rows are unmarked and pass unchanged.
- `stack_world.Batch`/`stack_of` with `test_park_stack.py` as model: the CLI `stack <cr>…` test (set `kind="study"` in the record).
- `test_stack_due.py`: `cr`, `batch`, `ev`, `back`, `TAKE`, `CLEARED`, `at`; new rows in the overdue table and the `status` test.
- `test_watch_stack.py`: `write` records only ready hand-backs; append a `take` and a clearing for the new row, second run says nothing.

Scenario `stack` unit (`scenario/run_scenario.py`): new `study_stack(w)`, added to `UNITS["stack"]` (end of list) and `CASES`.

- Frame as `no_pr_stack` (13386): `w.reset`, `prepare_cr`, `w.start(..., "--mode", "stack", *FROM_AGENTS_MD)`, `foreman set`, `CHANTIER_BATCH`, `Foreman(w).turn()`, `driver_round`, `w.ready`, `take stack`, `agents set stack -`, pop env, `w.reset`.
- `depends_on(study_item, b_item.name)` (10900) for S after B. No scenario case has a study yet: `prepare_cr` writes a fixed spec, so give it an optional header (`kind: study`, `pr: yes`, then `## Delivered by the PR`) before `triage`. Write `04-study-report.md` in S's CR folder before `w.ready`.
- `restack`, `rebase_onto`, `forge_base`, `forge_draft`, `stack_take_rows`, `check`; `on_path` and the POST `/stacks` log filter from `forge_stack_cli` (9017; count the log before and after). `w.gh(heads={n: branch})` makes the fake check the base chain. PR numbers from `pr create` start at 40, clear of 201-205.
- `scenario/fake_gh.py` POST `stacks`: after the `broken` check, `len(numbers) < 2` exits 1 with `HTTP 422: 2 items required; only 1 was supplied`. Every POST the cases assert has 2 or more.
- At the end of the case, `forge-stack show` fails on a draft: bring B out of draft again (`stack --out-of-draft`, bottom up) first.

## Evidence plan

Kind: CLI behaviour; nothing visual, no screenshot.

1. Before: commit nothing of the fix; add `study_stack`, the `prepare_cr` header and the fake_gh rule, then run once from the worktree `uv run --locked python scenario/run_scenario.py --unit stack` (about 10 min: run it where the 600 s foreground limit cannot cut it, and wait for it in the same turn). Expected red, only in `study_stack`: chain `A → B → S → T`, T's base, `push S --unit stack`, S `ready to merge`, the `ship` refusal text, four PRs in one call. A red in another case means the fake_gh rule or the helper broke it.
2. Keep from `scenario/results/<stamp>/stack-github.md`/`.json` the failed labels and that case's transcript in `<CR folder>/evidence/scenario-before.md`, with the head's SHA; replace temp and home paths (they hold the user name).
3. After: the same command green at the CR's head, saved as `evidence/scenario-after.md` with the unit time; then `just check-changed chantier/batch-37/cr-661-select-the-byte-tests-on-a-card-edit-and` and the long gate `scenario`.

Cannot be shown: the real GitHub 422 and the night's repeated wake (batch-15's event log is not archived); the fake forge and the pytest rows stand for them.
