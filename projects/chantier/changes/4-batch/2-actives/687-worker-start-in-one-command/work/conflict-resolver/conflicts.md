# CR-687 restack onto CR-681 (819fd0a)
result: rebased, clean tree; old head 65d4308, new head bbe643f8 (4e7260bc, bbe643f8); not pushed
gate: `just check-changed chantier/batch-37/cr-681-a-cr-s-driver-works-from-another-machine`: pass (exit 0; 93 of 290 test files, 1667 passed; lint and release notes ok)
still red, not selected by the gate, run by hand at bbe643f8: `test_step_folds.py::test_a_card_asks_for_no_phase_...[topics/cr-path.md]` (`` `pr` `` in the "record their step" bullet): the CR's known CI failure, text unchanged by the rebase, not reworded
added beyond the hunks: one line in `check_step` (see driver_notes.py below)
not covered by a test: a worker's `brief --lease` sent by a Driver on another machine
open: none

## references/topics/lease.md
Both: CR-681's "The main machine keeps it (a Driver elsewhere renews it through the Board)" and CR-687's `brief` among the commands that take `--hold`.

## commands/brief.py
- imports: CR-681's `review_lines`, `warn_surface`, `holder`, `places`; CR-687's `check_lease`, `take_note`, `MARK`, `worker_options`. `inspector_lines`, `verifier_lines`, `head_base`, `cr_worktree` dropped (CR-681 folded them into `brief_once.py`).
- `_cr_roles`: CR-687's `take_note` (moved to `brief_parts.py`), then CR-681's `first` and `served`.
- `brief`: CR-687's writable repo when it records, with CR-681's `warn_surface` (it replaces `_warn_surface`).
- end of `brief`: CR-681 writes the brief through `put_brief`, or prints `facts.first`; then CR-687 records the step last and appends its lines below the start block.

## commands/driver_notes.py
- imports: CR-681's `carried`, `place` and CR-687's `refuse`; `move_state` dropped (`phase` now uses `place.move_state_of`).
- added, outside the hunks: `check_step` calls `places.refuse_machine`. CR-681 makes the lease claim refuse the wrong machine; without this, CR-687's `brief --lease` from the main machine on a CR held elsewhere would write the brief and only then refuse.

## tests/test_help_topics.py
Both comments kept; `REFERENCES_TOTAL = 744_800` (CR-681 744_700 plus CR-687's raise; measured 744,747). `TOPICS_TOTAL` unchanged.

## second commit (65d4308, scenario/run_scenario.py)
Applied with no conflict.
