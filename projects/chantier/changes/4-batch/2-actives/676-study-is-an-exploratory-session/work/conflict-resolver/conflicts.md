# CR-676: rebase onto origin/main (98be76df)
rebase: done, one commit, 2fcf020a, worktree clean
gate: `just check-changed origin/main` on 2fcf020a: pass (2044 passed, 1 skipped; lint and release-notes ok)
also: `just roles` pass; `just mod` pass (137 pass; hooks/ changed on this CR's side only)
also: `just scenario --unit stack --forge github`: 338/338 checks, step 13o included; over its time budget (1963 s > 750 s, a warning)
roles, mod and scenario ran on the staged tree before `rebase --continue`; the commit holds that tree
not run: the whole long gate (only the stack unit), `just check`
open: none

## Conflicted hunks

1. `references/concepts.md`, the paragraph on release, study and pruning CRs.
   - Study: this CR's definition (a Researcher's session, joins no batch).
   - Pruning: main's ending (CR-671, "unless the stack driver places it").
   - Main's "study with a PR" sentence is dropped, with its `help study-pr`.
2. `references/topics/study-pr.md`, modified on main, deleted here: stays deleted. Main's added line told a study Driver what to do once placed; no study Driver exists.
3. `commands/driver_checks.py`, imports: both sides' names (`in_no_chain` from main; `refuse_recorded_study`, `study_way_out` from this CR). `STUDY_REPORT` went with `_report_missing`.
4. Same file, `check_release_branch` docstring and `_check_studies_out`:
   - main's condition: only a study not placed (`in_no_chain`) holds the release back here;
   - this CR's words: "merge it first" when ready, else `study_way_out`.
   - A placed study goes to the branch check below, as on main.
5. `tests/test_brief_bytes.py`: both history lines; `pruning-driver` 11_100 (main); `study-driver` figure removed (this CR).
6. `tests/test_study_stack.py`: this CR's blocked-study case stays inside the release test's loop; main's four CR-671 tests follow it.

## Merged cleanly but broken, adapted in the same commit

- `scenario/run_scenario.py`, step 13o (CR-671): `open` now refuses `kind: study`, and `take` refuses a recorded study. The three CRs run as changes; once handed back ready, the record's edit makes the middle one a study with a PR. All of the step's checks are kept.
- Same file: `prepare_cr`'s `header` argument (its only user was that step) and the `study-driver` role in `check_driver_start` removed.
- `scenario/README.md`: the CR-671 line says the study is one an earlier version recorded.

## Checked, no change needed

- `help study-pr`, `study-driver`: left only in `roles.yaml` `gone`, past-record readers, history notes and tests of those.
- `study_pr`: left only in readers of past records.
- `docs/proofs/t3code.md` "5 skills": a past measurement, left as measured.
- `test_help_topics.py` totals are main's (CR-671) and hold.
