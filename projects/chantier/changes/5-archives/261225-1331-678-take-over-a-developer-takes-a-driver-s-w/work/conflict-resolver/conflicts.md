# CR-678 restack on 8e8b342 (`git rebase --onto 8e8b342 2b48d4b5`)
rebase: done, 2/2 commits (fe6181a5, 0b6c589d), was d6ad733; tree clean, nothing pushed
fast gate: `just check-changed 8e8b342`: FAILS at lint (2 errors), so it ran no test
- leftover.py:82 `way_back`: too-many-return-statements (7 > 6)
- status/words.py:177 `_blocked_text`: too-many-return-statements (7 > 6)
then run apart: `just test-changed 8e8b342`: 3 failed, 4222 passed, 22 skipped; `just release-notes`: ok
- test_host_rows.py::test_every_row_has_means_and_a_one_word_mark[claude|copilot|t3code]: `assert 60 == 59`
all 5 come from the two sides adding up; not fixed here (rebase only): see "Left to fix"
open: none

## Conflicted hunks (commit 42386ad2; d6ad733 applied cleanly)
All under `skills/chantier/scripts/cli/`. "Base" is CR-676/677 (studies move to the Researcher).

- `src/chantier/commands/driver.py`, `round_`: base's `refuse_recorded_study(c)` (renamed from
  `refuse_study`), then CR-678's `handover.refuse(c)`.
- `src/chantier/commands/judge.py`, `_no_ask`: both branches, recorded study first, then handover.
- `src/chantier/commands/orders_apply.py`, `_note`: CR-678's handover line first, then its `elif`
  carries base's `and not is_study(c)`.
- `src/chantier/commands/take_checks.py`, imports: `handover` added, base's
  `refuse_recorded_study` import kept.
- `src/chantier/commands/take_checks.py`, `check_take_all`: `refuse_recorded_study(c)`, then
  `handover.refuse(c)`, both before `refuse_held`.
- `src/chantier/status/words.py`, `_blocked_text`: both returns, recorded study first.
- `tests/test_brief_bytes.py`, docstring: both paragraphs (CR-676, then CR-678).
- `tests/test_brief_bytes.py`, `BRIEF_BYTES`: `study-driver` stays removed (base);
  `pruning-driver` is CR-678's 11_300. The test passes.

## Left to fix (next Coder round)
- `tests/test_host_rows.py`: `KNOWN = 59` must be 60. Base added `start-researcher`, CR-678 added
  `message-paused-driver`; each had raised 58 to 59, so git merged the line with no conflict.
- `commands/leftover.py` `way_back`: base's recorded-study return plus CR-678's handover return.
- `status/words.py` `_blocked_text`: the same pair of returns.

## Seen, not changed
`order handover` (`orders_handover.py`, `_check_takeable`) does not refuse a study recorded by an
earlier version. Where a CR is both, the study's words now come first at every site above.
