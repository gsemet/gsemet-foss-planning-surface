# CR-547 conflicts: rebase onto CR-545

Rebase: `git -C <worktree> rebase --onto chantier/batch-33/cr-545-make-the-web-board-usable-on-a-phone-scr 1c5ec2aa`
(base head f365afcc). Only d67855b8 was replayed. It became **2c678e3e**.

## Conflicted hunks

1. `skills/chantier/references/topics/watcher-events.md`, the bullets after `forge saw checks red`.
   The base reworded the config/tracker/board bullets ("said in the mini status's first sentence").
   CR-547 added the `forge saw conflict` bullet but carried the old wording of those bullets.
   Choice: CR-547's `forge saw conflict` bullet, followed by the base's two bullets as they are.
2. `skills/chantier/scripts/cli/tests/test_watch_foreman.py`, module docstring. The base added the
   sentence about CR-535's `prs.get` net, and CR-547 added "conflict" to the list of lines.
   Choice: both, merged into one docstring.
3. Same file, imports. The base added the `SEAT` import, and CR-547 added `conflict_text`.
   Choice: both.

No BOM was added: neither file had one, and neither has one now.

## Fast gate after the rebase (not committed: left in the worktree for the stack driver)

`just check` at 2c678e3e failed in two ways:

- `ruff format --check`: test_watch_foreman.py had mixed line endings, from my edit of the
  working copy. The committed blob is LF-only, so the commit was fine. Re-checking out the file
  fixed it.
- `test_code_targets.py::test_files_and_functions_are_small_and_the_imports_have_no_cycle`:
  each side alone stayed under the 400-line cap, but combined they went over: `hub/journal.py` 403,
  `hub/schemas.py` 402, `hub/watch.py` 401 and `tests/test_forge_hub.py` 413.

Uncommitted fixes. None of them changes behaviour:

- `tests/test_forge_hub.py`: the hub-cycle table (`CYCLES`) and
  `test_a_hub_cycle_writes_each_event_once` moved unchanged to a new `tests/test_forge_hub_cycle.py`.
  `scenario/README.md` now names the test in its new file, so `test_scenario_coverage.py` passes.
- `hub/journal.py`: `conflict_event` moved to `hub/schemas_forge.py`, beside its model and text.
  Its callers now import it from there: `hub/batch_prs.py`, `tests/test_watch_events.py` and
  `tests/test_watch_foreman.py`. Two docstring paragraphs were rewrapped.
- `hub/schemas.py`: `WAIT_ID` and `WaitId` moved to `hub/schemas_base.py`, beside `CrId`. CR-547
  had already moved `CR_ID` and `CrId` there the same way.
- `hub/watch.py`: one docstring paragraph was rewrapped.

Fast gate as last run: `just check` in the worktree, with the fixes uncommitted: **exit 0**
(3329 passed, 39 skipped; lint, format and release-notes ok). The log is `check.log`, next to this file.
